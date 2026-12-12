
from sqlalchemy import Column, String, Text, DateTime, Boolean, Integer
from datetime import datetime, timezone
from uuid import uuid4
from pydantic import BaseModel, EmailStr

from app.database import Base


class TicketCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    description: str


class Ticket(Base):
    __tablename__ = "tickets"

    ticket_id = Column(String, primary_key=True, default=lambda: str(uuid4()))
    customer_name = Column(String, nullable=False)
    customer_email = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    priority = Column(String, default="Medium")
    status = Column(String, default="Open")
    category = Column(String, default="General")
    sentiment = Column(String, default="Neutral")
    summary = Column(Text, nullable=True)
    ai_reply = Column(Text, nullable=True)
    reply_approval_status = Column(String, default="Not Generated")
    escalated = Column(Boolean, default=False)
    escalation_level = Column(String, default="Normal")
    escalation_reason = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(String, nullable=False, index=True)
    action = Column(String, nullable=False)
    details = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )