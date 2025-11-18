from dataclasses import dataclass
from .errors import *
from typing import Optional
from datetime import date

@dataclass
class Performance():
    id : Optional[int]
    athlete_id : int
    date : str 
    context : str 
    squat_kg : Optional[float]
    bench_kg : Optional[float]
    deadlift_kg: Optional[float]
    notes: Optional[str] = None

    def __post_init__(self):

        try:
            date.fromisoformat(self.date)
        except Exception:
            raise InvalidNumberException("date must be ISO YYYY-MM-DD")

        if self.context not in {"training", "meet"}:
            raise InvalidNumberException("context must be 'training' or 'meet'")

        if not self.squat_kg and not self.bench_kg and not self.deadlift_kg:
            raise MissingFieldException("At least one lift must be filled")
        
        if self.squat_kg is not None and self.squat_kg <= 0 or self.bench_kg is not None and self.bench_kg <= 0 or self.deadlift_kg is not None and  self.deadlift_kg <= 0:
            raise InvalidNumberException("Lift must be greater than 0 kilo")