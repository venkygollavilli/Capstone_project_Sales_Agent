# src/langchain_tools/email_tool.py

from langchain.tools import tool
from src.tools.email_api_wrapper import EmailService

# Initialize email service
email_service = EmailService()


@tool
def send_email(to_email: str, subject: str, body: str) -> str:
    """
    Send an email using SendGrid.
    """
    return email_service.send_email(
        to_email=to_email,
        subject=subject,
        content=body
    )
