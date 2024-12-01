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

# class OTP(SQLModel, table=True):
#     __tablename__ = "otp" 
#     id: Optional[int] = Field(default=None, primary_key=True)
#     user_id: int = Field(foreign_key="users.id", nullable=False)  # Foreign Key
#     otp_code: str = Field(nullable=False, max_length=6)  # OTP Code
#     created_at: datetime = Field(default_factory=datetime.utcnow)  # Timestamp
#     expires_at: datetime = Field(nullable=False)  # Expiry Timestamp
    
#     user: "User" = Relationship(back_populates="otps")  # Relationship with User
