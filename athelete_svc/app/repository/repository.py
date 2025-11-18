import sqlite3 as sql
from typing import Optional
from pathlib import Path

class Repository:
    def __init__(self, db_path: str):
        self.db = db_path

    def init_db(self, schema_rel: str = "migrations/001_init.sql"):
        # base_dir = dossier "app/"
        base_dir = Path(__file__).resolve().parent.parent
        schema_path = base_dir / schema_rel

        if not schema_path.exists():
            raise FileNotFoundError(f"Migration file not found at: {schema_path}")

        # crée le dossier de la DB si besoin (ex: "data/athletes.db")
        db_parent = Path(self.db).parent
        if str(db_parent) and not db_parent.exists():
            db_parent.mkdir(parents=True, exist_ok=True)

        with sql.connect(self.db) as conn, schema_path.open("r", encoding="utf-8") as f:
            conn.executescript(f.read())

    def _connect(self) -> sql.Connection:
        con = sql.connect(self.db)
        con.row_factory = sql.Row  # pour avoir des lignes indexables par nom de colonne
        return con

    def get(self, id: int) -> Optional[sql.Row]:
        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM ATHLETES WHERE id = ?", (id,))
            row = cursor.fetchone()
            cursor.close()
            return row  # None si introuvable

    def remove(self, id: int) -> int:
        with self._connect() as connection:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM ATHLETES WHERE id = ?", (id,))
            deleted = cursor.rowcount  # 0 si rien supprimé
            cursor.close()
            # commit implicite via le context manager si pas d’exception
            return deleted

    def save(self, athlete) -> int:
        with self._connect() as connection:
            cursor = connection.cursor()
            # Idéal: laisser l'id en AUTOINCREMENT -> on n'insère pas l'id si None
            cursor.execute(
                "INSERT INTO ATHLETES (name, weight, experience, sex, club, age) VALUES (?, ?, ?, ?, ?, ?)",
                (athlete.name, athlete.weight, athlete.experience, athlete.sex, athlete.club, athlete.age)
            )
            new_id = cursor.lastrowid
            cursor.close()
            return new_id

    def find(self, key:str, value):
        with self._connect() as connection:
            cursor = connection.cursor()
            result = cursor.execute(f"SELECT * FROM ATHLETES WHERE {key} = ?",(value,))
            rows = result.fetchall()
            cursor.close()
            return rows