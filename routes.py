from flask import render_template, request, jsonify,Response, redirect, url_for
from utils import generate_numeric_otp
from datetime import datetime, timedelta
from app import db
from models import OTP


def register_route(app, db):
    @app.route("/")
    def home():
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
            return jsonify({"error": "Email is required"}), 200
        
        otp_code = generate_numeric_otp()
        expires_at = datetime.utcnow() + timedelta(minutes=2)

        otp_entry = OTP(email=email, otp_code=otp_code, expires_at=expires_at)
        db.session.add(otp_entry)
        db.session.commit()
        return Response("<div>OTP has been sent to your email</div>",content_type="text/html",status=200)

    @app.route("/api/signup", methods=['POST'])
    def signup():
        # request.co
        email = request.form.get('email')
        password = request.form.get('password')
        number = request.form.get('number')
        otp = request.form.get("otp")
        if not email or not password or not number:
            return Response("<div>OTP has been sent to your email</div>",content_type="text/html",status=200)

        # Check if the OTP is validated (optional integration with OTP flow)
        otp_entry = OTP.query.filter_by(email=email).order_by(OTP.created_at.desc()).first()

        if not otp_entry or datetime.utcnow() > otp_entry.expires_at:
            return Response("<div>OTP has been expired</div>",content_type="text/html",status=200)

        if otp_entry.otp_code!=otp:
            return Response("<div style='color:red'>Incorect OTP </div>",content_type="text/html",status=200)
        
        # save user to users table

        return  redirect(url_for('home')) 


    #login route
        # if login successfull
            # username password should match  and will redirect to home page
        # else 
            # return invalide user or password
    # forget password route
        # if email exsit
            # send otp to mail
                # validate otp  
                    # change password  subbmite password and update in db redirect to login page
        # else 
            # return user dostnt exist
                

