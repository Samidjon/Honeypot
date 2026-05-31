import sqlite3

DB_PATH = "database/attacks.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attacks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT,
            username TEXT,
            password TEXT,
            command TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_credentials(
        ip,
        username,
        password):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attacks
        (
            ip,
            username,
            password
        )
        VALUES (?, ?, ?)
    """, (
        ip,
        username,
        password
    ))

    conn.commit()
    conn.close()

def save_command(
        ip,
        command):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attacks
        (
            ip,
            command
        )
        VALUES (?, ?)
    """, (
        ip,
        command
    ))

    conn.commit()
    conn.close()