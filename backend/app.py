from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
import os
import random
import uvicorn

app = FastAPI(title="spbu-backend", version="1.0.0")

@app.get("/", response_class=JSONResponse)
def index():
    return {
        "service": "backend",
        "message": "Hello from backend",
    }


@app.get("/health")
def health():
    return "OK"


@app.get("/api/random", response_class=JSONResponse)
def random_in_range(a: int = Query(..., description="First number"), b: int = Query(..., description="Second number")):
    low, high = (a, b) if a <= b else (b, a)
    # Inclusive random integer in [low, high]
    try:
        value = random.randint(low, high)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid range")
    return {"value": value, "min": low, "max": high}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=False)
