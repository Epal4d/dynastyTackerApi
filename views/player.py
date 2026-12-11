from flask import Blueprint, jsonify, request
from models import Player, db

player_bp = Blueprint("player", __name__)

@player_bp.route("/players", methods=["GET"])
def get_players():
    players = Player.query.all()
    return jsonify([player.to_dict() for player in players])

@player_bp.route("/players", methods=["POST"])
def create_players():
    data = request.get_json()
    player = Player(
        team_id=data["team_id"],
        name=data["name"],
        recruited_position=data["recruited_position"],
        recruiting_status=data["recruiting_status"],
        star_rating=data.get("star_rating"),
        interest_level=data.get("interest_level"),
        pipeline=data.get("pipeline"),
    )
    db.session.add(player)
    db.session.commit()
    return jsonify(player.to_dict()), 201