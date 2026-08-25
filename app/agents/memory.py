import sqlite3
from datetime import datetime


DB_PATH = "data/memory.db"


def init_memory():
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rejection_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            attempt INTEGER NOT NULL,
            feedback TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_rejection(
    topic: str,
    attempt: int,
    feedback: list[str],
):
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    feedback_text = "\n".join(feedback)

    cursor.execute(
        """
        INSERT INTO rejection_logs
        (topic, attempt, feedback, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (
            topic,
            attempt,
            feedback_text,
            datetime.now().isoformat(),
        ),
    )

    connection.commit()
    connection.close()


def get_previous_feedback(topic: str) -> list[str]:
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT feedback
        FROM rejection_logs
        WHERE topic = ?
        ORDER BY id DESC
        LIMIT 5
        """,
        (topic,),
    )

    rows = cursor.fetchall()

    connection.close()

    feedback = []

    for row in rows:
        feedback.append(row[0])

    return feedback