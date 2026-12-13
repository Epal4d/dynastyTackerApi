from models import db

class Team(db.Model):
    __tablename__ = "team"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    offensive_playbook = db.Column(db.String, nullable=False)
    defensive_playbook = db.Column(db.String, nullable=False)
    overall = db.Column(db.Integer, nullable=False)
    offensive_rating = db.Column(db.Integer, nullable=False)
    defensive_rating = db.Column(db.Integer, nullable=False)


    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "user_id": self.user_id,
            "offensive_playbook": self.offensive_playbook,
            "defensive_playbook": self.defensive_playbook,
            "overall": self.overall,
            "offensive_rating": self.offensive_rating,
            "defensive_rating": self.defensive_rating,
        }