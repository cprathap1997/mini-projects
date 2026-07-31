from flask import Flask
from app.extensions import db

def create_app():
    app = Flask(__name__)

    # ✅ ADD THIS CONFIG
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # ✅ THEN initialize db
    db.init_app(app)

    from app.scheduler import start_scheduler
    start_scheduler(app)

    return app