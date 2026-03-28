import imaplib
import email
import socket
from settings import EMAIL_USER, EMAIL_PASS

def fetch_unseen_emails():
    try:
        print("🔵 Connecting to Gmail...")

        socket.setdefaulttimeout(5)  # ⏱ fast timeout

        mail = imaplib.IMAP4_SSL("imap.gmail.com", 993)

        print("🔐 Logging in...")
        mail.login(EMAIL_USER, EMAIL_PASS)

        mail.select("inbox")

        print("🔍 Searching emails...")
        status, messages = mail.search(None, 'UNSEEN')

        email_ids = messages[0].split()
        print("📩 Emails found:", len(email_ids))

        emails = []

        # ✅ ONLY TAKE FIRST EMAIL (fast + safe)
        for eid in email_ids[:1]:
            try:
                print("📥 Fetching email:", eid)

                status, msg_data = mail.fetch(eid, "(BODY.PEEK[])")  # 🔥 faster than RFC822

                raw_email = msg_data[0][1]
                msg = email.message_from_bytes(raw_email)

                emails.append(msg)

            except Exception as e:
                print("⚠️ Skipping email due to error:", e)
                continue

        mail.logout()
        print("✅ Done!")

        return emails

    except Exception as e:
        print("❌ EMAIL ERROR:", e)
        return []