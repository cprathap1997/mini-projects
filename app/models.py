'''
python
from app import create_app, db
from app.models import Friend
app = create_app()
with app.app_context():
    db.drop_all()
    db.create_all()
'''

from app import db
from datetime import datetime

class Friend(db.Model):
    __tablename__ = "friends"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    birthday = db.Column(db.Date, nullable=False)
    message = db.Column(db.Text, nullable=False)
    phone = db.Column(db.String(15), nullable=False)

    def __repr__(self):
        return f"<Friend {self.name}>"