import os
from datetime import datetime, timezone
from dotenv import load_dotenv
from sqlalchemy import JSON, ForeignKey, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

load_dotenv()
url = os.getenv("DATABASE_URL", "sqlite:///./crm.db")
engine = create_engine(url, connect_args={"check_same_thread": False} if url.startswith("sqlite") else {})
Session = sessionmaker(engine, expire_on_commit=False)

def now():
    return datetime.now(timezone.utc)

class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(default=now)
    updated_at: Mapped[datetime] = mapped_column(default=now, onupdate=now)

class Customer(Base):
    __tablename__ = "customers"
    phone: Mapped[str] = mapped_column(unique=True)

class Conversation(Base):
    __tablename__ = "conversations"
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), index=True)
    status: Mapped[str] = mapped_column(default="NEW")
    asked: Mapped[str | None]
    misses: Mapped[int] = mapped_column(default=0)

class Message(Base):
    __tablename__ = "messages"
    conversation_id: Mapped[int] = mapped_column(ForeignKey("conversations.id"), index=True)
    external_id: Mapped[str | None] = mapped_column(unique=True)
    sender: Mapped[str]
    text: Mapped[str]

class Lead(Base):
    __tablename__ = "leads"
    conversation_id: Mapped[int] = mapped_column(ForeignKey("conversations.id"), unique=True)
    data: Mapped[dict] = mapped_column(JSON, default=dict)
    score: Mapped[int] = mapped_column(default=0)
    grade: Mapped[str] = mapped_column(default="COLD")

class Qualification(Base):
    __tablename__ = "lead_qualification_records"
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"), index=True)
    score: Mapped[int]
    reasons: Mapped[list] = mapped_column(JSON)

class Booking(Base):
    __tablename__ = "booking_requests"
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"), unique=True)
    preferred: Mapped[str]
    status: Mapped[str] = mapped_column(default="PENDING")

class Escalation(Base):
    __tablename__ = "human_escalations"
    conversation_id: Mapped[int] = mapped_column(ForeignKey("conversations.id"), index=True)
    reason: Mapped[str]
    agent: Mapped[str | None]
    notes: Mapped[str | None]
    resolved: Mapped[bool] = mapped_column(default=False)

class Audit(Base):
    __tablename__ = "audit_logs"
    event: Mapped[str]
    detail: Mapped[str]
