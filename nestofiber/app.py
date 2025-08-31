# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# import requests

# app = Flask(__name__)
# CORS(app)  # Allow requests from frontend

# # ------------------ Email Function ------------------
# def send_email(to_email, subject, message):
#     from_email = "aarpitsingh246@gmail.com"
#     password = "Ansh@3920"  # Use Gmail App Password

#     msg = MIMEMultipart()
#     msg['From'] = from_email
#     msg['To'] = to_email
#     msg['Subject'] = subject
#     msg.attach(MIMEText(message, 'plain'))

#     server = smtplib.SMTP('smtp.gmail.com', 587)
#     server.starttls()
#     server.login(from_email, password)
#     server.send_message(msg)
#     server.quit()

# # ------------------ WhatsApp Function ------------------
# def send_whatsapp(phone, message):
#     url = "http://192.168.0.6:21465/api/NESTOCAST_MEDIA/send-message"  # Your WhatsApp API
#     headers = {
#         "Content-Type": "application/json",
#         "Authorization": "Bearer $2b$10$T7voRfRSpD2.kuCS1ZsPPuSX4up2lr1YG9NCMiusIYkw7iCm6K_7i"
#     }
#     payload = {
#         "phone": phone,
#         "isGroup": False,
#         "isNewsletter": False,
#         "isLid": False,
#         "message": message
#     }
#     try:
#         response = requests.post(url, json=payload, headers=headers, timeout=10)
#         return response.status_code, response.text
#     except Exception as e:
#         return None, str(e)

# # ------------------ Contact Endpoint ------------------
# @app.route("/send-contact", methods=["POST"])
# def send_contact():
#     data = request.json

#     name = data.get("name")
#     email = data.get("email")
#     mobile = data.get("mobile")
#     message = data.get("message")

#     # 1️⃣ Send email to admin
#     admin_subject = f"New Contact Form Submission from {name}"
#     admin_message = f"""
#     Name: {name}
#     Email: {email}
#     Mobile: {mobile}
#     Message: {message}
#     """
#     send_email("aarpitsingh246@gmail.com", admin_subject, admin_message)

#     # 2️⃣ Send auto-reply to user
#     user_subject = "Thanks for contacting us!"
#     user_message = f"Hi {name},\n\nThank you for reaching out. We will get back to you soon."
#     send_email(email, user_subject, user_message)

#     # 3️⃣ Send WhatsApp message to admin
#     whatsapp_message = f"📩 New Contact Submission\n👤 Name: {name}\n📱 Mobile: {mobile}\n📧 Email: {email}\n💬 Message: {message}"
#     whatsapp_status, whatsapp_response = send_whatsapp("918005243920", whatsapp_message)

#     return jsonify({
#         "status": "success",
#         "message": "Emails sent and WhatsApp attempted.",
#         "whatsapp_status": whatsapp_status,
#         "whatsapp_response": whatsapp_response
#     })

# if __name__ == "__main__":
#     app.run(host="0.0.0.0", port=5000, debug=True)

