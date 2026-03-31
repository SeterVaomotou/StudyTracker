from flask import Blueprint

bp = Blueprint("main", __name__)

@bp.route("/")
def home():
    return "Hello, world!"

@bp.route("/about")
def about():
    return "This is the About page"