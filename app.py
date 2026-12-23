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
            self.collection = MongoClient(uri)["job_tracker"]["applications"]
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
