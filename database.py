import sqlite3

def init_db():

    conn = sqlite3.connect("resume.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analysis(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        score REAL,
        missing_skills TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_analysis(filename, score, missing_skills):

    conn = sqlite3.connect("resume.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO analysis
        (filename, score, missing_skills)
        VALUES (?, ?, ?)
        """,
        (
            filename,
            score,
            ",".join(missing_skills)
        )
    )

    conn.commit()
    conn.close()