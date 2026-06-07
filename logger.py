import sqlite3

def log_event(event):

    conn = sqlite3.connect("exam_logs.db")

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO logs(event) VALUES(?)",
        (event,)
    )

    conn.commit()
    conn.close()