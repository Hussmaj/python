from prettytable import PrettyTable
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "savedjobs.db"

jobs = PrettyTable(["Role", "Firm", "Date Applied", "Deadline", "Status"])

def createDatabase():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
                CREATE TABLE IF NOT EXISTS jobs(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT,
                    firm TEXT,
                    date_applied TEXT,
                    date_due TEXT,
                    status TEXT
                )
            """)
    conn.commit()
    conn.close()

def showTableContents():
    jobs.clear_rows()

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("SELECT role, firm, date_applied, date_due, status FROM jobs")
    saved_jobs = cur.fetchall()

    conn.close()

    for job in saved_jobs:
        jobs.add_row(job)

    print(jobs)


def addTable():
    role = input("Enter role: ")
    firm = input("Enter firm: ")
    date = input("Enter date applied: ")
    deadline = input("Enter deadline: ")
    status = input("Enter status: ")

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO jobs (role, firm, date_applied, date_due, status)
        VALUES (?, ?, ?, ?, ?)
    """, (role, firm, date, deadline, status))

    conn.commit()
    conn.close()

    print("Job successfully saved!")


