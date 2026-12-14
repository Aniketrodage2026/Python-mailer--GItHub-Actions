import os
import smtplib
import ssl
from email.message import EmailMessage


def send_mail(workflow_name, repo_name, workflow_run_id):
    mail_settings = {
        name: os.environ.get(name, "")
        for name in ("SENDER_EMAIL", "SENDER_PASSWORD", "RECEIVER_EMAIL")
    }
    missing = [name for name, value in mail_settings.items() if not value.strip()]
    if missing:
        raise SystemExit(f"Missing mail settings: {', '.join(missing)}")

    sender_email = mail_settings["SENDER_EMAIL"]
    sender_password = mail_settings["SENDER_PASSWORD"]
    receiver_email = mail_settings["RECEIVER_EMAIL"]

    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = f"Test email from {repo_name}"
    msg.set_content(
        f"This test email was sent by the manually triggered workflow {workflow_name} in {repo_name}.\n"
        f"Run ID: {workflow_run_id}\n"
        "Check the workflow run for details."
    )

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
        server.starttls(context=ssl.create_default_context())
        server.login(sender_email, sender_password)
        server.send_message(msg)

    print("Email sent successfully")


if __name__ == "__main__":
    send_mail(
        os.environ["WORKFLOW_NAME"],
        os.environ["REPO_NAME"],
        os.environ["WORKFLOW_RUN_ID"],
    )
