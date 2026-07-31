from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config
from app.scheduler import start_scheduler
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    with app.app_context():
        from app import models
        db.create_all()

        from app.routes import bp
        app.register_blueprint(bp)

    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        from app.scheduler import start_scheduler
        start_scheduler()
    
    return app

