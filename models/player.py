from models import db 

class Player(db.Model):
    __tablename__ = "Player"

    id = db.Column (db.Integer, primary_key=True)
    team_id = db.Column (db.Integer, db.ForeignKey("team.id"), nullable=False)
    name = db.Column(db.String, nullable=False)
    recruited_position = db.Column (db.String, nullable=False)
    recruiting_status = db.Column (db.String, nullable=False)
    pipeline = db.Column (db.Integer, nullable=False)
    star_rating = db.Column (db.Integer, nullable=False)
    interest_level = db.Column (db.Integer)
    committed_date = db.Column (db.Date)
