from fastapi.testclient import TestClient

from web_app import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_homepage():
    r = client.get("/")
    assert r.status_code == 200
    assert "AI Job Tracker" in r.text


def test_add_and_list_job():
    r = client.post("/api/jobs", json={"company": "TestCo", "role": "AI Intern", "status": "applied"})
    assert r.status_code == 201
    jobs = client.get("/api/jobs").json()["jobs"]
    assert any(j["company"] == "TestCo" for j in jobs)


def test_add_job_requires_company():
    r = client.post("/api/jobs", json={"company": "  "})
    assert r.status_code == 400


def test_match_score_api():
    r = client.post(
        "/api/match",
        json={"resume_skills": ["Python", "MongoDB"], "jd_skills": ["Python", "MongoDB", "AI"]},
    )
    assert r.status_code == 200
    body = r.json()
    assert body["match_score"] == 67
    assert body["missing_skills"] == ["ai"]
