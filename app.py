from flask import Flask, render_template, request
from fetch_emails import fetch_unseen_emails
from email_parser import parse_email
from filter_logic import is_important
from send_whatsapp import send_whatsapp_alert

app = Flask(__name__)


# ================= HOME + CHECK IN SAME ROUTE =================
@app.route("/", methods=["GET", "POST"])
def home():
    emails = []

    if request.method == "POST":
        try:
            print("🔵 Checking emails...")

            fetched_emails = fetch_unseen_emails()

            if not fetched_emails:
                return render_template("index.html", emails=[])

            for msg in fetched_emails:
                email_data = parse_email(msg)

                print("📧 Subject:", email_data["subject"])

                if is_important(email_data):
                    print("✅ Important email found!")

                    send_whatsapp_alert(email_data)

                    emails.append(email_data)

        except Exception as e:
            print("❌ ERROR:", e)

    return render_template("index.html", emails=emails)


# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)