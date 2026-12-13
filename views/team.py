from flask import Blueprint, jsonify, request
from models import Team, db

team_bp = Blueprint("team", __name__)

@team_bp.route("/teams", methods=["GET"])
def get_teams():
    teams = Team.query.all()
    return jsonify([team.to_dict() for team in teams])

@team_bp.route("/teams", methods=["POST"])
def create_teams():
    data = request.get_json()
    team = Team(
        name=data["name"],
        user_id=data["user_id"],
        offensive_playbook=data["offensive_playbook"],
        defensive_playbook=data["defensive_playbook"],
        overall=data["overall"],
        defensive_rating=data["defensive_rating"],
        offensive_rating=data["offensive_rating"],
    )
    db.session.add(team)
    db.session.commit()
    return jsonify(team.to_dict()), 201