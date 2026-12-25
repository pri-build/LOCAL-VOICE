
import sqlite3

DB_NAME = "local_voice.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            location TEXT NOT NULL,
            image TEXT,
            status TEXT DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            admin_remarks TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(complaints)")
    columns = [column[1] for column in cursor.fetchall()]

    if "admin_remarks" not in columns:
        cursor.execute(
            "ALTER TABLE complaints ADD COLUMN admin_remarks TEXT"
        )

    conn.commit()
    conn.close()


def add_complaint(name, category, title, description, location, image):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO complaints
        (name, category, title, description, location, image)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, category, title, description, location, image))

    conn.commit()
    conn.close()


def get_complaints():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints ORDER BY id DESC")
    data = cursor.fetchall()

    conn.close()
    return data


def update_status(complaint_id, status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE complaints SET status = ? WHERE id = ?",
        (status, complaint_id)
    )

    conn.commit()
    conn.close()


def update_remarks(complaint_id, remarks):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE complaints SET admin_remarks = ? WHERE id = ?",
        (remarks, complaint_id)
    )

    conn.commit()
    conn.close()
