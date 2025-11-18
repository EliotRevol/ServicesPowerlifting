from fastapi import FastAPI,HTTPException,Query
from app.service.services import PerformanceService
from app.repository.repository import PerformanceRepository
from contextlib import asynccontextmanager
from dataclasses import asdict
from app.domain.errors import NotFoundException
from pydantic import BaseModel
from typing import Optional


repo = PerformanceRepository("performance.db")
service = PerformanceService(repo)

@asynccontextmanager
async def lifespan(app: FastAPI):
    repo.init_db("migrations/init.sql")
    print("Database initialized ✅")
    yield
    print("Shutting down app...")

app = FastAPI(lifespan=lifespan)

class PerformanceIn(BaseModel):
    athlete_id : int
    date : str 
    context : str 
    squat_kg : Optional[float] = None
    bench_kg : Optional[float] = None
    deadlift_kg: Optional[float] = None
    notes: Optional[str] = None

@app.get("/v1/performances/{id}",status_code=200)
async def get_id(id : int):
    try:
        element = service.get(id)
        return asdict(element)
    except NotFoundException as e:
        raise HTTPException(detail=str(e),status_code=404)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/v1/performances",status_code=201)
async def create(performance: PerformanceIn):
    try:
        data = performance.model_dump(exclude_none=False)
        perf = service.create(data)
        return {"id": perf.id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/v1/performances", status_code=200)
async def list_performances(
    athlete_id: int = Query(..., description="ID of the athlete"),
    from_date: Optional[str] = Query(None, alias="from"),
    to_date: Optional[str] = Query(None, alias="to"),
    context: Optional[str] = Query(None, pattern="^(training|meet)$")
):
    try:
        items = service.list(
            athlete_id=athlete_id,
            from_date=from_date,
            to_date=to_date,
            context=context.lower() if context else None,
        )
        # items = list[Performance] attendu → on renvoie des dicts
        return [asdict(p) for p in items]
    except NotFoundException:
        return []
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/v1/athletes/{athlete_id}/bests", status_code=200)
async def bests_by_athlete(athlete_id: int):
    try:
        result = service.bests(athlete_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
# app/api/app.py
@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.get("/readyz")
def readyz():
    try:
        repo.get(0)  
        return {"ready": True}
    except Exception:
        raise HTTPException(status_code=503, detail="Not ready")
