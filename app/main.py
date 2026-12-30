import hashlib, hmac, json, os, uuid
from pathlib import Path
from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel, Field
from sqlalchemy import select
from .db import *
from .logic import handle

app = FastAPI(title="Datheon WhatsApp CRM")

def session():
    with Session() as s:
        yield s

def admin(x_admin_key: str = Header("")):
    key = os.getenv("ADMIN_KEY", "")
    if not key or not hmac.compare_digest(x_admin_key.encode(), key.encode()):
        raise HTTPException(401, "Invalid admin key")

def row(o):
    return {c.name: getattr(o, c.name) for c in o.__table__.columns}

@app.get("/api/v1/health")
def health():
    return {"status": "ok"}

@app.get("/api/v1/webhooks/whatsapp", response_class=PlainTextResponse)
def verify(request: Request):
    q = request.query_params
    token = os.getenv("WHATSAPP_VERIFY_TOKEN")
    if q.get("hub.mode") == "subscribe" and token and q.get("hub.verify_token") == token:
        return q.get("hub.challenge", "")
    raise HTTPException(403, "Verification failed")

@app.post("/api/v1/webhooks/whatsapp")
async def webhook(request: Request, x_hub_signature_256: str = Header(""), s=Depends(session)):
    raw, secret = await request.body(), os.getenv("WHATSAPP_APP_SECRET", "")
    expected = "sha256=" + hmac.new(secret.encode(), raw, hashlib.sha256).hexdigest()
    if not secret or not hmac.compare_digest(expected.encode(), x_hub_signature_256.encode()):
        raise HTTPException(401, "Invalid signature")
    try:
        msgs = [m for e in json.loads(raw)["entry"] for c in e["changes"]
                for m in c["value"].get("messages", [])]
        parsed = [(m["from"], m["text"]["body"] if m["type"] == "text" else None, m["id"]) for m in msgs]
    except (ValueError, KeyError, TypeError, AttributeError):
        raise HTTPException(422, "Invalid payload")
    for phone, text, mid in parsed:
        if text is None:
            s.add(Audit(event="unsupported_type", detail=mid)); s.commit()
        else:
            handle(s, phone, text, mid)  # replies are stored; not sent to real WhatsApp
    return {"received": len(parsed)}

class SimIn(BaseModel):
    phone: str = Field(min_length=5, max_length=20)
    text: str = Field(min_length=1, max_length=1000)

@app.post("/api/v1/simulator/messages", dependencies=[Depends(admin)])
def simulate(m: SimIn, s=Depends(session)):
    if os.getenv("SIMULATOR_ENABLED") != "true":
        raise HTTPException(404, "Simulator disabled")
    return {"reply": handle(s, m.phone, m.text, f"sim-{uuid.uuid4()}"), "simulated": True}

TABLES = {"leads": Lead, "conversations": Conversation, "escalations": Escalation,
          "bookings": Booking, "audit": Audit}

@app.get("/api/v1/{name}", dependencies=[Depends(admin)])
def listing(name: str, s=Depends(session)):
    if name not in TABLES:
        raise HTTPException(404, "Not found")
    return [row(o) for o in s.scalars(select(TABLES[name]).order_by(TABLES[name].id.desc()))]

@app.get("/api/v1/conversations/{cid}/messages", dependencies=[Depends(admin)])
def messages(cid: int, s=Depends(session)):
    return [row(m) for m in s.scalars(select(Message).where(Message.conversation_id == cid).order_by(Message.id))]

class EscIn(BaseModel):
    agent: str | None = Field(None, max_length=80)
    notes: str | None = Field(None, max_length=1000)
    resolved: bool = False

@app.patch("/api/v1/escalations/{eid}", dependencies=[Depends(admin)])
def update_escalation(eid: int, body: EscIn, s=Depends(session)):
    e = s.get(Escalation, eid)
    if not e:
        raise HTTPException(404, "Not found")
    for k, v in body.model_dump(exclude_unset=True).items():
        setattr(e, k, v)
    if body.resolved:
        conv = s.get(Conversation, e.conversation_id)
        conv.status, conv.misses, conv.asked = "ACTIVE", 0, None
    s.commit()
    return row(e)

@app.get("/", response_class=HTMLResponse)
def dashboard():
    return (Path(__file__).parent / "dashboard.html").read_text(encoding="utf-8")
