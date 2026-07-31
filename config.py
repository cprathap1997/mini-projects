'''birthday_wisher/
│
├── venv/                  # Virtual environment (isolated Python)
│
├── app/
│   ├── __init__.py       # App factory (later)
│   ├── models.py         # Database models
│   ├── routes.py         # Routes (later)
│   ├── scheduler.py      # APScheduler (later)
│   └── email_utils.py    # Email logic (later)
│
├── templates/            # HTML files (later)
├── static/               # CSS, JS
│
├── config.py             # Configuration file
├── app.py                # Entry point
├── requirements.txt      # Dependencies
├── .env                  # Environment variables (recommended)
└── README.md'''

# import os
# from dotenv import load_dotenv

# load_dotenv()  # 👈 loads .env file

# class Config:
#     SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
#     SQLALCHEMY_TRACK_MODIFICATIONS = False
#     SECRET_KEY = os.getenv("SECRET_KEY")
  

#     # Mail config (we'll use later)
#     MAIL_SERVER = "smtp.gmail.com"
#     MAIL_PORT = 587
#     MAIL_USE_TLS = True
#     MAIL_USERNAME = os.getenv("EMAIL_USER")
#     MAIL_PASSWORD = os.getenv("EMAIL_PASS")

import os
from dotenv import load_dotenv

load_dotenv()  # Load .env

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

