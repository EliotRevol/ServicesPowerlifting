from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.repository.repository import Repository
from app.service.services import AthleteService
from app.domain.models import Athlete
from contextlib import asynccontextmanager
import dataclasses

app = FastAPI()

# --- Dépendances globales (simple pour ton prototype)
repo = Repository("athletes.db")
service = AthleteService(repo)


# --- Schéma Pydantic (pour validation des requêtes)
class AthleteIn(BaseModel):
    name: str
    sex: str
    age: int
    weight: int
    experience: int
    club: str | None = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    repo.init_db("migrations/init.sql")
    print("Database initialized ✅")
    yield
    print("Shutting down app...")

app = FastAPI(lifespan=lifespan)


@app.post("/v1/athletes/", status_code=201)
async def create_athlete(athlete_in: AthleteIn):
    try:
        data = athlete_in.dict()
        athlete = service.create(data)
        return {"id": athlete.id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

@app.get("/v1/athletes/{id}",status_code=200)
async def get_athlete(id:int):
    try:
        athlete = service.get(id)
        if not athlete:
            raise HTTPException(status_code=404, detail="No athletes found with the given ID")
        return dataclasses.asdict(athlete)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/v1/athlete/", status_code = 200)
async def find_athlete(key:str,value):
    try:
        athletes = service.find(key,value)
        if athletes == []:
            raise HTTPException(status_code=404, detail="No athletes corresponding")
        return [dataclasses.asdict(athlete) for athlete in athletes]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))