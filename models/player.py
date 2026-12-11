from models import db 

class Player(db.Model):
    __tablename__ = "player"

    id = db.Column (db.Integer, primary_key=True)
    team_id = db.Column (db.Integer, db.ForeignKey("team.id"), nullable=False)
    name = db.Column(db.String, nullable=False)
    recruited_position = db.Column (db.String, nullable=False)
    recruiting_status = db.Column (db.String, nullable=False)
    pipeline = db.Column (db.Integer)
    star_rating = db.Column (db.Integer)
    interest_level = db.Column (db.Integer)
    committed_date = db.Column (db.Date)

    def to_dict(self):
        return {
            "id": self.id,
            "team_id": self.team_id,
            "name": self.name,
            "recruited_position": self.recruited_position,
            "recruiting_status": self.recruiting_status,
            "pipeline": self.pipeline,
            "star_rating": self.star_rating,
            "interest_level": self.interest_level,
            "committed_date": self.committed_date.isoformat() if self.committed_date else None,
    }