KEYWORDS = ["exam", "interview", "offer", "deadline", "urgent"]

def is_important(email_data):
    text = (email_data["subject"] + email_data["body"]).lower()

    return any(word in text for word in KEYWORDS)