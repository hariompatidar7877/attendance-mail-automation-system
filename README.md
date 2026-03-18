# 📊 Attendance Mail Automation System

## 🚀 Overview
This project is a Flask-based web application that automates sending attendance emails to students using Excel data.

## 💡 Features
- Upload Excel file
- Automatically read student data
- Send emails using Gmail SMTP
- Conditional logic:
  - Attendance < 75% → Debar Warning
  - Attendance ≥ 75% → Normal Message
- Chatbot-style UI

## 🛠️ Tech Stack
- Python
- Flask
- Pandas
- SMTP (Gmail)
- HTML/CSS/JS

## 📂 How It Works
1. User uploads Excel file
2. Backend reads data using Pandas
3. Loop processes each student
4. Emails are sent automatically

## 📊 Excel Format
| Name | Email | Attendance |
|------|-------|-----------|

## ⚙️ Setup Instructions
```bash
pip install flask pandas openpyxl
python app.py

---


Terminal me:

```bash
git init
git add .
git commit -m "Initial commit - Attendance Mail Automation System"
git branch -M main
git remote add origin https://github.com/your-username/attendance-mail-automation-system.git
git push -u origin main
