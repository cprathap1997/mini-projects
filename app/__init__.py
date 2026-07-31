from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config
import os

db = SQLAlchemy()

# ✅ Import mail instance
from .mail_service import mail


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ✅ Initialize extensions
    db.init_app(app)
    mail.init_app(app)   # ✅ FIXED: correct place

    with app.app_context():
        from app import models
        db.create_all()

        from app.routes import bp
        app.register_blueprint(bp)
    mail.init_app(app)
    # ✅ Start scheduler only once (avoid duplicate runs)
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        from app.scheduler import start_scheduler
        start_scheduler()

    return app