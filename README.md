# FreelanceIQ Pakistan 🇵🇰

A freelance rate calculator built for Pakistani freelancers — figure out what to
charge per hour and per project based on your income goals and expenses, converted
live to PKR/USD, and benchmarked against real Pakistani freelance market rates.

**Live demo:** _add your deployed link here_
**Loom walkthrough:** _add your Loom link here_

---

## Why this project

Most freelance rate calculators are built for the US/UK market and quote rates in
USD that don't map to Pakistani cost-of-living or platform norms. FreelanceIQ asks
for numbers a Pakistani freelancer actually thinks in — PKR income targets, PKR
expenses — and cross-checks the result against locally-relevant benchmarks instead
of generic global averages.

## Features

1. **Rate calculator** — enter target monthly income, monthly expenses, billable
   hours/week, and billable weeks/year → get an hourly and project rate.
2. **Live currency conversion** — hourly rate is converted to USD using a live
   PKR/USD exchange rate pulled from a public exchange rate API (cached 1 hour).
3. **Market benchmarking** — your calculated rate is compared against typical
   Pakistani freelance market ranges for 8 skill categories × 3 experience levels.
4. **Saved history** — logged-in users' calculations are saved to the database and
   viewable/deletable from a history dashboard.
5. **User authentication** — register/login/logout with hashed passwords
   (Flask-Login + Flask-Bcrypt).

## Tech stack

| Layer | Choice | Why |
|---|---|---|
| Backend | Flask | Lightweight, matches internship's Python focus |
| Database | PostgreSQL (ElephantSQL free tier) | Real relational DB, free-tier friendly for a student project |
| ORM | SQLAlchemy (via Flask-SQLAlchemy) | Falls back to SQLite locally with zero code changes |
| Auth | Flask-Login + Flask-Bcrypt | Session-based auth, salted password hashing |
| Frontend | Jinja2 templates + vanilla CSS/JS | No build step, fast to deploy on PythonAnywhere alongside Flask |
| External API | [open.er-api.com](https://www.exchangerate-api.com/docs/free) | Free, no API key required, live PKR/USD rate |
| Deployment | PythonAnywhere | Free tier, matches existing account setup |

## Project structure

```
freelanceiq-pakistan/
├── app.py              # Flask app factory + all routes
├── config.py            # Env-based config (DATABASE_URL, SECRET_KEY)
├── models.py             # User + Calculation SQLAlchemy models
├── benchmarks.py          # Static market rate reference data
├── exchange.py            # External exchange-rate API client (cached)
├── requirements.txt
├── .env.example
├── templates/            # Jinja2 templates
└── static/css, static/js
```

## Local setup

```powershell
# clone
git clone https://github.com/<your-username>/freelanceiq-pakistan.git
cd freelanceiq-pakistan

# virtual environment
python -m venv venv
venv\Scripts\activate

# install deps
pip install -r requirements.txt

# environment variables
copy .env.example .env
# edit .env and set SECRET_KEY (DATABASE_URL can stay unset for local SQLite)

# run
python app.py
```

Visit `http://127.0.0.1:5000`. A local `freelanceiq.db` SQLite file is created
automatically on first run — no Postgres needed for local dev.

## Setting up PostgreSQL (ElephantSQL)

1. Create a free "Tiny Turtle" instance at [elephantsql.com](https://www.elephantsql.com/).
2. Open the instance → copy the **URL** field (starts with `postgres://`).
3. Set it as `DATABASE_URL` in your `.env` (or PythonAnywhere env config) — the app
   automatically rewrites `postgres://` to `postgresql://` for SQLAlchemy.
4. On first run against the new database, run once:
   ```python
   from app import create_app
   from models import db
   app = create_app()
   with app.app_context():
       db.create_all()
   ```

## Deploying to PythonAnywhere

1. Upload the project (via `git clone` in a PythonAnywhere Bash console, or the Files tab).
2. Create a virtualenv and `pip install -r requirements.txt` inside it.
3. Web tab → Add a new web app → Manual configuration → Python 3.10.
4. Set the virtualenv path to your venv.
5. Edit the WSGI file to import `app` from `app.py` and set `DATABASE_URL`,
   `SECRET_KEY` as environment variables directly in the WSGI file (free tier has
   no separate env-var UI).
6. Reload the web app.

## What I'd do differently

See `REFLECTION.md` for the full write-up.

---

Built by Maida Maryam as the final project for the Enischyo Python Development
Internship.
