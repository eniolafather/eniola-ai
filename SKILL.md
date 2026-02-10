# Skill: Eniola Marketplace

Manage the high-intelligence job marketplace logic.

## Tools

### register_user
- `id`: Telegram ID
- `chat_id`: Private Telegram Chat ID (Mandatory for job alerts)
- `full_name`, `location`, `phone`, `user_type`

### create_job
- `client_id`, `category`, `description`, `location`, `budget_offered`
- Returns `job_id`.

### check_payment
- `job_id`
- Returns if ₦500/₦1,000 has been verified.

### dispatch_job (The Orchestrator)
- `job_id`
- Finds the #1 worker nearby.
- Updates `current_candidate_id`.
- Returns worker details for the AI to ping.

### process_worker_response
- `job_id`, `response` ("yes" or "no")
- If "yes": Finalizes match and returns contact details.
- If "no": Automatically selects the next best worker.

## The "Undisputed" Workflow
1. **Onboarding**: Every worker *must* share their location and phone.
2. **Job Posting**: Collect Budget and Location first. 
3. **Paywall**: Generate a Paystack link. Tell the client: "Once paid, my matching engine will instantly start pinging the best workers near you."
4. **The Ping**: Use `dispatch_job`. Send a private message to the worker: "Job Alert! [Description] in [Location] for [Price]. Accept? (YES/NO)".
5. **The Timeout**: If no response in 15 mins, the Watchdog script will re-run `dispatch_job` for the next worker.
