from flask import Blueprint, render_template
from flask_login import login_required

from app.models import Message

chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/")
@login_required
def home():

    return render_template("index.html")


@chat_bp.route("/history")
@login_required
def history():

    messages = Message.query.filter_by(
        message_type="broadcast"
    ).order_by(Message.timestamp.desc()).all()

    return render_template(
        "history.html",
        messages=messages
    )