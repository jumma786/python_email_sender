# Python Email Sender
## Project Overview

This project demonstrates how to build a Python program that can send emails automatically using an email account. The script connects to an email server using SMTP and sends messages to one or multiple recipients.

The program allows users to input the sender email, recipients, subject, and message content, making it a simple automation tool for sending emails using Python.

## Problem Statement

Sending emails manually to multiple recipients can be repetitive and time-consuming. This project solves that problem by creating a Python script that can automatically send emails through an SMTP server.

The program accepts user inputs and sends emails securely using an authenticated email account.

Technologies Used

Python

smtplib library

email.message module

These are standard Python tools used for email automation and communication with SMTP servers.

### How the Project Works

The program takes input from the user:

sender email

email password or app password

recipient email addresses

email subject

email message

The program creates an email message using the EmailMessage class.

It connects to the SMTP server using smtplib.

The connection is secured using TLS encryption.

The program logs into the email account.

The email is sent to one or multiple recipients.

""" Python Code
import smtplib
from email.message import EmailMessage

sender_email = input("Enter your email: ")
password = input("Enter your email password: ")

recipients_input = input("Enter recipient emails separated by commas: ")
recipients = [email.strip() for email in recipients_input.split(",")]

subject = input("Enter subject: ")
body = input("Enter message: ")

msg = EmailMessage()
msg["From"] = sender_email
msg["To"] = ", ".join(recipients)
msg["Subject"] = subject
msg.set_content(body)

try:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, password)
        server.send_message(msg)

    print("Email sent successfully")

except Exception as e:
    print("Error sending email:", e)
Example Input
Enter your email: example@gmail.com
Enter your email password: ********
Enter recipient emails separated by commas: user1@gmail.com,user2@gmail.com
Enter subject: Python Email Test
Enter message: Hello, this email was sent using Python.
Example Output
Email sent successfully """


## Project Structure
python-email-sender
│
├── email_sender.py
├── README.md
└── requirements.txt
requirements.txt
No external libraries required

This project only uses Python’s built-in libraries.

## Skills Demonstrated

This project demonstrates:

Python programming

Email automation

SMTP communication

Secure authentication

Handling user input

Sending emails to multiple recipients

## Real-World Use Cases

This type of automation can be used for:

sending automated notifications

sending reports to teams

email alerts in data pipelines

marketing email automation

system monitoring alerts

## Future Improvements

Possible enhancements include:

sending attachments

sending HTML emails

integrating with Gmail API

sending scheduled emails

building a GUI email sender

## Author

Jumma Mohammad

GitHub:
https://github.com/jumma786

LinkedIn:
https://www.linkedin.com/in/jumma-mohammad/
