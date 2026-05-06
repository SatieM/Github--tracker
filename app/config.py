import os
from dotenv import load_dotenv

load_dotenv()




class Config:
    SECRET_KEY = os.getenv("SECRET_KEY","default-secret")
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

    SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    