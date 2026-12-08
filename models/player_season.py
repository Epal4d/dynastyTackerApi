from models import db

class PlayerSeason(db.Model):
    __tablename__ = "player_season"

    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey("player.id"), nullable = False)
    season_id = db.Column(db.Integer, db.ForeignKey("season.id"), nullable =False)
    class_year = db.Column(db.String, nullable=False)
    position = db.Column(db.String, nullable=False)
    nil = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String, nullable=False)
    overall = db.Column(db.Integer, nullable=False)