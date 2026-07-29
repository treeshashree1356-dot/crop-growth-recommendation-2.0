import sqlite3
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

DATABASE = "users.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    return conn


# ==========================================
# CREATE TABLES
# ==========================================

def create_users_table():

    conn = get_connection()

    cursor = conn.cursor()

    # --------------------------------------
    # USERS TABLE
    # --------------------------------------

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            full_name TEXT NOT NULL,

            email TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL

        )

    """)

    # --------------------------------------
    # PREDICTION HISTORY
    # --------------------------------------

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS prediction_history(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            nitrogen REAL,

            phosphorus REAL,

            potassium REAL,

            temperature REAL,

            humidity REAL,

            ph REAL,

            rainfall REAL,

            best_crop TEXT,

            best_confidence REAL,

            second_crop TEXT,

            second_confidence REAL,

            third_crop TEXT,

            third_confidence REAL,

            fourth_crop TEXT,

            fourth_confidence REAL,

            prediction_date DATETIME DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(user_id)
            REFERENCES users(id)

        )

    """)

    conn.commit()

    conn.close()


# ==========================================
# REGISTER USER
# ==========================================

def register_user(

        full_name,

        email,

        password

):

    conn = get_connection()

    cursor = conn.cursor()

    hashed_password = generate_password_hash(password)

    cursor.execute(

        """

        INSERT INTO users(

            full_name,

            email,

            password

        )

        VALUES(

            ?,?,?

        )

        """,

        (

            full_name,

            email,

            hashed_password

        )

    )

    conn.commit()

    conn.close()


# ==========================================
# GET USER BY EMAIL
# ==========================================

def get_user_by_email(email):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM users

        WHERE email=?

        """,

        (

            email,

        )

    )

    user = cursor.fetchone()

    conn.close()

    return user
# ==========================================
# LOGIN USER
# ==========================================

def login_user(

        email,

        password

):

    user = get_user_by_email(email)

    if user is None:

        return None

    if check_password_hash(

            user["password"],

            password

    ):

        return user

    return None


# ==========================================
# SAVE PREDICTION
# ==========================================

def save_prediction(

        user_id,

        nitrogen,

        phosphorus,

        potassium,

        temperature,

        humidity,

        ph,

        rainfall,

        best_crop,

        best_confidence,

        second_crop,

        second_confidence,

        third_crop,

        third_confidence,

        fourth_crop,

        fourth_confidence

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        INSERT INTO prediction_history(

            user_id,

            nitrogen,

            phosphorus,

            potassium,

            temperature,

            humidity,

            ph,

            rainfall,

            best_crop,

            best_confidence,

            second_crop,

            second_confidence,

            third_crop,

            third_confidence,

            fourth_crop,

            fourth_confidence

        )

        VALUES(

            ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?

        )

        """,

        (

            user_id,

            nitrogen,

            phosphorus,

            potassium,

            temperature,

            humidity,

            ph,

            rainfall,

            best_crop,

            best_confidence,

            second_crop,

            second_confidence,

            third_crop,

            third_confidence,

            fourth_crop,

            fourth_confidence

        )

    )

    conn.commit()

    conn.close()


# ==========================================
# GET ALL HISTORY OF USER
# ==========================================

def get_prediction_history(user_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM prediction_history

        WHERE user_id=?

        ORDER BY prediction_date DESC

        """,

        (

            user_id,

        )

    )

    history = cursor.fetchall()

    conn.close()

    return history
# ==========================================
# GET SINGLE PREDICTION
# ==========================================

def get_prediction(prediction_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM prediction_history

        WHERE id=?

        """,

        (

            prediction_id,

        )

    )

    prediction = cursor.fetchone()

    conn.close()

    return prediction


# ==========================================
# DELETE PREDICTION
# ==========================================

def delete_prediction(

        prediction_id,

        user_id

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        DELETE FROM prediction_history

        WHERE id=?

        AND user_id=?

        """,

        (

            prediction_id,

            user_id

        )

    )

    conn.commit()

    conn.close()


# ==========================================
# TOTAL PREDICTIONS
# ==========================================

def total_predictions(user_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT COUNT(*) AS total

        FROM prediction_history

        WHERE user_id=?

        """,

        (

            user_id,

        )

    )

    total = cursor.fetchone()["total"]

    conn.close()

    return total


# ==========================================
# LATEST PREDICTION
# ==========================================

def latest_prediction(user_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM prediction_history

        WHERE user_id=?

        ORDER BY prediction_date DESC

        LIMIT 1

        """,

        (

            user_id,

        )

    )

    latest = cursor.fetchone()

    conn.close()

    return latest
# ==========================================
# CHECK USER EXISTS
# ==========================================

def user_exists(email):

    user = get_user_by_email(email)

    return user is not None


# ==========================================
# GET USER BY ID
# ==========================================

def get_user_by_id(user_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        SELECT *

        FROM users

        WHERE id=?

        """,

        (

            user_id,

        )

    )

    user = cursor.fetchone()

    conn.close()

    return user


# ==========================================
# CLEAR HISTORY OF USER (Optional)
# ==========================================

def clear_history(user_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(

        """

        DELETE FROM prediction_history

        WHERE user_id=?

        """,

        (

            user_id,

        )

    )

    conn.commit()

    conn.close()


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

def initialize_database():

    create_users_table()


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    initialize_database()

    print("=" * 50)
    print("AgriSmart Database Initialized Successfully")
    print("=" * 50)
    