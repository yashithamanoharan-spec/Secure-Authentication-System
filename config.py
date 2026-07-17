import os

class Config:
    SECRET_KEY = "mysecretkey123"

    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:admin123@localhost/secure_auth"

    SQLALCHEMY_TRACK_MODIFICATIONS = False