# UpshiftAI — AI/ML career-pivot learning platform

8 learning tracks, 114 topics, in-browser Python practice and quizzes.

| Folder | What it is |
|---|---|
| `client/` | React app (Vite) |
| `server/` | Express API: email-code login, content, progress, quiz scoring. MongoDB via Mongoose |
| `python/` | Content loader, and a FastAPI service that writes practice hints with Claude |
| `content/` | `tracks.json`, the source of all course content |

`frontend/` and `backend-fastapi/` are the previous version. Nothing above uses them.

Learner code runs in the browser with Pyodide, never on the server.

## Run locally

Needs Node 18+ and Python 3.11+.

```bash
npm run setup                          # once
cp server/.env.example server/.env     # once
npm run dev
```

Open http://localhost:5173. By default no email is sent: the login code is printed in the terminal. To email codes, set
`GMAIL_USER` and `GMAIL_APP_PASSWORD` in `server/.env` (or the root `.env` for Docker) and restart.

The first run downloads MongoDB (about 600 MB); data is kept in `server/.data`.
To use Atlas or your own MongoDB, set `MONGODB_URI` in `server/.env`.

"Get a hint" needs `ANTHROPIC_API_KEY` in `server/.env` (or a sign-in with `ant auth login`).
Each hint is a paid API call, limited to 30 per user per hour.

## Run with Docker

```bash
cp .env.example .env    # fill in the two secrets
docker compose up --build
```

Open http://localhost:8080. Login codes appear in `docker compose logs server`.

## Editing content

Change `content/tracks.json`, then run `node scripts/python.js load_content.py`.
Keep each topic's `key` unchanged: saved progress refers to it.

## Tests

```bash
npm test
```

## Before deploying

Gmail suits only small groups (it limits daily sending), and the login token is kept in the browser's localStorage.
