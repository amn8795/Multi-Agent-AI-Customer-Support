import sqlite3

conn = sqlite3.connect(
    "chat_history.db",
    check_same_thread=False
)

cursor = conn.cursor()

# Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    email TEXT UNIQUE,
    password TEXT
)
""")

conn.commit()


# Create User
def create_user(username, email, password):

    cursor.execute(
        """
        INSERT INTO users(username, email, password)
        VALUES(?, ?, ?)
        """,
        (username, email, password)
    )

    conn.commit()


# Find User by Email
def get_user_by_email(email):

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email=?
        """,
        (email,)
    )

    return cursor.fetchone()