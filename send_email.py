import smtplib
from email.message import EmailMessage


def send_mail(message, subject):
    sender_email = "abc@gmail.com"
    receiver_mail = "xyz@gmail.com"
    password = "Test@123"
    subject = subject
    body = message

    #create the email message
    email2send = EmailMessage()
    email2send["Subject"] = subject
    email2send["from"] = sender_email
    email2send["to"] = receiver_mail
    email2send.set_content(body)
    
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            # Login to the server
            server.login(sender_email, password)

            # Send the email
            server.send_message(email2send)
            print("Email sent successfully!")
    
    except Exception as e:
        print(f"An error occurred: {e}")    
