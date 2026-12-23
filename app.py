import os
try:
    from pymongo import MongoClient
except Exception:
    MongoClient = None

class JobStore:
    def __init__(self):
        self.memory = []
        self.collection = None
        uri = os.getenv("MONGODB_URI")
        if uri and MongoClient:
            try:
                client = MongoClient(uri, serverSelectionTimeoutMS=5000)
                client.admin.command("ping")
                self.collection = client["job_tracker"]["applications"]
            except Exception:
                # MongoDB unreachable (e.g. Atlas not set up yet):
                # fall back to in-memory so the demo still runs.
                self.collection = None
    def add(self, job):
        if self.collection is not None:
            self.collection.insert_one(dict(job))
        else:
            self.memory.append(job)
        return job
    def all(self):
        if self.collection is not None:
            return list(self.collection.find({}, {"_id": 0}))
        return list(self.memory)

def match_score(resume_skills, jd_skills):
    r = {s.lower() for s in resume_skills}
    j = {s.lower() for s in jd_skills}
    if not j:
        return 0
    return round(100 * len(r & j) / len(j))

if __name__ == "__main__":
    store = JobStore()
    store.add({"company": "QuickHyre", "role": "AI Intern", "status": "applied"})
    print(store.all())
    print("Match:", match_score(["Python","AI","Deep Learning"], ["Python","AI","Deep Learning","MongoDB"]))
