import sqlite3
from datetime import datetime

DB_PATH = "iot_data.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            temperature REAL,
            humidity REAL,
            timestamp TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            device_id TEXT NOT NULL,
            alert_type TEXT NOT NULL,
            message TEXT,
            timestamp TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def insert_reading(device_id, temperature, humidity, timestamp=None):
    conn = get_connection()
    cursor = conn.cursor()
    timestamp = timestamp or datetime.utcnow().isoformat()
    cursor.execute(
        "INSERT INTO sensor_readings (device_id, temperature, humidity, timestamp) VALUES (?, ?, ?, ?)",
        (device_id, temperature, humidity, timestamp)
    )
    conn.commit()
    conn.close()

def get_latest_readings(limit=100):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM sensor_readings ORDER BY timestamp DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [
        {"id": r[0], "device_id": r[1], "temperature": r[2], "humidity": r[3], "timestamp": r[4]}
        for r in rows
    ]

def get_devices():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT device_id FROM sensor_readings")
    rows = cursor.fetchall()
    conn.close()
    return [{"device_id": r[0]} for r in rows]

def get_alerts(limit=50):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM alerts ORDER BY timestamp DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [
        {"id": r[0], "device_id": r[1], "alert_type": r[2], "message": r[3], "timestamp": r[4]}
        for r in rows
    ]

def insert_alert(device_id, alert_type, message, timestamp=None):
    conn = get_connection()
    cursor = conn.cursor()
    timestamp = timestamp or datetime.utcnow().isoformat()
    cursor.execute(
        "INSERT INTO alerts (device_id, alert_type, message, timestamp) VALUES (?, ?, ?, ?)",
        (device_id, alert_type, message, timestamp)
    )
    conn.commit()
    conn.close()
