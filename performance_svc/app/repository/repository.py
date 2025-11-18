import sqlite3
from app.domain.models import Performance
from dataclasses import asdict
from typing import Optional
from pathlib import Path

class PerformanceRepository():
    def __init__(self, db:str):
        self.db = db

    def _connect(self):
        conn = sqlite3.connect(self.db)
        conn.row_factory = sqlite3.Row
        return conn 
    
    def init_db(self, schema_rel: str = "migrations/init.sql"):
        base_dir = Path(__file__).resolve().parent.parent
        schema_path = base_dir / schema_rel

        if not schema_path.exists():
            raise FileNotFoundError(f"Migration file not found at: {schema_path}")
        
        db_parent = Path(self.db).parent
        if str(db_parent) and not db_parent.exists():
            db_parent.mkdir(parents=True, exist_ok=True)

        with sqlite3.connect(self.db) as conn, schema_path.open("r", encoding="utf-8") as f:
            conn.executescript(f.read())
    
    def create(self,perf:Performance):
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO performances
                    (athlete_id, date, context, squat_kg, bench_kg, deadlift_kg, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (perf.athlete_id, perf.date, perf.context,
                perf.squat_kg, perf.bench_kg, perf.deadlift_kg, perf.notes),
            )
            new_id = cur.lastrowid
            cur.close()
            return new_id
        
    def get(self, id: int) -> Optional[sqlite3.Row]:
        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM performances WHERE id = ?", (id,))
            row = cursor.fetchone()
            cursor.close()
            return row 
    
    def remove(self, id: int) -> int:
        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM performances WHERE id = ?", (id,))
            deleted = cursor.rowcount 
            cursor.close()
            return deleted 
    
    def list(self, athlete_id: int, from_date: str | None = None,
         to_date: str | None = None, context: str | None = None) -> list[sqlite3.Row]:
        sql = "SELECT * FROM performances WHERE athlete_id = ?"
        params: list = [athlete_id]
        if from_date:
            sql += " AND date >= ?"
            params.append(from_date)
        if to_date:
            sql += " AND date <= ?"
            params.append(to_date)
        if context:
            sql += " AND context = ?"
            params.append(context)
        sql += " ORDER BY date ASC"
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(sql, tuple(params))
            rows = cur.fetchall()
            cur.close()
            return rows

    def bests(self, athlete_id: int) -> dict:
        with self._connect() as conn:
            cur = conn.cursor()
            # le plus simple/rapide en SQLite : MAX()
            cur.execute("SELECT MAX(squat_kg) AS squat FROM performances WHERE athlete_id = ?", (athlete_id,))
            squat = cur.fetchone()["squat"]
            cur.execute("SELECT MAX(bench_kg) AS bench FROM performances WHERE athlete_id = ?", (athlete_id,))
            bench = cur.fetchone()["bench"]
            cur.execute("SELECT MAX(deadlift_kg) AS deadlift FROM performances WHERE athlete_id = ?", (athlete_id,))
            deadlift = cur.fetchone()["deadlift"]
            cur.close()
        total = None
        if squat is not None and bench is not None and deadlift is not None:
            total = float(squat) + float(bench) + float(deadlift)
        return {
            "squat_kg": squat,
            "bench_kg": bench,
            "deadlift_kg": deadlift,
            "total_kg": total,
        }



