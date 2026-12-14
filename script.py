import os
import smtplib
import ssl
from email.message import EmailMessage


def send_mail(workflow_name, repo_name, workflow_run_id):
    sender_email = os.environ["SENDER_EMAIL"]
    sender_password = os.environ["SENDER_PASSWORD"]
    receiver_email = os.environ["RECEIVER_EMAIL"]

    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = f"Workflow {workflow_name} failed for repo {repo_name}"
    msg.set_content(
        f"The workflow {workflow_name} failed for repository {repo_name}.\n"
        f"Run ID: {workflow_run_id}\n"
        "Please check the logs for details."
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
