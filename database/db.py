import sqlite3

DB_PATH = "athlete.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''CREATE TABLE IF NOT EXISTS session_data (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                        hr INTEGER,
                        cadence INTEGER,
                        speed REAL,
                        stride_length REAL,
                        ground_contact INTEGER,
                        muscle_activity INTEGER,
                        fatigue REAL,
                        hydration TEXT
                    )''')
    conn.commit()
    conn.close()

def insert_data(packet):
    """
    Inserts an enriched sensor packet into the database.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.execute('''INSERT INTO session_data 
                    (hr, cadence, speed, stride_length, ground_contact, muscle_activity, fatigue, hydration)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)''', 
                 (
                     packet.get("hr"),
                     packet.get("cadence"),
                     packet.get("speed"),
                     packet.get("stride_length"),
                     packet.get("ground_contact"),
                     packet.get("muscle_activity"),
                     packet.get("fatigue"),
                     packet.get("hydration")
                 ))
    conn.commit()
    conn.close()
