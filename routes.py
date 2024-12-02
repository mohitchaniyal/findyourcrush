from flask import render_template, request, jsonify
from utils import generate_numeric_otp
from datetime import datetime, timedelta
from app import db
from models import OTP


def register_route(app, db):
    @app.route("/")
    def hello_world():
        return render_template(
            "base.html",
            data={"Login": ['A', "b", "c"], "Text": ['X', "Y"], 'Anil': ['Movies', "Images"]},
            loged_in=False,
            login_show_up=[
                {"name": "mohit", "review": "dash dahs dhas adhads asdhasd hadsahads"},
                {"name": "Rohit", "review": "dash dahs dhas adhads asdhasd hadsahads"}
            ]
        )

    @app.route("/api/otp", methods=['GET'])
    def get_otp():
        email = request.args.get('email')
        if not email:
            return jsonify({"error": "Email is required"}), 400

        # Generate OTP
        otp_code = generate_numeric_otp()
        expires_at = datetime.utcnow() + timedelta(minutes=2)

        # Save OTP to the database
        otp_entry = OTP(email=email, otp_code=otp_code, expires_at=expires_at)
        db.session.add(otp_entry)
        db.session.commit()

        print(f"OTP for {email}: {otp_code}")
        return jsonify({"message": "OTP has been sent to your email."}), 200

    @app.route("/api/validate-otp", methods=['POST'])
    def validate_otp():
        data = request.json
        email = data.get('email')
        otp_code = data.get('otp_code')
        print(email,otp_code)
        if not email or not otp_code:
            return jsonify({"error": "Email and OTP code are required"}), 400

        # Fetch the OTP from the database
        otp_entry = OTP.query.filter_by(email=email, otp_code=otp_code).first()

        if not otp_entry:
            return jsonify({"error": "Invalid OTP"}), 400

        # Check if the OTP is expired
        if datetime.utcnow() > otp_entry.expires_at:
            return jsonify({"error": "OTP has expired"}), 400

        # OTP is valid
        return jsonify({"message": "OTP is valid"}), 200

    @app.route("/signup", methods=['POST'])
    def signup():
        email = request.args.get('email')
        password = request.args.get('password')
        number = request.args.get('number')

        if not email or not password or not number:
            return jsonify({"error": "Email, password, and number are required"}), 400

        # Check if the OTP is validated (optional integration with OTP flow)
        otp_entry = OTP.query.filter_by(email=email).order_by(OTP.created_at.desc()).first()

        if not otp_entry or datetime.utcnow() > otp_entry.expires_at:
            return jsonify({"error": "OTP validation required"}), 400

        return jsonify({"message": "Signup successful!"}), 200
