import pdfplumber
import smtplib
import re
import ssl
from email.message import EmailMessage
from typing import List, Dict

# ==============================
# CONFIGURATION SECTION
# ==============================

PDF_PATH = "HR_CONTACT_LIST_PDF"
RESUME_PATH = "RESUME_PATH_PDF"

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "YOUR_SENDER_EMAIL@gmail.com"
SENDER_PASSWORD = "APP_PASSWORD"   # ⚠️ keep secret

JOB_ROLE = "Data Engineer"

# ✅ TEST MODE
TEST_MODE = False
TEST_EMAIL = "YOUR_TEST_EMAIL"

# ==============================
# UTILITY FUNCTIONS
# ==============================

def is_valid_email(email: str) -> bool:
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))


# ==============================
# PDF PARSING
# ==============================

def extract_contacts_from_pdf(pdf_path: str) -> List[Dict]:
    contacts = []

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables = page.extract_tables()
            for table in tables:
                for row in table[1:]:
                    if len(row) < 5:
                        continue

                    _, name, email, title, company = row

                    contacts.append({
                        "name": name.strip() if name else "",
                        "email": email.strip() if email else "",
                        "title": title.strip() if title else "",
                        "company": company.strip() if company else ""
                    })
    return contacts


# ==============================
# EMAIL CONTENT
# ==============================

def generate_email_body(name, title, company, role):
    return f"""Hi {name},

I hope you’re doing well.

I came across your profile and noticed your role as {title} at {company}.
I truly admire the work being done at your organization.

I’m currently exploring opportunities as a {role}, where I can apply my
experience in building reliable data pipelines and analytics solutions.

I’ve attached my resume for your reference and would appreciate your guidance
towards any relevant opportunities.

Warm regards,  
Meghsham Jambhulkar  
Data Engineer
"""


# ==============================
# EMAIL SENDING
# ==============================

def send_email(smtp, sender, recipient, subject, body, resume_path):
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body)

    with open(resume_path, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="pdf",
            filename=resume_path.split("/")[-1]
        )

    smtp.send_message(msg)


# ==============================
# MAIN EXECUTION
# ==============================

def main():
    print("📄 Reading contacts from PDF...")
    contacts = extract_contacts_from_pdf(PDF_PATH)

    if not contacts:
        print("❌ No contacts found.")
        return

    print(f"📧 Found {len(contacts)} contacts")

    context = ssl.create_default_context()

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
        smtp.starttls(context=context)
        smtp.login(SENDER_EMAIL, SENDER_PASSWORD)

        for idx, c in enumerate(contacts, 1):
            
            if not is_valid_email(c["email"]):
                print(f"[{idx}] ❌ Invalid email: {c['email']}")
                continue

            recipient = TEST_EMAIL if TEST_MODE else c["email"]

            subject = f"Exploring {JOB_ROLE} Opportunities at {c['company']}"
            body = generate_email_body(c["name"], c["title"], c["company"], JOB_ROLE)

            try:
                send_email(
                    smtp,
                    SENDER_EMAIL,
                    recipient,
                    subject,
                    body,
                    RESUME_PATH
                )
                print(f"[{idx}] ✅ Sent to {recipient} (Original: {c['email']})")
            except Exception as e:
                print(f"[{idx}] ❌ Failed: {e}")


# ==============================
# ENTRY POINT
# ==============================

if __name__ == "__main__":
    main()
