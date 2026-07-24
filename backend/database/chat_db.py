import sqlite3

conn = sqlite3.connect("chat_history.db", check_same_thread=False)
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS chats(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    bot_reply TEXT
)
""")

conn.commit()


# Save chat
def save_chat(user_message, bot_reply):
    cursor.execute(
        "INSERT INTO chats(user_message, bot_reply) VALUES(?, ?)",
        (user_message, bot_reply)
    )
    conn.commit()


# Get all chats
def get_all_chats():
    cursor.execute(
        "SELECT user_message, bot_reply FROM chats ORDER BY id DESC"
    )
    return cursor.fetchall()


# Dashboard statistics
def get_dashboard_stats():

    # Total Chats
    cursor.execute("SELECT COUNT(*) FROM chats")
    total_chats = cursor.fetchone()[0]

    # Total AI Replies
    cursor.execute(
        "SELECT COUNT(*) FROM chats WHERE bot_reply IS NOT NULL"
    )
    total_replies = cursor.fetchone()[0]

    # Billing Queries
    cursor.execute("""
        SELECT COUNT(*)
        FROM chats
        WHERE LOWER(user_message) LIKE '%refund%'
           OR LOWER(user_message) LIKE '%payment%'
           OR LOWER(user_message) LIKE '%billing%'
           OR LOWER(user_message) LIKE '%invoice%'
           OR LOWER(user_message) LIKE '%subscription%'
    """)
    billing = cursor.fetchone()[0]

    # Technical Queries
    cursor.execute("""
        SELECT COUNT(*)
        FROM chats
        WHERE LOWER(user_message) LIKE '%login%'
           OR LOWER(user_message) LIKE '%password%'
           OR LOWER(user_message) LIKE '%bug%'
           OR LOWER(user_message) LIKE '%error%'
           OR LOWER(user_message) LIKE '%issue%'
    """)
    technical = cursor.fetchone()[0]

    # FAQ Queries
    cursor.execute("""
        SELECT COUNT(*)
        FROM chats
        WHERE LOWER(user_message) LIKE '%company%'
           OR LOWER(user_message) LIKE '%contact%'
           OR LOWER(user_message) LIKE '%hours%'
           OR LOWER(user_message) LIKE '%timing%'
    """)
    faq = cursor.fetchone()[0]

    return {
        "total_chats": total_chats,
        "total_replies": total_replies,
        "billing": billing,
        "technical": technical,
        "faq": faq
    }