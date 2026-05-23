from flask_socketio import send
from flask_login import current_user

from app.extensions import socketio

@socketio.on("message")
def handle_message(message):

    data = {
        "username": current_user.username,
        "message": message
    }

    send(data, broadcast=True)