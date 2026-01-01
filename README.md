# 📧 Bulk Email Sender (Python + SMTP + Excel Automation)

This script allows you to **send automated bulk emails** using:
- SMTP protocol
- Email template file
- Excel spreadsheet (.xlsx)
- Environment variables stored securely in `.env`

It reads a mail template, replaces text dynamically based on Excel values, and sends emails one-by-one — with optional delay to reduce spam risk.



## 🚀 Features
✔ Reads email template from a text file  
✔ Loads recipient list and variables from Excel  
✔ Validates email addresses before sending  
✔ Sends each email individually using secure TLS  
✔ Delay (`time.sleep`) prevents SMTP rate-limit/spam blocking  
✔ Environment variables keep credentials secure  
✔ Detailed print logs for runtime status


## 🛠 Requirements
Python 3

Install dependencies:
`pip install -r requirements.txt`

## 🔐 Environment Variables (.env)
Create a .env file in the project root and copy the following code:


SMTP_ADDRESS="smtp.yourserver.com"
SENDER_EMAIL="your-email@example.com"
PASSWORD="your_email_password"
DATA_PATH="./data.xlsx"
DEMO_MAIL_PATH="./template.txt"


#### 📊 Excel Format Requirements
* _****Your Excel file must contain a column named Email.****_
* All other columns will be used for dynamic text replacement in the template.

Example: Check demo_data.xlsx

#### 📨 Email Template Format

* The mail content is loaded from a text file.
* _**Your template must have two new line gaps between subject and body!**_
* Placeholders must match column names exactly.

Example: Check template.txt

### ▶️ Usage

Run the script:
`python script.py`

### 🧠 Notes

* A 5-second delay is included after each message (time.sleep(5)) to help avoid spam filtering.
* Invalid email addresses will pause execution and ask whether to continue.
* Errors are reported clearly using SystemExit.

### 🧰 Troubleshooting
* Demo Mail File Not found! -> Check DEMO_MAIL_PATH in .env
* Data File Not found! ->	Ensure DATA_PATH points to a valid Excel file
* LoginError: Invalid Credentials! ->	Check SMTP email + password
* SMTP blocks messages / goes to spam	-> Increase delay or use provider-approved SMTP service

### 🧾 License
You may use and modify this script freely.

