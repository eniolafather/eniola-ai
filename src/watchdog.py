import sqlite3
import datetime
# (Simplified logic for the watchdog)
# 1. Search jobs where worker_response = 'pending' AND candidate_notified_at < (Now - 15 mins)
# 2. Mark those candidates as 'timed_out'
# 3. Trigger get_next_candidate(job_id)
