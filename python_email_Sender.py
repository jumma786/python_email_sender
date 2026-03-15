

import smtplib 
import ssl
from email.message import EmailMessage

def send_email(
        sender_email, sender_password, recipient_email, subject, body, smtp_server='smtp.gmail.com', smtp_port=465,
):
    msg = EmailMessage()
    msg.set_content(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email

    context = ssl.create_default_context()

    try:
        with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

# Example usage:
sender_email = "jummamohammad477@gmail.com"
sender_password = "cyfj pjrk xyky jjlp"
recipient_email = "ruksarbano490@gmail.com"
subject = "Test Email"
body = "This is a test email."

send_email(sender_email, sender_password, recipient_email, subject, body)


