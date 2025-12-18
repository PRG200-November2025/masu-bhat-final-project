import smtplib
from email.mime.text import MIMEText

def send_email(to_email, subject, message):
    sender_email = "nepsestock24@gmail.com"      
    sender_password = "amrtwqkkyvjlkhya"     

    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = to_email

    try:
        # Connect to Gmail SMTP
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, to_email, msg.as_string())
        print(f"Email sent to {to_email}")
    except Exception as e:
        print("Failed to send email:", e)
