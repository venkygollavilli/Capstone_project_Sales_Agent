# src/tools/email_api_wrapper.py

import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

class EmailService:
    def __init__(self):
        self.api_key = os.getenv("SENDGRID_API_KEY")
        self.from_email = os.getenv("FROM_EMAIL")

        if not self.api_key or not self.from_email:
            raise ValueError("Email API credentials missing in .env")

        self.client = SendGridAPIClient(self.api_key)

    def send_email(self, to_email: str, subject: str, content: str) -> str:
        message = Mail(
            from_email=self.from_email,
            to_emails=to_email,
            subject=subject,
            plain_text_content=content
        )

        try:
            response = self.client.send(message)
            if response.status_code in [200, 202]:
                return "Email sent successfully."
            return f"Failed to send email. Status: {response.status_code}"
        except Exception as e:
            return f"Email error: {str(e)}"
