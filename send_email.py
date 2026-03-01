import smtplib

def send_email(to, content):
    """Function to send an email."""
    try:
        # Create an SMTP object
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        
        # Log in to your email account
        server.login('priyeshgole20@gmail.com', 'qpgt bqtc bktn xxdv')  # Replace with your actual app password
        
        # Send the email
        server.sendmail('priyeshgole20@gmail.com', to, content)
        server.close()
        
        print("Email has been sent!")
    except Exception as e:
        print(f"Sorry, I was unable to send the email. Error: {str(e)}")

if __name__ == "__main__":
    recipient_email = 'omkarkalvitkar189@gmail.com'
    message = "Hi I am Chutiya Priyesh"
    
    send_email(recipient_email, message)
