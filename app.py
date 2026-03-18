from flask import Flask, render_template, request
import pandas as pd
import smtplib
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    
    filepath = os.path.join("uploads", file.filename)
    file.save(filepath)

    data = pd.read_excel(filepath)

    # Gmail setup
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login("hariompatidar637747@gmail.com", "zfcs isyw slxa dtru")

    for index, row in data.iterrows():
        name = row["Name"]
        email = row["Email"]
        attendance = row["Attendance"]

        # 🔥 CONDITION LOGIC
        if attendance < 75:
            subject = "Attendance Warning "
            body = f"""
Hello {name},

Your attendance is {attendance}%.

You are DEBARRED for this week due to low attendance.

Please improve your attendance.
"""
        else:
            subject = "Attendance Report"
            body = f"""
Hello {name},

Your attendance is {attendance}%.

Keep up the good work!
"""

        message = f"Subject: {subject}\n\n{body}"

        # ✅ Correct sender email
        server.sendmail("hariompatidar637747@gmail.com", email, message)

        print(f"Mail sent to {name}")

    server.quit()

    return "Emails sent successfully ✅"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)