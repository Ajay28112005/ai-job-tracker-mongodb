"""FastAPI web wrapper for the AI Job Tracker (deployable on Render).

Uses the existing JobStore from app.py:
- If MONGODB_URI env var is set (MongoDB Atlas), jobs are stored in MongoDB.
- Otherwise it falls back to in-memory storage (demo mode; data resets on restart).

Run locally:
    python3 -m uvicorn web_app:app --reload
Then open http://127.0.0.1:8000
"""
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from app import JobStore, match_score

app = FastAPI(title="AI Job Tracker with MongoDB")
store = JobStore()

# Seed sample jobs only when the store is empty (first run / fresh demo).
try:
    if not store.all():
        store.add({"company": "QuickHyre", "role": "AI Intern", "status": "applied"})
        store.add({"company": "EY", "role": "Full Stack Developer Intern", "status": "preparing"})
except Exception:
    pass


class JobIn(BaseModel):
    company: str
    role: str = ""
    status: str = "applied"


class MatchIn(BaseModel):
    resume_skills: list[str]
    jd_skills: list[str]


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "storage": "mongodb" if store.collection is not None else "memory (demo fallback)",
    }


@app.get("/api/jobs")
def list_jobs():
    return {"jobs": store.all()}


@app.post("/api/jobs", status_code=201)
def add_job(job: JobIn):
    if not job.company.strip():
        raise HTTPException(status_code=400, detail="company is required")
    saved = store.add(
        {"company": job.company.strip(), "role": job.role.strip(), "status": job.status.strip() or "applied"}
    )
    return {"job": saved}


@app.post("/api/match")
def match(payload: MatchIn):
    resume = {s.lower() for s in payload.resume_skills}
    jd = {s.lower() for s in payload.jd_skills}
    return {
        "match_score": match_score(payload.resume_skills, payload.jd_skills),
        "matched_skills": sorted(resume & jd),
        "missing_skills": sorted(jd - resume),
    }


@app.get("/", response_class=HTMLResponse)
def home():
    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Job Tracker with MongoDB</title>
<style>
body{font-family:system-ui,sans-serif;max-width:760px;margin:2rem auto;padding:0 1rem;line-height:1.5}
input,button{padding:.5rem;margin:.2rem} button{cursor:pointer}
li{margin:.3rem 0} .card{border:1px solid #ccc;border-radius:8px;padding:1rem;margin:1rem 0}
</style></head><body>
<h1>AI Job Tracker with MongoDB</h1>
<p>Track job applications and score resume-JD skill match. Storage: MongoDB Atlas when
<code>MONGODB_URI</code> is set, otherwise in-memory demo fallback.</p>

<div class="card"><h2>Tracked jobs</h2><ul id="jobs"></ul></div>

<div class="card"><h2>Add a job</h2>
<input id="company" placeholder="Company"><input id="role" placeholder="Role">
<input id="status" placeholder="Status (applied)">
<button onclick="addJob()">Add job</button></div>

<div class="card"><h2>Resume-JD match score</h2>
<input id="resume" size="40" placeholder="Resume skills, comma separated">
<input id="jd" size="40" placeholder="JD skills, comma separated">
<button onclick="checkMatch()">Check match</button>
<p id="matchResult"></p></div>

<script>
async function loadJobs(){
  const r = await fetch('/api/jobs'); const data = await r.json();
  const ul = document.getElementById('jobs'); ul.innerHTML='';
  data.jobs.forEach(j=>{
    const li=document.createElement('li');
    li.textContent = [j.company, j.role, j.status].filter(Boolean).join(' - ');
    ul.appendChild(li);
  });
}
async function addJob(){
  const body={company:document.getElementById('company').value,
              role:document.getElementById('role').value,
              status:document.getElementById('status').value||'applied'};
  await fetch('/api/jobs',{method:'POST',headers:{'Content-Type':'application/json'},
                           body:JSON.stringify(body)});
  loadJobs();
}
async function checkMatch(){
  const split=id=>document.getElementById(id).value.split(',').map(s=>s.trim()).filter(Boolean);
  const r=await fetch('/api/match',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({resume_skills:split('resume'),jd_skills:split('jd')})});
  const d=await r.json();
  document.getElementById('matchResult').textContent =
    'Match: '+d.match_score+'/100 | Missing: '+(d.missing_skills.join(', ')||'none');
}
loadJobs();
</script></body></html>"""
