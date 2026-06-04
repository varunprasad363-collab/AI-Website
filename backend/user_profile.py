from flask import Blueprint, request, jsonify, session
from database.db import get_connection
from utils.auth_utils import hash_password

profile_routes = Blueprint("profile", __name__)


@profile_routes.route("/profile")
def profile():

    if "username" not in session:
        return jsonify({"error": "Not logged in"})

    return jsonify({
        "username": session["username"]
    })


@profile_routes.route("/change_username", methods=["POST"])
def change_username():

    new_username = request.json["username"]

    conn = get_connection()

    conn.execute(
        "UPDATE users SET username=? WHERE id=?",
        (new_username, session["user_id"])
    )

    conn.commit()

    session["username"] = new_username

    return jsonify({"message": "Username updated"})


@profile_routes.route("/change_password", methods=["POST"])
def change_password():

    password = request.json["password"]

    hashed = hash_password(password)

    conn = get_connection()

    conn.execute(
        "UPDATE users SET password=? WHERE id=?",
        (hashed, session["user_id"])
    )

    conn.commit()

    return jsonify({"message": "Password updated"})