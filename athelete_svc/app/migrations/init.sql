-- migrations/001_init.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS athletes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  sex TEXT NOT NULL CHECK (sex IN ('M','F')),
  age INTEGER NOT NULL CHECK (age BETWEEN 12 AND 90),
  weight INTEGER NOT NULL CHECK (weight > 0),
  experience INTEGER NOT NULL CHECK (experience >= 0),
  club TEXT
);
