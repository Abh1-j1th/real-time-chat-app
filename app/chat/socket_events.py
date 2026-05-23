from flask_socketio import send
from flask_login import current_user

from app.extensions import socketio, db
from app.models import Message


@socketio.on("message")
def handle_message(message):

    # Create message object
    new_message = Message(
        content=message,
        sender_id=current_user.id,
        message_type="broadcast"
    )

    # Save to database
    db.session.add(new_message)
    db.session.commit()

    # Data to broadcast
    data = {
        "username": current_user.username,
        "message": message,
        "timestamp": new_message.timestamp.strftime("%H:%M")
    }

    # Send to all connected clients
    send(data, broadcast=True)