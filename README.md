# Eniola — AI Job Marketplace for Nigeria

## Overview
Eniola is a Telegram-based AI that connects skilled workers with people who need services across Nigeria.

## Core Decisions
- **Platform:** Telegram Bot
- **AI Engine:** OpenClaw
- **Payment Gateway:** Paystack
- **Commission:** ₦500 per standard task, ₦1,000 for premium/rare/expensive tasks
- **Founder:** Nubia

## Service Categories
1. **Handy Jobs** — Plumbing, electrical, carpentry, painting, cleaning, moving
2. **Education** — Tutoring, research assistance, assignment help, exam prep
3. **Digital Services** — Graphic design, web development, social media management, data entry
4. **Logistics** — Delivery, errands, dispatch
5. **Professional Services** — Photography, event planning, catering, tailoring
6. **Other** — Open category for unlisted skills

## Architecture
```
Telegram Users (Workers + Clients)
        ↓
  Telegram Bot (@eniolabot)
        ↓
  OpenClaw Agent (Eniola's brain)
        ↓
  Database (SQLite/Postgres)
  + Paystack (Payments)
  + Matching Engine
        ↓
  Real humans doing real work
```

## User Flows

### Worker Registration
1. User starts chat with Eniola
2. Eniola asks: "Are you here to find work or hire someone?"
3. Worker selects "Find work"
4. Eniola collects: Name, Location, Skills, Experience, Pricing, Phone
5. Profile saved to database
6. Eniola confirms: "You're registered! I'll notify you when matching jobs come in."

### Client Job Posting
1. Client starts chat with Eniola
2. Selects "Hire someone"
3. Eniola asks: What service? Where? When? Budget?
4. Eniola searches database for matching workers
5. Presents top matches with ratings
6. Client selects worker
7. Client pays ₦(worker fee + ₦500 commission) via Paystack
8. Eniola connects client and worker
9. After completion, both rate each other

## Pricing Model
- Standard commission: ₦500 per task
- Premium commission: ₦1,000 for rare skills or expensive tasks (₦10,000+)
- Workers set their own service prices
- Eniola handles payment collection and disbursement

## Tech Stack (Planned)
- Telegram Bot API
- OpenClaw (AI agent)
- Paystack API (payments)
- SQLite → Postgres (database)
- Node.js (backend)

## Status
🟡 Planning Phase
