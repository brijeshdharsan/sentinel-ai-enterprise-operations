from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.escalation import evaluate_escalation
from app.ai_engine import analyze_ticket, generate_customer_reply, answer_from_knowledge
from app.knowledge_base import search_knowledge
from pydantic import BaseModel
from app.database import engine, SessionLocal, Base
from app.email_service import send_customer_email
from app.tickets import TicketCreate, Ticket, AuditLog
from pathlib import Path
import traceback
from app.knowledge_base import add_knowledge_file
class KnowledgeQuestion(BaseModel):
    question: str
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sentinel AI",
    description="Enterprise AI Operations Platform",
    version="1.0.0"
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_audit_log(db, ticket_id, action, details=None):
    log = AuditLog(
        ticket_id=str(ticket_id),
        action=action,
        details=details
    )

    db.add(log)
    db.commit()


@app.get("/")
def home():
    return {
        "message": "Welcome to Sentinel AI",
        "status": "Online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Sentinel AI"
    }



@app.post("/tickets")
def create_ticket(data: TicketCreate, db: Session = Depends(get_db)):

    # AI ticket analysis
    analysis = analyze_ticket(data.description)

    # Escalation evaluation
    escalation = evaluate_escalation(
        analysis["priority"],
        analysis["sentiment"]
    )

    # Create database ticket
    ticket = Ticket(
        customer_name=data.customer_name,
        customer_email=data.customer_email,
        description=data.description,
        category=analysis["category"],
        priority=analysis["priority"],
        sentiment=analysis["sentiment"],
        summary=analysis["summary"],
        escalated=escalation["escalated"],
        escalation_level=escalation["escalation_level"],
        escalation_reason=escalation["reason"]
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    create_audit_log(
    db,
    ticket.ticket_id,
    "Ticket Created",
    f"Ticket created for {ticket.customer_name}"
    )
    return {
        "message": "Ticket created successfully",
        "ticket": {
            "ticket_id": ticket.ticket_id,
            "customer_name": ticket.customer_name,
            "customer_email": ticket.customer_email,
            "description": ticket.description,
            "category": ticket.category,
            "priority": ticket.priority,
            "sentiment": ticket.sentiment,
            "summary": ticket.summary,
            "escalated": ticket.escalated,
            "escalation_level": ticket.escalation_level,
            "escalation_reason": ticket.escalation_reason,
            "status": ticket.status,
            "created_at": ticket.created_at.isoformat()
        }
    }

@app.get("/tickets")
def get_tickets(db: Session = Depends(get_db)):

    tickets = db.query(Ticket).all()

    return {
        "total_tickets": len(tickets),
        "tickets": [
            {
                "ticket_id": ticket.ticket_id,
                "customer_name": ticket.customer_name,
                "customer_email": ticket.customer_email,
                "description": ticket.description,
                "category": ticket.category,
                "priority": ticket.priority,
                "sentiment": ticket.sentiment,
                "summary": ticket.summary,
                "escalated": ticket.escalated,
                "escalation_level": ticket.escalation_level,
                "escalation_reason": ticket.escalation_reason,
                "status": ticket.status,
                "created_at": ticket.created_at.isoformat(),
                "ai_reply": ticket.ai_reply,
                "reply_approval_status": ticket.reply_approval_status
            }
            for ticket in tickets
        ]
    }
@app.get("/audit-logs")
def get_audit_logs(db: Session = Depends(get_db)):

    logs = db.query(AuditLog).order_by(
        AuditLog.created_at.desc()
    ).all()

    return {
        "total_logs": len(logs),
        "logs": [
            {
                "id": log.id,
                "ticket_id": log.ticket_id,
                "action": log.action,
                "details": log.details,
                "created_at": log.created_at.isoformat()
                if log.created_at else None
            }
            for log in logs
        ]
    }
@app.patch("/tickets/{ticket_id}/status")
def update_ticket_status(
    ticket_id: str,
    status: str,
    db: Session = Depends(get_db)
):
    allowed_statuses = ["Open", "In Progress", "Resolved"]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status. Choose Open, In Progress, or Resolved."
        )

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    ticket.status = status
    db.commit()
    db.refresh(ticket)
    create_audit_log(
    db,
    ticket.ticket_id,
    "Ticket Status Updated",
    f"Ticket status changed to {ticket.status}"
)

    return {
        "message": "Ticket status updated successfully",
        "ticket_id": ticket.ticket_id,
        "status": ticket.status,
        "created_at": ticket.created_at.isoformat(),
        "ai_reply": ticket.ai_reply,
        "reply_approval_status": ticket.reply_approval_status
    }
@app.post("/tickets/{ticket_id}/generate-reply")
def generate_reply(ticket_id: str, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    reply = generate_customer_reply(
        ticket.customer_name,
        ticket.description
    )

    ticket.ai_reply = reply
    ticket.reply_approval_status = "Pending Approval"

    db.commit()
    db.refresh(ticket)
    create_audit_log(
     db,
     ticket.ticket_id,
     "AI Reply Generated",
     "AI generated a customer support reply. Waiting for approval."
)

    return {
        "ticket_id": ticket.ticket_id,
        "ai_generated_reply": ticket.ai_reply,
        "approval_status": ticket.reply_approval_status
    }
@app.patch("/tickets/{ticket_id}/approve-reply")
def approve_reply(ticket_id: str, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if not ticket.ai_reply:
        raise HTTPException(
            status_code=400,
            detail="No AI reply available for approval"
        )

    if ticket.reply_approval_status != "Pending Approval":
        raise HTTPException(
            status_code=400,
            detail="Ticket reply is not pending approval"
        )

    ticket.reply_approval_status = "Approved"

    db.commit()
    db.refresh(ticket)

    create_audit_log(
    db,
    ticket.ticket_id,
    "Reply Approved",
    "Admin approved the AI-generated customer reply."
)

    return {
        "message": "AI reply approved successfully",
        "ticket_id": ticket.ticket_id,
        "approval_status": ticket.reply_approval_status,
        "approved_reply": ticket.ai_reply
    }


@app.patch("/tickets/{ticket_id}/reject-reply")
def reject_reply(ticket_id: str, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if ticket.reply_approval_status != "Pending Approval":
        raise HTTPException(
            status_code=400,
            detail="Ticket reply is not pending approval"
        )
    ticket.reply_approval_status = "Rejected"
    db.commit()
    db.refresh(ticket)

    create_audit_log(
    db,
    ticket.ticket_id,
    "Reply Rejected",
    "Admin rejected the AI-generated customer reply."
)
    return {
        "message": "AI reply rejected successfully",
        "ticket_id": ticket.ticket_id,
        "approval_status": ticket.reply_approval_status
    }

@app.post("/tickets/{ticket_id}/send-email")
def send_approved_email(ticket_id: str, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    if ticket.reply_approval_status != "Approved":
        raise HTTPException(
            status_code=400,
            detail="Only approved replies can be emailed"
        )

    if not ticket.ai_reply:
        raise HTTPException(
            status_code=400,
            detail="No AI reply available"
        )

    try:
        send_customer_email(
            ticket.customer_email,
            ticket.customer_name,
            ticket.ai_reply
        )
    except Exception as e:
        print("EMAIL ERROR:", repr(e))
        raise HTTPException(
        status_code=500,
        detail=f"Email sending failed: {str(e)}"
    )

    ticket.reply_approval_status = "Sent"
    db.commit()

    create_audit_log(
    db,
    ticket.ticket_id,
    "Email Sent",
    f"Approved AI reply sent to {ticket.customer_email}"
)

    return {
        "message": "Approved reply emailed successfully",
        "ticket_id": ticket.ticket_id,
        "email_sent_to": ticket.customer_email,
        "approval_status": ticket.reply_approval_status
    }

@app.post("/knowledge/ask")
def ask_knowledge(data: KnowledgeQuestion):

    context = search_knowledge(data.question)

    if not context:
        return {
            "answer": "I couldn't find this information in the company knowledge base."
        }

    answer = answer_from_knowledge(
        data.question,
        context
    )

    return {
        "question": data.question,
        "answer": answer,
        "source": "Sentinel AI Knowledge Base"
    }

@app.post("/knowledge/upload")
async def upload_knowledge(file: UploadFile = File(...)):

    filename = Path(file.filename or "").name

    if Path(filename).suffix.lower() not in [".pdf", ".txt"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported."
        )

    folder = Path("knowledge_base")
    folder.mkdir(exist_ok=True)

    file_path = folder / filename

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    file_path.write_bytes(content)

    result = add_knowledge_file(str(file_path))

    return {
        "message": result,
        "filename": filename
    }
