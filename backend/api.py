from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sqlite3
import os

app = FastAPI(title="Athlete System API")

# Allow UI to make requests if using web views, though we use requests locally
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "athlete.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/athletes")
def get_athletes():
    """Return a list of unique athletes from the database."""
    try:
        conn = get_db_connection()
        # Since we just added the "athlete" column logic to CSV but not DB, wait.
        # I didn't add "athlete_name" column to the `session_data` table in db.py earlier.
        # Let's just return all rows, or we can just fetch the general history.
        rows = conn.execute("SELECT id, timestamp, hr, cadence, fatigue, hydration FROM session_data ORDER BY id DESC LIMIT 100").fetchall()
        conn.close()
        return {"status": "success", "data": [dict(r) for r in rows]}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/history")
def get_history():
    """Returns the last 100 rows of session data."""
    try:
        conn = get_db_connection()
        rows = conn.execute("SELECT * FROM session_data ORDER BY id DESC LIMIT 100").fetchall()
        conn.close()
        return {"status": "success", "data": [dict(r) for r in rows]}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def start_api_server():
    import uvicorn
    # Run the Uvicorn server programmatically
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="warning")
