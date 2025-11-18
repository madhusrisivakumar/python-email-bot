import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from pathlib import Path

# ---------------- CONFIGURATION ---------------- #

FROM_EMAIL = "madhusrisivakumar1@gmail.com"        # <-- your Gmail
APP_PASSWORD = "tfpw kewt epbo lcxq"        # <-- your 16-digit app password

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
LOG_FILE = "logs.txt"
TEMPLATES_DIR = Path("templates")

# ---------------- HELPER: LOGGING ------------- #

def log(message: str):
    """Append a line to logs.txt with timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line)
    print(message)

# ---------------- CORE EMAIL FUNCTION --------- #

def send_email(to_email: str, subject: str, message: str):
    """Send one email using Gmail SMTP."""
    msg = MIMEMultipart()
    msg["From"] = FROM_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject

    msg.attach(MIMEText(message, "plain"))

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(FROM_EMAIL, APP_PASSWORD)
        server.sendmail(FROM_EMAIL, to_email, msg.as_string())
        server.quit()
        log(f"[OK] Email sent to {to_email}")
    except Exception as e:
        log(f"[ERROR] Could not send to {to_email}: {e}")

# ---------------- TEMPLATE LOADING ------------ #

def load_template(template_name: str) -> str | None:
    """Load a template text file from the templates folder."""
    template_path = TEMPLATES_DIR / template_name
    if not template_path.exists():
        log(f"[ERROR] Template not found: {template_path}")
        return None
    with open(template_path, "r", encoding="utf-8") as f:
        return f.read()

# ---------------- BULK EMAIL FUNCTIONS -------- #

def send_bulk_emails_simple():
    """Read contacts.csv and send simple bulk emails."""
    try:
        contacts = pd.read_csv("contacts.csv")
    except FileNotFoundError:
        log("contacts.csv file not found in this folder.")
        return

    for _, row in contacts.iterrows():
        name = row["name"]
        email = row["email"]

        subject = "Test Bulk Email from Python Bot"
        message = (
            f"Hello {name},\n\n"
            "This is an automated test email sent from my Python Email Bot project.\n"
            "I built this project using Python, pandas and the Gmail SMTP server.\n\n"
            "Regards,\n"
            "Madhu"
        )

        send_email(email, subject, message)

def send_bulk_emails_with_template(template_filename: str, subject: str):
    """Send bulk emails using a text template (welcome/reminder)."""
    template_text = load_template(template_filename)
    if template_text is None:
        return

    try:
        contacts = pd.read_csv("contacts.csv")
    except FileNotFoundError:
        log("contacts.csv file not found in this folder.")
        return

    for _, row in contacts.iterrows():
        name = row["name"]
        email = row["email"]

        # Replace {name} placeholder in template
        message = template_text.replace("{name}", name)

        send_email(email, subject, message)

# ----------------- MENU / MAIN ---------------- #

def main_menu():
    log("---- New run started ----")
    print("\n===== Python Email Bot =====")
    print("1. Send test email to yourself")
    print("2. Send simple bulk emails from contacts.csv")
    print("3. Send WELCOME template to all contacts")
    print("4. Send REMINDER template to all contacts")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        log("Option 1: Send test email to self")
        send_email(FROM_EMAIL, "Test Email from Python Bot",
                   "This is a test email from my Python project.")
    elif choice == "2":
        log("Option 2: Simple bulk emails")
        send_bulk_emails_simple()
    elif choice == "3":
        log("Option 3: Welcome template bulk email")
        send_bulk_emails_with_template("welcome.txt", "Welcome from Python Email Bot")
    elif choice == "4":
        log("Option 4: Reminder template bulk email")
        send_bulk_emails_with_template("reminder.txt", "Reminder from Python Email Bot")
    elif choice == "5":
        log("Exiting program.")
        print("Goodbye!")
        return
    else:
        log(f"Invalid option: {choice}")
        print("Invalid choice. Please run again and choose 1-5.")

    log("Run finished.\n")

if __name__ == "__main__":
    main_menu()