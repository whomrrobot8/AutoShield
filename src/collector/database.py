
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parents[2] / "data" / "autoshield.db"


def initialize_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS can_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                can_id INTEGER NOT NULL,
                data TEXT NOT NULL,
                dlc INTEGER NOT NULL
            )
        """)

    print(f"Database initialized: {DB_PATH}")


def save_can_message(timestamp, can_id, data, dlc):
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            INSERT INTO can_messages
            (timestamp, can_id, data, dlc)
            VALUES (?, ?, ?, ?)
        """, (timestamp, can_id, data, dlc))


if __name__ == "__main__":
    initialize_database()
