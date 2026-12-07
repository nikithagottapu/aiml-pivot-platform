# UpshiftAI — AI/ML career-pivot learning platform

In-progress rebuild. This repo currently holds three pieces, mid-transition:

- **`frontend/`** — the current hand-built single-page UI (`preview.html`), 8 learning
  tracks / 112 topics, Pyodide-based in-browser Python practice. Still localStorage-based
  for progress; will be rebuilt in React once the backend below is solid.
- **`server/`** — the new Node.js/Express backend: passwordless signup/login via
  email OTP, JWT sessions. Currently uses a local JSON file (`lowdb`) as a stand-in
  database (see `src/data/db.js`) until a real MongoDB connection is wired in.
  Copy `server/.env.example` to `server/.env` before running.
- **`backend-fastapi/`** — the earlier FastAPI + SQLite dev backend used to author
  and preview the 8 tracks of course content. Being superseded by `server/` + MongoDB.

## Running the Node backend locally

```bash
cd server
cp .env.example .env
npm install
npm start
```
