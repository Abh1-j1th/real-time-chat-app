from flask import Blueprint, render_template
from flask_login import login_required

chat_bp = Blueprint("chat", __name__) #chat : Blueprint name. __name__ : Tells flask where this blueprint lives

@chat_bp.route("/")
@login_required
def home():
    return render_template("index.html")


