from app import db
from typing import Optional, List
from datetime import datetime

class User(db.Model):
    __tablename__ = "users" 
    id = db.Column(db.Integer, primary_key=True)  # Primary Key
    username = db.Column(db.String(80), nullable=False, unique=True)  # Username
    email = db.Column(db.String(120), nullable=False, unique=True)  # Email
    password = db.Column(db.String(200), nullable=False)  # Hashed Password
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # Timestamp
    
    # otps: List["OTP"] = Relationship(back_populates="user")  # Relationship with OTP

class OTP(db.Model):
    __tablename__ = "otp"
    
    id = db.Column(db.Integer, primary_key=True,autoincrement=True)
    email = db.Column(db.String(120), nullable=False)  # Email address
    otp_code = db.Column(db.String(6), nullable=False)  # OTP Code
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # Creation timestamp
    expires_at = db.Column(db.DateTime, nullable=False)  # Expiry timestamp
    
#     user: "User" = Relationship(back_populates="otps")  # Relationship with User
