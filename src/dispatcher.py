import sqlite3
import json
import time
from datetime import datetime, timedelta

DB_PATH = "/Users/eniola/.openclaw/workspace/projects/eniola/db/eniola.sqlite"

def get_next_candidate(job_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    # 1. Get job details
    job = cursor.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if not job or not job['payment_confirmed']:
        return {"status": "error", "message": "Job not found or payment not confirmed."}
    
    if job['status'] == 'matched':
        return {"status": "error", "message": "Job already successfully matched."}

    # 2. Find best worker not yet contacted for this job
    # Logic: High rating first, must be above 3.5, same category, same location
    query = """
        SELECT u.id, u.full_name, u.phone, u.rating, u.trust_score 
        FROM users u 
        JOIN services s ON u.id = s.user_id 
        WHERE s.category = ? 
        AND u.location LIKE ? 
        AND u.rating >= 3.5
        AND u.id NOT IN (SELECT worker_id FROM jobs WHERE id = ? AND worker_id IS NOT NULL)
        ORDER BY u.rating DESC, u.trust_score DESC LIMIT 1
    """
    worker = cursor.execute(query, (job['category'], f"%{job['location']}%", job_id)).fetchone()
    
    if worker:
        # Update job with current candidate
        cursor.execute("UPDATE jobs SET current_candidate_id = ?, candidate_notified_at = CURRENT_TIMESTAMP, worker_response = 'pending' WHERE id = ?", 
                       (worker['id'], job_id))
        conn.commit()
        return {"status": "success", "worker": dict(worker)}
    else:
        return {"status": "exhausted", "message": "No more workers found in this area."}

def handle_worker_response(job_id, response):
    # response is 'yes' or 'no'
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    if response == 'yes':
        cursor.execute("UPDATE jobs SET status = 'matched', worker_id = current_candidate_id, worker_response = 'accepted' WHERE id = ?", (job_id,))
        conn.commit()
        # Get worker details to send to user
        worker = cursor.execute("SELECT u.full_name, u.phone FROM users u JOIN jobs j ON u.id = j.current_candidate_id WHERE j.id = ?", (job_id,)).fetchone()
        return {"status": "matched", "worker": dict(worker)}
    else:
        cursor.execute("UPDATE jobs SET current_candidate_id = NULL, worker_response = 'declined' WHERE id = ?", (job_id,))
        conn.commit()
        return get_next_candidate(job_id)

if __name__ == "__main__":
    # This dispatcher would be called by the AI agent
    pass
