from models import db

class PlayerNote(db.Model):
    __tablename__ = "player_note"

    id = db.Column (db.Integer, primary_key= True)
    player_id = db.Column (db.Integer, db.ForeignKey("player.id"), nullable=False)
    notes = db.Column (db.String, nullable=False)
    created_at = db.Column(db.Date, nullable=False)
    type = db.Column(db.String, nullable=False)
    target_position = db.Column(db.String, nullable=False)
    target_year = db.Column(db.Integer, nullable=False)