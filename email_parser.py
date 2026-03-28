def parse_email(msg):
    subject = msg["subject"] or ""
    sender = msg["from"] or ""

    body = ""

    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                body = part.get_payload(decode=True).decode(errors="ignore")
    else:
        body = msg.get_payload(decode=True).decode(errors="ignore")

    return {
        "subject": subject,
        "from": sender,
        "body": body
    }