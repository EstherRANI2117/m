import os
import smtplib
from email.message import EmailMessage

def send_email(name, phone, email, address, instrument):
    sender=os.getenv("EMAIL_USER")
    password=os.getenv("EMAIL_PASS")
    msg = EmailMessage()
    msg["Subject"] = "New Music Registration"
    msg["From"] = sender
    msg["To"] = "museeKho@gmail.com"   # admin email

    msg.set_content(f"""
New Registration Received 🎵

Name: {name}
Phone: {phone}
Email: {email}
Address: {address}
Instrument: {instrument}
""")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender,password)
        smtp.send_message(msg)
