from flask import Blueprint
from flask import render_template
from flask import session
from flask import redirect
from flask import url_for


home_bp = Blueprint(
    "home",
    __name__
)


@home_bp.route("/")
def home():

    if "logged_in" not in session:
        return redirect(url_for("auth.login"))

    return render_template(
        "index.html",
        username=session.get("full_name"),
        role=session.get("role")
    )


@home_bp.route("/about")
def about():

    if "logged_in" not in session:
        return redirect(url_for("auth.login"))

    return render_template(
        "about.html",
        username=session.get("full_name"),
        role=session.get("role")
    )