import sqlite3
import sys
import json
import os

DB_PATH = "/Users/eniola/.openclaw/workspace/projects/eniola/db/eniola.sqlite"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def register_user(user_id, full_name, username, location, phone, user_type):
    conn = get_db()
    try:
        conn.execute(
            "INSERT OR REPLACE INTO users (id, full_name, username, location, phone, user_type) VALUES (?, ?, ?, ?, ?, ?)",
            (user_id, full_name, username, location, phone, user_type)
        )
        conn.commit()
        return {"status": "success", "message": f"User {full_name} registered successfully."}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        conn.close()

def add_service(user_id, category, skill_name, description, price_range):
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO services (user_id, category, skill_name, description, price_range) VALUES (?, ?, ?, ?, ?)",
            (user_id, category, skill_name, description, price_range)
        )
        conn.commit()
        return {"status": "success", "message": f"Service {skill_name} added."}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        conn.close()

def find_workers(category, location=None):
    conn = get_db()
    # Notice: We do NOT select the phone number here to prevent the AI from seeing it too early.
    query = "SELECT full_name, skill_name, description, price_range, rating FROM users u JOIN services s ON u.id = s.user_id WHERE s.category = ?"
    params = [category]
    if location:
        query += " AND u.location LIKE ?"
        params.append(f"%{location}%")
    
    try:
        rows = conn.execute(query, params).fetchall()
        workers = [dict(row) for row in rows]
        return {"status": "success", "count": len(workers), "workers": workers, "note": "Phone numbers are HIDDEN until payment is confirmed."}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        conn.close()

def get_contact_after_payment(job_id):
    conn = get_db()
    try:
        # Only returns the number if payment_confirmed is 1
        job = conn.execute("SELECT * FROM jobs WHERE id = ? AND payment_confirmed = 1", (job_id,)).fetchone()
        if job:
            worker = conn.execute("SELECT full_name, phone FROM users WHERE id = ?", (job['worker_id'],)).fetchone()
            return {"status": "success", "contact": dict(worker)}
        else:
            return {"status": "error", "message": "Payment not verified for this job ID."}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        conn.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"status": "error", "message": "No action provided"}))
        sys.exit(1)
    
    action = sys.argv[1]
    params = json.loads(sys.stdin.read()) if not sys.stdin.isatty() else {}

    if action == "register":
        print(json.dumps(register_user(params.get("id"), params.get("full_name"), params.get("username"), params.get("location"), params.get("phone"), params.get("user_type"))))
    elif action == "add_service":
        print(json.dumps(add_service(params.get("id"), params.get("category"), params.get("skill_name"), params.get("description"), params.get("price_range"))))
    elif action == "find_workers":
        print(json.dumps(find_workers(params.get("category"), params.get("location"))))
    else:
        print(json.dumps({"status": "error", "message": f"Unknown action: {action}"}))
