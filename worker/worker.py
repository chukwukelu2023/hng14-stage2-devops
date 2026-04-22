from fastapi import FastAPI, HTTPException
import redis
import uuid
import os

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

app = FastAPI()

def get_redis():
    return redis.Redis(
        host=REDIS_HOST,
        port=REDIS_PORT,
        decode_responses=True
    )

@app.get("/health")
def health():
    try:
        r = get_redis()
        r.ping()
        return {"status": "ok"}
    except redis.RedisError:
        raise HTTPException(status_code=503, detail="redis unavailable")

@app.post("/jobs")
def create_job():
    r = get_redis()
    job_id = str(uuid.uuid4())
    r.lpush("jobs", job_id)
    r.hset(f"job:{job_id}", mapping={"status": "queued"})
    return {"job_id": job_id}

@app.get("/jobs/{job_id}")
def get_job(job_id: str):
    r = get_redis()
    status = r.hget(f"job:{job_id}", "status")
    if not status:
        raise HTTPException(status_code=404, detail="job not found")
    return {"job_id": job_id, "status": status}
