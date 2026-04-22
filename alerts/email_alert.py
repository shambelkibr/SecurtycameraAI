import smtplib
from email.message import EmailMessage
from config import EMAIL, EMAIL_PASSWORD, RECEIVER_EMAIL

def send_email(image_path):
    try:
        msg = EmailMessage()
        msg['Subject'] = '🚨 Security Alert!'
        msg['From'] = EMAIL
        msg['To'] = RECEIVER_EMAIL
        msg.set_content('Person detected! See attached image.')

        with open(image_path, 'rb') as f:
            msg.add_attachment(f.read(), maintype='image', subtype='jpeg', filename=image_path)

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL, EMAIL_PASSWORD)
            smtp.send_message(msg)

        print("✅ Email sent")

    except Exception as e:
        print("❌ Email error:", e)