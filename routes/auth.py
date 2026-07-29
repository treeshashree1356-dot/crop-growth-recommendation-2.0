from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import session

from database import register_user
from database import login_user
from database import get_user_by_email

auth_bp = Blueprint(
    "auth",
    __name__
)


# ---------------------------
# Register
# ---------------------------

@auth_bp.route(
    "/register",
    methods=["GET", "POST"]
)
def register():

    if request.method == "GET":

        return render_template(
            "register.html"
        )

    full_name = request.form["full_name"].strip()

    email = request.form["email"].strip().lower()

    password = request.form["password"]

    confirm_password = request.form["confirm_password"]

    print("Full Name :", full_name)
    print("Email :", email)

    if password != confirm_password:

        print("Passwords don't match")

        return render_template(

            "register.html",

            error="Passwords do not match."

        )

    if get_user_by_email(email):

        print("Email already exists")

        return render_template(

            "register.html",

            error="Email already registered."

        )

    print("Saving user...")

    register_user(

        full_name,

        email,

        password

    )

    print("User Saved Successfully")

    return redirect(

        url_for("auth.login")

    )

# ---------------------------
# Login
# ---------------------------

@auth_bp.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "GET":

        return render_template(
            "login.html"
        )

    email = request.form["email"].strip().lower()

    password = request.form["password"]

    user = login_user(
        email,
        password
    )

    if not user:

        return render_template(
            "login.html",
            error="Invalid email or password."
        )

    session["logged_in"] = True

    session["user_id"] = user["id"]

    session["full_name"] = user["full_name"]

    session["email"] = user["email"]

    session["role"] = user["role"]

    return redirect(
        url_for("home.home")
    )


# ---------------------------
# Logout
# ---------------------------

@auth_bp.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("auth.login")
    )