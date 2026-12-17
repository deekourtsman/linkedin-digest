
import os
import smtplib
from email.message import EmailMessage
from config.settings import SMTP_HOST, SMTP_PORT, SMTP_SUBJ, EMAIL_RECIPIENTS

def send_digest(html):

    SMTP_PASSWORD = os.environ["SMTP_PASSWORD"]
    SMTP_USER = os.environ["SMTP_USER"]
    message = EmailMessage()

    message["Subject"] = SMTP_SUBJ
    message["From"] = SMTP_USER
    message["To"] = ", ".join(EMAIL_RECIPIENTS)

    message.set_content(
        "Open this email in an HTML-compatible mail client."
    )

    message.add_alternative(html, subtype="html")

    with smtplib.SMTP(SMTP_HOST, int(SMTP_PORT)) as smtp:
        smtp.starttls()
        smtp.login(SMTP_USER, SMTP_PASSWORD)
        smtp.send_message(message)