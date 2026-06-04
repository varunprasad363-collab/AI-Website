from flask import Blueprint, request, jsonify, session
from backend.rag_pipeline import ask_question
from database.models import save_chat, get_chat_history

chatbot_routes = Blueprint("chatbot", __name__)


@chatbot_routes.route("/ask", methods=["POST"])
def ask():

    if "user_id" not in session:
        return jsonify({"error": "Login required"})

    question = request.json["question"]

    answer = ask_question(question)

    save_chat(session["user_id"], question, answer)

    return jsonify({"answer": answer})


@chatbot_routes.route("/history")
def history():

    if "user_id" not in session:
        return jsonify([])

    rows = get_chat_history(session["user_id"])

    history = []

    for r in rows:

        history.append({
            "question": r["question"],
            "answer": r["answer"]
        })

    return jsonify(history)