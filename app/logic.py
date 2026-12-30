import re
from sqlalchemy import select
from . import ai
from .db import *

WEIGHTS = {"service_type": 20, "location": 15, "problem_description": 15, "urgency": 20,
           "preferred_time": 15, "contact": 15}
QUESTIONS = {"service_type": "Which service do you need: AC, electrical, plumbing, cleaning or maintenance?",
    "location": "Which area are you located in?", "problem_description": "Could you describe the problem?",
    "urgency": "How urgently do you need it? (today, this week, no rush)",
    "preferred_time": "What date and time would you prefer?"}

def score(data: dict):
    reasons = [f"{k}: +{v}" for k, v in WEIGHTS.items() if data.get(k)]
    total = sum(v for k, v in WEIGHTS.items() if data.get(k))
    return total, "HOT" if total >= 80 else "WARM" if total >= 50 else "COLD", reasons

def handle(s, phone: str, text: str, external_id: str) -> str | None:
    """Process one inbound message. Returns the reply, or None for duplicates / human-held chats."""
    if s.scalar(select(Message).where(Message.external_id == external_id)):
        s.add(Audit(event="duplicate", detail=external_id)); s.commit()
        return None
    cust = s.scalar(select(Customer).where(Customer.phone == phone))
    if not cust:
        cust = Customer(phone=phone); s.add(cust); s.flush()
    conv = s.scalar(select(Conversation).where(Conversation.customer_id == cust.id,
                                               Conversation.status != "CLOSED"))
    if not conv:
        conv = Conversation(customer_id=cust.id); s.add(conv); s.flush()
    text = text[:1000]
    s.add(Message(conversation_id=conv.id, external_id=external_id, sender="customer", text=text))
    if conv.status == "ESCALATED":
        s.commit()
        return None
    lead = s.scalar(select(Lead).where(Lead.conversation_id == conv.id))
    if not lead:
        lead = Lead(conversation_id=conv.id, data={}); s.add(lead); s.flush()
    reason = None
    if re.search(r"\b(human|agent|real person)\b", text, re.I): reason = "Customer asked for a human"
    elif re.search(r"frustrat|angry|useless|ridiculous|annoy|fed up|complain|refund|terrible|worst|damaged|cancel|resched", text, re.I):
        reason = "Complaint, cancellation or reschedule"
    else:
        found = ai.extract(text, conv.asked)
        conv.misses = 0 if found else conv.misses + 1
        lead.data = {**lead.data, **found, "contact": phone}
        lead.score, lead.grade, reasons = score(lead.data)
        s.add(Qualification(lead_id=lead.id, score=lead.score, reasons=reasons))
        if conv.misses >= 2: reason = "Repeated misunderstanding or unsupported request"
    if reason:
        conv.status = "ESCALATED"
        s.add(Escalation(conversation_id=conv.id, reason=reason))
        reply = "I'm passing you to a team member who will follow up."
    else:
        conv.asked = next((f for f in ai.FIELDS if not lead.data.get(f)), None)
        if conv.asked:
            conv.status, reply = "QUALIFYING", QUESTIONS[conv.asked]
        else:
            conv.status = "BOOKING_PENDING"
            if not s.scalar(select(Booking).where(Booking.lead_id == lead.id)):
                s.add(Booking(lead_id=lead.id, preferred=lead.data["preferred_time"]))
            reply = "Thank you. Your request is recorded; our team will confirm the appointment."
    s.add(Message(conversation_id=conv.id, sender="bot", text=reply))
    s.commit()
    return reply
