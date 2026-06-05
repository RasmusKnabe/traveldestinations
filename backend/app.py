from flask import Flask, jsonify, request
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from helpers import connector, auth, validators
import os
import time

app = Flask(__name__)

FRONTEND_URL = os.environ.get("FRONTEND_URL", "http://localhost")
CORS(app, origins=[FRONTEND_URL])


##############################
@app.post("/signup")
def signup():
    try:
        username = validators.validate_username()
        password = generate_password_hash(validators.validate_password())
        created_at = int(time.time())

        connection, cursor = connector.db()
        cursor.execute(
            "INSERT INTO users (username, password, created_at) VALUES (%s, %s, %s)",
            (username, password, created_at)
        )
        connection.commit()
        return "User created", 201

    except Exception as ex:
        msg = str(ex)
        if msg.startswith("company_exception"):
            field = msg.replace("company_exception ", "")
            return f"Invalid {field}", 400
        if "Duplicate entry" in msg:
            return "Username already taken", 409
        return "Internal error", 500
    finally:
        if "cursor" in locals(): cursor.close()
        if "connection" in locals(): connection.close()


##############################
@app.post("/login")
def login():
    try:
        username = validators.validate_username()
        password = request.form.get("password", "").strip()

        connection, cursor = connector.db()
        cursor.execute("SELECT * FROM users WHERE username = %s LIMIT 1", (username,))
        user = cursor.fetchone()

        if not user or not check_password_hash(user["password"], password):
            return "Invalid credentials", 401

        token = auth.create_token(user["user_pk"])
        return jsonify({"token": token})

    except Exception as ex:
        msg = str(ex)
        if msg.startswith("company_exception"):
            field = msg.replace("company_exception ", "")
            return f"Invalid {field}", 400
        return "Internal error", 500
    finally:
        if "cursor" in locals(): cursor.close()
        if "connection" in locals(): connection.close()


##############################
@app.get("/destinations")
def get_destinations():
    try:
        connection, cursor = connector.db()
        cursor.execute("SELECT * FROM destinations ORDER BY created_at DESC")
        rows = cursor.fetchall()

        for row in rows:
            if row.get("date_from"): row["date_from"] = str(row["date_from"])
            if row.get("date_to"): row["date_to"] = str(row["date_to"])

        return jsonify({"destinations": rows})

    except Exception as ex:
        return "Internal error", 500
    finally:
        if "cursor" in locals(): cursor.close()
        if "connection" in locals(): connection.close()


##############################
@app.get("/destinations/<int:destination_pk>")
def get_destination(destination_pk):
    try:
        connection, cursor = connector.db()
        cursor.execute("SELECT * FROM destinations WHERE destination_pk = %s", (destination_pk,))
        row = cursor.fetchone()

        if not row:
            return "Destination not found", 404

        if row.get("date_from"): row["date_from"] = str(row["date_from"])
        if row.get("date_to"): row["date_to"] = str(row["date_to"])

        return jsonify(row)

    except Exception as ex:
        return "Internal error", 500
    finally:
        if "cursor" in locals(): cursor.close()
        if "connection" in locals(): connection.close()


##############################
@app.post("/destinations")
def create_destination():
    try:
        user_pk = auth.verify_token()
        title = validators.validate_title()
        date_from = validators.validate_date_from()
        date_to = validators.validate_date_to()
        description = request.form.get("description", "").strip()
        location = request.form.get("location", "").strip()
        country = request.form.get("country", "").strip()
        created_at = int(time.time())

        connection, cursor = connector.db()
        cursor.execute(
            """INSERT INTO destinations (user_fk, title, date_from, date_to, description, location, country, created_at)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
            (user_pk, title, date_from, date_to, description, location, country, created_at)
        )
        connection.commit()
        return jsonify({"destination_pk": cursor.lastrowid}), 201

    except Exception as ex:
        msg = str(ex)
        if msg.startswith("company_exception"):
            field = msg.replace("company_exception ", "")
            return f"Invalid {field}", 400
        if msg in ("missing_token", "token_expired", "invalid_token"):
            return "Unauthorized", 401
        return "Internal error", 500
    finally:
        if "cursor" in locals(): cursor.close()
        if "connection" in locals(): connection.close()


##############################
@app.put("/destinations/<int:destination_pk>")
def update_destination(destination_pk):
    try:
        user_pk = auth.verify_token()
        title = validators.validate_title()
        date_from = validators.validate_date_from()
        date_to = validators.validate_date_to()
        description = request.form.get("description", "").strip()
        location = request.form.get("location", "").strip()
        country = request.form.get("country", "").strip()

        connection, cursor = connector.db()
        cursor.execute("SELECT destination_pk FROM destinations WHERE destination_pk = %s", (destination_pk,))
        if not cursor.fetchone():
            return "Destination not found", 404

        cursor.execute(
            """UPDATE destinations
               SET title=%s, date_from=%s, date_to=%s, description=%s, location=%s, country=%s
               WHERE destination_pk=%s""",
            (title, date_from, date_to, description, location, country, destination_pk)
        )
        connection.commit()
        return "Updated", 200

    except Exception as ex:
        msg = str(ex)
        if msg.startswith("company_exception"):
            field = msg.replace("company_exception ", "")
            return f"Invalid {field}", 400
        if msg in ("missing_token", "token_expired", "invalid_token"):
            return "Unauthorized", 401
        return "Internal error", 500
    finally:
        if "cursor" in locals(): cursor.close()
        if "connection" in locals(): connection.close()


##############################
@app.delete("/destinations/<int:destination_pk>")
def delete_destination(destination_pk):
    try:
        user_pk = auth.verify_token()

        connection, cursor = connector.db()
        cursor.execute("SELECT destination_pk FROM destinations WHERE destination_pk = %s", (destination_pk,))
        if not cursor.fetchone():
            return "Destination not found", 404

        cursor.execute("DELETE FROM destinations WHERE destination_pk = %s", (destination_pk,))
        connection.commit()
        return "Deleted", 200

    except Exception as ex:
        msg = str(ex)
        if msg in ("missing_token", "token_expired", "invalid_token"):
            return "Unauthorized", 401
        return "Internal error", 500
    finally:
        if "cursor" in locals(): cursor.close()
        if "connection" in locals(): connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
