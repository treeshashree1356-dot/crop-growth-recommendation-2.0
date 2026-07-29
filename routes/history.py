from flask import send_file

from utils.pdf_generator import generate_prediction_pdf

from flask import Blueprint
from flask import render_template
from flask import session
from flask import redirect
from flask import url_for

from database import get_prediction_history
from database import get_prediction
from database import delete_prediction

history_bp = Blueprint(
    "history",
    __name__
)


# =====================================
# Prediction History
# =====================================

@history_bp.route("/history")
def history():

    if "logged_in" not in session:
        return redirect(url_for("auth.login"))

    print("=" * 50)
    print("SESSION USER ID :", session["user_id"])
    print("FULL NAME       :", session["full_name"])
    print("=" * 50)

    history = get_prediction_history(session["user_id"])

    print("TOTAL HISTORY :", len(history))
    print(history)

    return render_template(
        "history.html",
        history=history,
        username=session["full_name"]
    )


# =====================================
# Prediction Details
# =====================================

@history_bp.route(
    "/history/<int:prediction_id>"
)
def prediction_details(prediction_id):

    if "logged_in" not in session:

        return redirect(
            url_for("auth.login")
        )

    prediction = get_prediction(

        prediction_id

    )

    if prediction is None:

        return redirect(

            url_for("history.history")

        )

    return render_template(

        "history_details.html",

        prediction=prediction,

        username=session["full_name"]

    )


# =====================================
# Delete Prediction
# =====================================

@history_bp.route(
    "/history/delete/<int:prediction_id>"
)
def delete_history(prediction_id):

    if "logged_in" not in session:

        return redirect(
            url_for("auth.login")
        )

    delete_prediction(

        prediction_id,

        session["user_id"]

    )

    return redirect(

        url_for("history.history")

    )
@history_bp.route("/download/<int:prediction_id>")
def download_pdf(prediction_id):

    if "logged_in" not in session:

        return redirect(
            url_for("auth.login")
        )

    prediction = get_prediction(prediction_id)

    if prediction is None:

        return redirect(
            url_for("history.history")
        )

    pdf = generate_prediction_pdf(

        prediction,

        session["full_name"]

    )

    return send_file(

        pdf,

        as_attachment=True,

        download_name="Crop_Recommendation_Report.pdf",

        mimetype="application/pdf"

    )
