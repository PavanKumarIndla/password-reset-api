from flask import Flask, request, jsonify
from flask_mail import Mail, Message
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ---------------- MAIL CONFIG ---------------- #

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USERNAME'] = 'kumarindla1270@gmail.com'
app.config['MAIL_PASSWORD'] = 'bozl wxin pxpm wuay'
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_DEFAULT_SENDER'] = 'kumarindla1270@gmail.com'

mail = Mail(app)

# ---------------- HOME ---------------- #

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": True,
        "message": "Flask Mail Server Running..."
    })

# ---------------- SEND RESET EMAIL ---------------- #

@app.route("/send-mail", methods=["GET"])
def send_mail():

    recipient_email = "palayithirumalesh@gmail.com"

    reset_link = "https://kumarnewpasswordreset.netlify.app/"

    msg = Message(
        subject="Reset Password",
        recipients=[recipient_email]
    )

    msg.body = f"""
Hello,

Click the link below to reset your password.

{reset_link}

If you did not request this password reset, please ignore this email.

Thank You.
"""

    mail.send(msg)

    return jsonify({
        "status": True,
        "message": "Reset Password email sent successfully."
    })

# ---------------- RESET PASSWORD ---------------- #

@app.route("/reset-password", methods=["POST"])
def reset_password():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": False,
            "message": "Invalid request."
        }), 400

    password = data.get("password")
    confirm_password = data.get("confirm_password")

    if not password or not confirm_password:
        return jsonify({
            "status": False,
            "message": "Password and Confirm Password are required."
        }), 400

    if password != confirm_password:
        return jsonify({
            "status": False,
            "message": "Passwords do not match."
        }), 400

    print("=================================")
    print("Password         :", password)
    print("Confirm Password :", confirm_password)
    print("=================================")

    # -------------------------------
    # Update password in database here
    # Example:
    # UPDATE users SET password = new_password WHERE email = user_email
    # -------------------------------

    return jsonify({
        "status": True,
        "message": "Password Updated Successfully."
    }), 200

# ---------------- RUN ---------------- #

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)