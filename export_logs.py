import sqlite3
import csv

conn = sqlite3.connect("exam_logs.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM logs")

rows = cursor.fetchall()

with open("exam_report.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(
        ["ID", "Event", "Timestamp"]
    )

    writer.writerows(rows)

conn.close()

print("Report Exported Successfully")