from models import db

class User(db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    system_type = db.Column(db.String, nullable=False)
    gamer_id = db.Column(db.String)
