from flask import Blueprint, request, jsonify, session, redirect
from database.models import get_user, create_user
from utils.auth_utils import hash_password, verify_password

auth_routes = Blueprint("auth", __name__)


# -------------------------
# SIGNUP
# -------------------------
@auth_routes.route("/signup", methods=["POST"])
def signup():

    data = request.json

    username = data["username"]
    password = data["password"]

    if get_user(username):
        return jsonify({"error": "User already exists"})

    hashed = hash_password(password)

    create_user(username, hashed)

    return jsonify({"message": "Signup successful"})


# -------------------------
# LOGIN
# -------------------------
@auth_routes.route("/login", methods=["POST"])
def login():

    data = request.json

    username = data["username"]
    password = data["password"]

    user = get_user(username)

    if user and verify_password(password, user["password"]):

        session["user_id"] = user["id"]
        session["username"] = user["username"]

        return jsonify({"message": "Login successful"})

    return jsonify({"error": "Invalid credentials"})


# -------------------------
# LOGOUT
# -------------------------
@auth_routes.route("/logout")
def logout():

    session.clear()

    # redirect to login page
    return redirect("/")