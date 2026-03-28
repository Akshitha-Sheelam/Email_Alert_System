from twilio.rest import Client

TWILIO_SID = "AC81283fd0afb74c43b10838c8d635f20d"
TWILIO_AUTH_TOKEN = "5cce1e81c814ebde4fc90b6d23d89d33"

TWILIO_WHATSAPP_NUMBER = "whatsapp:+14155238886"
YOUR_WHATSAPP_NUMBER = "whatsapp:+916304558598"

def send_whatsapp_alert(email_data):
    try:
        client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

        message = f"""
📩 Important Email Alert!

From: {email_data['from']}
Subject: {email_data['subject']}
"""

        msg = client.messages.create(
            body=message,
            from_=TWILIO_WHATSAPP_NUMBER,
            to=YOUR_WHATSAPP_NUMBER
        )

        print("✅ WhatsApp sent:", msg.sid)

    except Exception as e:
        print("❌ WhatsApp Error:", e)