import sqlite3


def create_db():

    conn = sqlite3.connect("data/support.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        query TEXT,
        resolution TEXT
    )
    """)

    conn.commit()

    conn.close()


create_db()



def save_history(user_id, query, resolution):

    conn = sqlite3.connect("data/support.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO user_history
        (user_id, query, resolution)
        VALUES (?, ?, ?)
        """,
        (user_id, query, resolution)
    )

    conn.commit()

    conn.close()



def get_history(user_id):

    conn = sqlite3.connect("data/support.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT query,resolution
        FROM user_history
        WHERE user_id=?
        """,
        (user_id,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def save_conversation(user_id, query, response):

    conn = sqlite3.connect("data/support.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO user_history
        (user_id, query, resolution)
        VALUES (?, ?, ?)
        """,
        (user_id, query, response)
    )

    conn.commit()

    conn.close()