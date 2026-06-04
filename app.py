from flask import Flask, render_template, session, redirect
from database.db import init_db
from backend.auth import auth_routes
from backend.chatbot import chatbot_routes
from backend.user_profile import profile_routes

from backend.vector2 import build_vector_database
from utils.pdf_summary import generate_pdf_summary


app = Flask(__name__)

app.secret_key = ""YOUR_SECRET_KEY_HERE""

init_db()

# build vector DB once
build_vector_database()

app.register_blueprint(auth_routes)
app.register_blueprint(chatbot_routes)
app.register_blueprint(profile_routes)


@app.route("/")
def login_page():
    return render_template("login.html")


@app.route("/signup_page")
def signup_page():
    return render_template("signup.html")


@app.route("/home")
def home_page():

    if "user_id" not in session:
        return redirect("/")

    summary = generate_pdf_summary()

    return render_template(
        "home.html",
        summary=summary
    )


@app.route("/chatbot_page")
def chatbot_page():

    if "user_id" not in session:
        return redirect("/")

    return render_template("chatbot.html")


@app.route("/profile_page")
def profile_page():

    if "user_id" not in session:
        return redirect("/")

    return render_template("profile.html")


if __name__ == "__main__":
    app.run(debug=True)