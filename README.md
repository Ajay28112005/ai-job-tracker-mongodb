# AI Job Tracker with MongoDB

Small real-world project: track job applications, store them in MongoDB, and score
resume-JD keyword match. Now with a FastAPI web UI, deployed live on Render.

**Live demo:** https://ai-job-tracker-mongodb.onrender.com (after Render deploy;
free tier sleeps when idle, first load can take ~50 seconds)

## Run locally — one click (easiest)
No terminal commands needed:

- **Mac:** double-click **`run.command`** in Finder.
- **Windows:** double-click **`run.bat`**.

The script goes to the project folder by itself, installs requirements on
the first run only, opens http://127.0.0.1:8000 in your browser, and starts
the server. Keep that window open while using the app; press **Ctrl+C** in
it to stop.

> Mac note: the first time, macOS may block it ("unidentified developer").
> Right-click `run.command` -> **Open** -> **Open** once; after that,
> double-click works. If it opens as a text file instead of running, the
> executable permission was lost while unzipping — run
> `chmod +x run.command` once in Terminal, or use the manual commands below.

## Run locally (manual commands, Mac)
```bash
python3 -m pip install -r requirements.txt
python3 app.py            # CLI demo, prints jobs + Match: 75
python3 -m uvicorn web_app:app --reload
```
Then open http://127.0.0.1:8000

## Tests
```bash
python3 -m pytest -q
```

## API
| Endpoint | What it does |
|---|---|
| `GET /` | Web page: job list, add-job form, match checker |
| `GET /api/health` | `{"status": "ok", "storage": "mongodb" or "memory (demo fallback)"}` |
| `GET /api/jobs` | List tracked jobs |
| `POST /api/jobs` | Add job `{"company": "...", "role": "...", "status": "applied"}` |
| `POST /api/match` | `{"resume_skills": [...], "jd_skills": [...]}` -> score + missing skills |

## Storage: MongoDB Atlas (optional but recommended)
Without `MONGODB_URI`, the app uses an in-memory fallback so the demo still runs,
but data resets whenever the server restarts. For real storage:

1. Create a free cluster at https://www.mongodb.com/atlas
2. Database Access -> create a database user (username + password).
3. Network Access -> allow access from anywhere (`0.0.0.0/0`) for the demo,
   or restrict it later.
4. Connect -> Drivers -> copy the connection string, e.g.
   `mongodb+srv://<user>:<password>@cluster0.xxxxx.mongodb.net/`
5. Set it as the `MONGODB_URI` environment variable (locally or in Render).

**Never commit the connection string / password to GitHub.** It goes only in
environment variables (Render dashboard -> Environment, or your local shell).

## Deploy on Render (free)
1. Push this repo to GitHub.
2. https://render.com -> login with GitHub -> Dashboard -> **New Web Service**.
3. Select repo `Ajay28112005/ai-job-tracker-mongodb`.
4. Language/runtime: **Docker** (the `Dockerfile` runs
   `uvicorn web_app:app --host 0.0.0.0 --port $PORT`).
5. Instance type: **Free ($0/month)** - do not pick the $7 plan.
6. Environment -> add `MONGODB_URI` = your Atlas connection string (optional;
   without it the demo runs in-memory).
7. **Deploy web service** -> wait for "Live" -> open the `*.onrender.com` URL.

## What it shows
- Python, FastAPI REST APIs, MongoDB (pymongo `MongoClient` / `insert_one` / `find`),
  keyword match scoring, Docker, Render deployment, pytest tests

## Honest limitations
- In-memory fallback loses data on restart; Atlas fixes that.
- No login/auth yet; match score is simple keyword overlap, not ML.
