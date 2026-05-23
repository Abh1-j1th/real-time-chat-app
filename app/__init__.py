from flask import Flask, redirect, url_for
from flask_login import current_user

from .config import Config

from .extensions import (
    db,
    socketio,
    login_manager
)

from .chat.routes import chat_bp
from .auth.routes import auth_bp

from .chat import socket_events

from .models import User


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    socketio.init_app(app)
    login_manager.init_app(app)

    login_manager.login_view = "auth.login"

    app.register_blueprint(
        chat_bp,
        url_prefix="/chat"
    )

    app.register_blueprint(
        auth_bp,
        url_prefix="/auth"
    )

    @app.route("/")
    def index():

        if current_user.is_authenticated:
            return redirect(url_for("chat.home"))

        return redirect(url_for("auth.login"))

    return app