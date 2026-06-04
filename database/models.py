from database.db import get_connection


def get_user(username):

    conn = get_connection()

    user = conn.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    ).fetchone()

    conn.close()

    return user


def create_user(username, password):

    conn = get_connection()

    conn.execute(
        "INSERT INTO users(username,password) VALUES (?,?)",
        (username, password)
    )

    conn.commit()
    conn.close()


def save_chat(user_id, question, answer):

    conn = get_connection()

    conn.execute(
        "INSERT INTO chat_history(user_id,question,answer) VALUES (?,?,?)",
        (user_id, question, answer)
    )

    conn.commit()
    conn.close()


def get_chat_history(user_id):

    conn = get_connection()

    rows = conn.execute(
        "SELECT question,answer FROM chat_history WHERE user_id=?",
        (user_id,)
    ).fetchall()

    conn.close()

    return rows