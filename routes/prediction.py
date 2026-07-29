from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session
from flask import url_for

from utils.helper import validate_input
from utils.predictor import predict_crop

from database import save_prediction

prediction_bp = Blueprint(
    "prediction",
    __name__
)


@prediction_bp.route(
    "/predict",
    methods=["GET", "POST"]
)
def predict():

    # -----------------------------
    # Check Login
    # -----------------------------
    if "logged_in" not in session:

        return redirect(
            url_for("auth.login")
        )

    # -----------------------------
    # Open Prediction Page
    # -----------------------------
    if request.method == "GET":

        return render_template(

            "predict.html",

            username=session["full_name"]

        )

    # -----------------------------
    # Validate Input
    # -----------------------------
    if not validate_input(request.form):

        return render_template(

            "predict.html",

            username=session["full_name"],

            error="Please enter valid numeric values."

        )

    # -----------------------------
    # Predict Top 4 Crops
    # -----------------------------
    recommendations = predict_crop(

        request.form["N"],
        request.form["P"],
        request.form["K"],
        request.form["temperature"],
        request.form["humidity"],
        request.form["ph"],
        request.form["rainfall"]

    )

    # -----------------------------
    # Best Crop
    # -----------------------------
    best_crop = recommendations[0]

    best_crop["image"] = (

        "images/crops/" +

        best_crop["crop"].lower() +

        ".jpg"

    )

    # -----------------------------
    # Other Crops
    # -----------------------------
    other_crops = recommendations[1:]

    for crop in other_crops:

        crop["image"] = (

            "images/crops/" +

            crop["crop"].lower() +

            ".jpg"

        )

    # -----------------------------
    # Save Prediction History
    # -----------------------------
    save_prediction(

        session["user_id"],

        float(request.form["N"]),
        float(request.form["P"]),
        float(request.form["K"]),

        float(request.form["temperature"]),
        float(request.form["humidity"]),
        float(request.form["ph"]),
        float(request.form["rainfall"]),

        recommendations[0]["crop"],
        recommendations[0]["confidence"],

        recommendations[1]["crop"],
        recommendations[1]["confidence"],

        recommendations[2]["crop"],
        recommendations[2]["confidence"],

        recommendations[3]["crop"],
        recommendations[3]["confidence"]

    )

    # -----------------------------
    # Result Page
    # -----------------------------
    return render_template(

        "result.html",

        username=session["full_name"],

        best_crop=best_crop,

        other_crops=other_crops

    )