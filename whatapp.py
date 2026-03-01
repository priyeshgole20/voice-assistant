import pywhatkit as kit

def send_whatsapp_message(number, message):
    """Function to send a WhatsApp message."""
    try:
        # Use the provided number in the function call
        kit.sendwhatmsg_instantly(f"+{number}", message)
        print("WhatsApp message has been sent!")
    except Exception as e:
        print(f"Sorry, I was unable to send the WhatsApp message. Error: {str(e)}")

# Replace with the actual number you want to send the message to (include country code)
recipient_number = "7304220692"  # Change this to the recipient's number (without country code for now)
message = "Hi, I am Chutiya Priyesh"

send_whatsapp_message(recipient_number, message)

