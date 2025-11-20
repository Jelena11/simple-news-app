import os
import smtplib, ssl
from dotenv import load_dotenv

load_dotenv()

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    # SENDER
    mail_sender = os.getenv("MAIL_SENDER")
    sender_password = os.getenv("SENDER_PASSWORD")


    username = mail_sender
    password = sender_password

    # RECEIVER
    mail_receiver = os.getenv("MAIL_RECEIVER")

    receiver = mail_receiver


    context = ssl.create_default_context()
    context = ssl._create_unverified_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message.encode('utf-8'))