import os
import smtplib, ssl
from dotenv import load_dotenv
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

def send_email(message, subject="News Update"):
    host = "smtp.gmail.com"
    port = 465

    # SENDER
    mail_sender = os.getenv("MAIL_SENDER")

    # to setup the password go to https://myaccount.google.com/apppasswords
    sender_password = os.getenv("SENDER_PASSWORD")

    # RECEIVER
    mail_receiver = os.getenv("MAIL_RECEIVER")

    context = ssl._create_unverified_context()

    # Create a multipart message and set headers
    email_message = MIMEMultipart()
    email_message["From"] = mail_sender
    email_message["To"] = mail_receiver
    email_message["Subject"] = subject

    # Add body to email
    email_message.attach(MIMEText(message, "html"))


    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(mail_sender, sender_password)
        server.sendmail(mail_sender, mail_receiver, email_message.as_string().encode('utf-8'))