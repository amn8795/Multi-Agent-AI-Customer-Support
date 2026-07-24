import sqlite3

conn = sqlite3.connect("chat_history.db", check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    bot_reply TEXT
)
""")

conn.commit()


def save_chat(user_message, bot_reply):
    cursor.execute(
        "INSERT INTO chats(user_message, bot_reply) VALUES(?, ?)",
        (user_message, bot_reply)
    )
    conn.commit()


def get_all_chats():
    cursor.execute(
        "SELECT user_message, bot_reply FROM chats ORDER BY id DESC"
    )
    return cursor.fetchall()