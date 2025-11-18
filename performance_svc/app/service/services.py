from app.domain.models import Performance
from app.repository.repository import PerformanceRepository
from app.domain.errors import MissingFieldException,InvalidNumberException,NotFoundException
from typing import Optional

class PerformanceService:
    def __init__(self,repo:PerformanceRepository):
        self.repo = repo

    def _row_to_perf(self, row) -> Performance:
        # adapte les noms de colonnes si besoin
        return Performance(
            id=row["id"],
            athlete_id=row["athlete_id"],
            date=row["date"],
            context=row["context"],
            squat_kg=row["squat_kg"],
            bench_kg=row["bench_kg"],
            deadlift_kg=row["deadlift_kg"],
            notes=row["notes"],
        )

    def create(self,data_dict):
        perf = Performance(**data_dict,id=0)
        id = self.repo.create(perf)
        perf.id = id 
        return perf
    
    def get(self,id:int):
        obj = self.repo.get(id)
        if obj == None:
            raise NotFoundException("Could not find performance id")
        return Performance(**obj)

    def delete(self,id:int):
        deleted = self.repo.remove(id)
        if deleted == 0 :
            raise NotFoundException("Could not find performance id")
    
    def list(self,athlete_id:int,from_date:Optional[str]=None,to_date=None,context=None):
        result = self.repo.list(athlete_id,from_date,to_date,context)
        if not result:
            raise NotFoundException("Could not find performance")
        else:
            return [self._row_to_perf(r) for r in result]

    def bests(self,athlete_id):
        return self.repo.bests(athlete_id)