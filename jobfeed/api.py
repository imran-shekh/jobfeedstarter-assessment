# api.py   (pip install fastapi uvicorn; run: uvicorn jobfeed.api:app)
from fastapi import FastAPI
from .feed import load, search

app = FastAPI()
JOBS = load()

@app.get("/jobs")
def jobs(city: str | None = None, q: str | None = None):
    return search(JOBS, city=city, role_contains=q)