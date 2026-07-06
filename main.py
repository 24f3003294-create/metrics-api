from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import statistics
import time
import uuid

app = FastAPI()

ALLOWED_ORIGIN = "https://dash-8hxer2.example.com"

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_headers(request, call_next):
    start = time.time()
    response = await call_next(request)
    response.headers["X-Request-ID"] = str(uuid.uuid4())
    response.headers["X-Process-Time"] = f"{time.time() - start:.6f}"
    return response


@app.get("/stats")
def stats(values: str = Query(...)):
    nums = list(map(int, values.split(",")))

    return {
        "email": "24f3003294@ds.study.iitm.ac.in",
        "count": len(nums),
        "sum": sum(nums),
        "min": min(nums),
        "max": max(nums),
        "mean": statistics.mean(nums)
    }