# Recruiting API

A production-ready starter API for recruiting workflows built with FastAPI.

## What it does
- Health check
- Parse resume text into structured JSON
- Score a candidate against a job description
- Generate recruiter outreach emails
- Rewrite a user's email with AI
- Match a list of candidates to a job

## Stack
- FastAPI
- Pydantic
- Uvicorn
- OpenAI API
- Optional local rule-based fallback scoring

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Swagger UI:
- http://127.0.0.1:8000/docs

## Environment variables

Create a `.env` file from `.env.example`:

```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-5.2
APP_NAME=Recruiting API
APP_ENV=development
```

## Suggested pricing model
- Free: 100 requests/month
- Pro: 5,000 requests/month
- Team: 25,000 requests/month

## Suggested GitHub selling angle

Position this as:

> Automate resume parsing, candidate scoring, and outreach generation with one recruiter-focused API.

## Next features to add
- ATS integrations (Greenhouse, Lever, Workday)
- Auth and API key billing
- Webhook support
- Interview scheduling
- Candidate enrichment
- Admin dashboard
