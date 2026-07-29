from flask import Flask
from database import create_users_table

# Import Blueprints
from routes.home import home_bp
from routes.prediction import prediction_bp
from routes.auth import auth_bp
from routes.history import history_bp


app = Flask(__name__)

# Secret Key
app.secret_key = "crop_recommendation_secret_key_2026"

# Create Database Tables
create_users_table()

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(home_bp)
app.register_blueprint(prediction_bp)
app.register_blueprint(history_bp)


@app.before_request
def initialize():
    """
    Runs before every request.
    """
    pass


if __name__ == "__main__":

    app.run(

        debug=True,

        host="0.0.0.0",

        port=5000

    )