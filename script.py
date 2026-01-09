import os
import re
import smtplib
import socket
import time
import pandas as pd
from dotenv import load_dotenv
from email.message import EmailMessage

SENDER_MAIL_QUANTITY = 5
DELAY_TIME = 5

load_dotenv()


def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None


print("Starting...")
try:
    print("Reading Mail...")
    with open(os.getenv("MAIL_PATH"), encoding="utf-8") as demo_mail:
        demo_mail_txt = demo_mail.read()
except FileNotFoundError:
    raise SystemExit("Mail File Not found!")
except Exception as e:
    raise SystemExit(f"Error reading mail template: {e}")

# Reading Excel Data
try:
    print("Reading Excel Data...")
    data = pd.read_excel(os.getenv("DATA_PATH"))
except FileNotFoundError:
    raise SystemExit("Data File Not found!")
except Exception as e:
    raise SystemExit(f"Error reading data: {e}")

# Reading Mails

# Sending mails
try:
    connection = smtplib.SMTP(os.getenv("SMTP_ADDRESS"), port=587)
    connection.starttls()
except socket.gaierror:
    raise SystemExit("⚠️ Check your internet connection!")
except Exception as e:
    raise SystemExit(f"⚠️ Unexpected Error: {e}!")

print("Sending Mails...")

j = 1
for i in range(len(data)):
    if j > SENDER_MAIL_QUANTITY:
        j = 1
    sender_email = os.getenv(f"SENDER_EMAIL_{j}")
    password = os.getenv(f"SENDER_EMAIL_{j}_PASSWORD")
    j += 1
    try:
        connection.login(sender_email, password)
    except smtplib.SMTPAuthenticationError:
        raise SystemExit("LoginError: Invalid Credentials!")

    mail_subject = demo_mail_txt.split("\n\n")[0].split(":")[1].strip()
    final_mail = demo_mail_txt.split("\n\n")[1]
    for heading, series in list(data.items())[:-1]:
        final_mail = final_mail.replace(str(heading), str(series.iloc[i]))
    else:
        try:
            receiver_email = data["Email"].iloc[i]
        except KeyError:
            raise SystemExit("'Email' Key Not Found in the Excel file!")
        if is_valid_email(receiver_email):
            msg = EmailMessage()
            msg["From"] = sender_email
            msg["To"] = receiver_email
            msg["Subject"] = mail_subject
            msg.set_content(final_mail)
            try:
                connection.send_message(msg)
                print(f"Sent -> {receiver_email} via {sender_email}")
                time.sleep(DELAY_TIME)  # Delay to avoid spam issue
            except Exception as e:
                print(f"Failed to send to {msg['To']}: {e}")
        else:
            should_continue = input(f"Invalid email: {receiver_email}\nDo you want to continue?(y/n):").lower()
            if should_continue == "y":
                continue
            else:
                break

connection.close()
print("✔️ Done")
