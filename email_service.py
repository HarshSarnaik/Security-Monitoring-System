import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")
OWNER = os.getenv("OWNER_EMAIL")


def send_alert(sensor, value, score, level):

    subject = f"🚨 Security Alert: {level}"

    body = f"""
Security Alert Triggered

Sensor: {sensor}
Value: {value}
Threat Score: {score}
Status: {level}

Please investigate immediately.
"""

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = OWNER

    try:
        server = smtplib.SMTP("smtp.gmail.com",587)

        server.starttls()

        server.login(EMAIL,PASSWORD)

        server.sendmail(
            EMAIL,
            OWNER,
            msg.as_string()
        )

        server.quit()

        print("Alert Email Sent")

    except Exception as e:
        print("Email error:",e)