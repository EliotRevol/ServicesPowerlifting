PRAGMA foreign_keys = ON;

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS performances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    athlete_id INTEGER NOT NULL,
    date TEXT NOT NULL,             
    context TEXT NOT NULL CHECK (context IN ('training','meet')),
    squat_kg REAL,
    bench_kg REAL,
    deadlift_kg REAL,
    notes TEXT
);

CREATE INDEX IF NOT EXISTS idx_performances_athlete_date
    ON performances (athlete_id, date);
