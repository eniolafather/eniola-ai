-- Eniola Job Marketplace Schema

-- Users (Workers and Clients)
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY, -- Telegram ID
    username TEXT,
    full_name TEXT NOT NULL,
    location TEXT, -- City, State
    phone TEXT,
    user_type TEXT CHECK(user_type IN ('worker', 'client', 'both')),
    rating REAL DEFAULT 5.0,
    registered_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Skills / Services
CREATE TABLE IF NOT EXISTS services (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    category TEXT NOT NULL, -- Handyjobs, Education, Digital, etc.
    skill_name TEXT NOT NULL,
    description TEXT,
    price_range TEXT, -- Hourly or flat rate
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Jobs
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id TEXT NOT NULL,
    worker_id TEXT,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    location TEXT NOT NULL,
    budget REAL,
    status TEXT DEFAULT 'open' CHECK(status IN ('open', 'matched', 'paid', 'completed', 'cancelled')),
    commission_paid REAL DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (client_id) REFERENCES users(id),
    FOREIGN KEY (worker_id) REFERENCES users(id)
);
