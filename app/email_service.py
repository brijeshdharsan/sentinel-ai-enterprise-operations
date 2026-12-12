
import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


def send_customer_email(customer_email: str, customer_name: str, reply: str):

    gmail_address = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not gmail_address or not app_password:
        raise ValueError("Gmail credentials are missing in .env")

    message = EmailMessage()
    message["Subject"] = "Update on Your Support Ticket - Sentinel AI"
    message["From"] = gmail_address
    message["To"] = customer_email

    message.set_content(f"""
Dear {customer_name},

{reply}

Regards,
Sentinel AI Support Team
""")

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(gmail_address, app_password)
        server.send_message(message)

    return True
