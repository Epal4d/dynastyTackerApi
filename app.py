from flask import Flask
from config import Config
from models import db
from views.player import player_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    app.register_blueprint(player_bp)


    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5001)