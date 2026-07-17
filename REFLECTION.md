# Reflection — FreelanceIQ Pakistan

**Author:** Maida Maryam
**Project:** Final Project, Enischyo Python Development Internship

## What I built

FreelanceIQ Pakistan is a full-stack Flask web application that helps Pakistani
freelancers calculate a fair hourly and project rate based on their income goals,
expenses, and working hours. It converts the rate to USD using a live exchange
rate API, benchmarks it against real Pakistani freelance market ranges across 8
skill categories, and lets registered users save and review their calculation
history. It's backed by PostgreSQL (ElephantSQL), uses Flask-Login/Flask-Bcrypt
for authentication, and is deployed on PythonAnywhere.

## Why I built it

Most rate calculators online assume a US/UK freelancer and quote everything in
USD with global benchmarks that don't reflect Pakistan's cost of living or
platform norms. I wanted something that starts from PKR numbers a Pakistani
freelancer actually works with, and gives a locally grounded sanity check rather
than a generic global average — a genuinely useful tool, not just a portfolio
placeholder.

## What was hardest

_[Fill in after building/deploying — e.g., getting the ElephantSQL connection
string working correctly with SQLAlchemy's postgres:// vs postgresql:// prefix
mismatch, or PythonAnywhere's free-tier limitation of setting environment
variables directly in the WSGI file instead of a proper env panel, or handling
the external exchange rate API's occasional downtime without breaking the
calculator.]_

## What I would do differently

_[Fill in — e.g., I would add pagination to the history table for users with many
saved calculations, expand the market benchmark data with a scraped/live source
instead of a static reference table, and add a simple email verification step to
registration if I had more time.]_

## Live links

- **GitHub repo:** _add link_
- **Live demo:** _add link_
- **Loom walkthrough:** _add link_
