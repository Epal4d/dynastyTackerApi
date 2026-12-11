from flask import Blueprint, jsonify

player_bp = Blueprint("player", __name__)

@player_bp.route("/players", methods=["GET"])
def get_players():
    return jsonify({"message": "players route works"})