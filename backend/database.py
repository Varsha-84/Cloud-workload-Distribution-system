import sqlite3

DB_NAME = "database/workload_results.db"


def initialize_database():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS experiments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        scheduler TEXT,
        forecast_enabled INTEGER,

        confidence_score REAL,
        actual_scheduler TEXT,
        fallback_triggered TEXT,

        response_time REAL,
        fairness REAL,
        variance REAL,
        throughput REAL,
        recovery_time REAL
    )
    """)

    conn.commit()
    conn.close()


def save_result(
        scheduler,
        forecast_enabled,
        confidence_score,
        actual_scheduler,
        fallback_triggered,
        response_time,
        fairness,
        variance,
        throughput,
        recovery_time):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO experiments (
        scheduler,
        forecast_enabled,

        confidence_score,
        actual_scheduler,
        fallback_triggered,

        response_time,
        fairness,
        variance,
        throughput,
        recovery_time
    )
    VALUES (?,?,?,?,?,?,?,?,?,?)
    """, (
        scheduler,
        forecast_enabled,

        confidence_score,
        actual_scheduler,
        fallback_triggered,

        response_time,
        fairness,
        variance,
        throughput,
        recovery_time
    ))

    conn.commit()
    conn.close()


def get_results():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    rows = cursor.execute(
        "SELECT * FROM experiments"
    ).fetchall()

    conn.close()

    return rows
