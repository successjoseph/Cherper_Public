# Cherper (Public)

![HTML](https://img.shields.io/badge/HTML-Frontend-orange)
![Python](https://img.shields.io/badge/Python-Flask%20API-blue)

## Table of Contents
- [About](#about)
- [Project Architecture](#project-architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Contributing](#contributing)
- [Authors and License](#authors-and-license)

## About

Cherper is a personal-briefing web app: an AI assistant persona (named "Cherper", addressing the user as "Associate") that pulls daily news, filters it by the user's chosen categories/keywords, and writes a short, dryly-witty spoken-style briefing script using Google's Gemini model. The frontend is four static HTML pages (`index.html` landing/auth, `dashboard.html`, `profile.html`, `settings.html`) styled with Tailwind CDN and a "sunrise gradient" glassmorphic theme, using Firebase Authentication (email/password) client-side. The backend is a set of small Python functions under `api/` intended to run as Vercel serverless functions (per `vercel.json`, using the `vercel-python` runtime): `auth.py` (Flask app wrapping Firebase Admin user creation/lookup), `fetch_global.py` (pulls top headlines from NewsAPI across six categories — technology, business, science, politics, programming, health — for a "master snapshot"), and `get_briefing.py` (loads a user's Firestore settings, filters the day's snapshot by category/keywords, and calls Gemini to generate the briefing script, then stores it back in Firestore). This is a public repository, distinct from a separate private "Cherper" repository the same author maintains — the code here should be read as its own snapshot, not assumed identical to that other project.

Note: `fetch_global.py` and `get_briefing.py` are partial/sketch implementations — they reference storage helpers and variables that aren't fully wired up in this snapshot (e.g. `fetch_global.py` has comments like `# Logic to upload 'master_data' to your storage/blob here` with no actual upload call, and `get_briefing.py` references a `master_news` and `json` that are never defined/imported in that file). All four HTML pages also call `JSON.parse(__firebase_config)`, where `__firebase_config` is a global that is never defined or injected anywhere in the repository, so as committed, the pages would need that value supplied by whatever hosting/build environment serves them.

## Project Architecture

```
Cherper_Public/
├── index.html          # Landing page + Firebase email/password auth
├── dashboard.html       # Main briefing dashboard UI
├── profile.html         # User profile page
├── settings.html        # Category/keyword preference settings
├── api/
│   ├── auth.py          # Flask + Firebase Admin: user auth/creation endpoint
│   ├── fetch_global.py  # Pulls & snapshots top headlines from NewsAPI (sketch)
│   └── get_briefing.py  # Filters snapshot by user prefs, generates Gemini briefing (sketch)
├── requirements.txt
└── vercel.json          # Vercel deployment config (Python serverless functions)
```

## Prerequisites

- Python 3.x with Flask, `firebase-admin`, `requests`, and `google-generativeai` (see `requirements.txt`)
- A Firebase project (Authentication + Firestore) with a service account
- A NewsAPI API key
- A Google Gemini API key
- Deployment target: Vercel (per `vercel.json`, which routes `/api/*` to Python functions using the `vercel-python@0.0.1` runtime)

## Installation

```bash
git clone https://github.com/successjoseph/Cherper_Public.git
cd Cherper_Public
pip install -r requirements.txt
```

## Configuration

Environment variables referenced in the code (no `.env.example` is included in the repo):

| Variable | Used in | Purpose |
|---|---|---|
| `FIREBASE_SERVICE_ACCOUNT` | `api/auth.py` | JSON service-account credentials for Firebase Admin SDK |
| `API_KEY` | `api/fetch_global.py` | NewsAPI key for fetching top headlines |
| `GEMINI_API_KEY` | `api/get_briefing.py` | Google Gemini API key for `google-generativeai` |
| `__firebase_config` (JS global) | all four `.html` pages | Firebase web client config JSON; must be injected by the hosting environment since no source in this repo defines it |

## Usage

This project is structured for Vercel serverless deployment rather than a local dev server:
```bash
vercel dev
```
Alternatively, run an individual API module directly for testing (each is a plain Python file, not yet wired into a WSGI entrypoint beyond `auth.py`'s own `Flask(__name__)` app):
```bash
python api/auth.py
```
Open `index.html` to see the auth flow; a successful login/registration redirects to `dashboard.html`.

## API Documentation

| Method | Endpoint | Source | Description |
|---|---|---|---|
| POST | `/api/auth` | `api/auth.py` | Accepts `{email, password, isLogin}`; on register, creates a Firebase user via Admin SDK; on login, currently just returns a success message without verifying the password against Firebase (a real client-side sign-in is expected to happen via the Firebase JS SDK instead, per the code comment). |
| — | `fetch_global` handler | `api/fetch_global.py` | Not a Flask route — a bare `handler(request)` function (Vercel Python function convention) that fetches top headlines per category from NewsAPI and is meant to snapshot them to storage (upload logic not implemented in this snapshot). |
| — | `get_briefing` handler | `api/get_briefing.py` | Bare `handler(request)` function that reads a user's Firestore settings by `uid`, filters the day's news snapshot, and calls Gemini to generate a briefing script, saving the result to the `briefings` Firestore collection. |

## Testing

No automated tests are currently included.

## Contributing

This is a public snapshot of a personal project. There's no contributing guide or issue template in the repo, so treat any external contributions as informal unless the author sets up a process.

## Authors and License

- **Author:** successjoseph ([github.com/successjoseph](https://github.com/successjoseph))
- **License:** No license file included in this repository — all rights reserved by default. `README.md` in the repo exists but is currently empty.
