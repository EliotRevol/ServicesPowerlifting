import pathlib
import json
import pytest
from fastapi.testclient import TestClient

# On importe le module API pour pouvoir monkeypatcher ses globals (repo/service)
import app.api.app as api_app
from app.repository.repository import PerformanceRepository
from app.service.services import PerformanceService


@pytest.fixture(scope="function")
def client(tmp_path: pathlib.Path) -> TestClient:
    db_path = tmp_path / "test_perfs.db"
    repo = PerformanceRepository(str(db_path))

    repo.init_db("migrations/init.sql")

    api_app.repo = repo
    api_app.service = PerformanceService(repo)

    return TestClient(api_app.app)


def test_create_and_get_performance(client: TestClient):
    # --- Create ---
    payload = {
        "athlete_id": 1,
        "date": "2025-11-11",
        "context": "training",
        "squat_kg": 180.0,
        "bench_kg": 120.0,
        "deadlift_kg": None,
        "notes": "good session",
    }
    r = client.post("/v1/performances", json=payload)
    assert r.status_code == 201, r.text
    perf_id = r.json()["id"]
    assert isinstance(perf_id, int)

    # --- Get ---
    r = client.get(f"/v1/performances/{perf_id}")
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["athlete_id"] == 1
    assert body["context"] == "training"
    assert body["squat_kg"] == 180.0
    assert body["bench_kg"] == 120.0
    assert body["deadlift_kg"] is None


def test_list_and_bests(client: TestClient):
    # seed 2 perfs
    for p in (
        {"athlete_id": 2, "date": "2025-11-10", "context": "training", "squat_kg": 170.0},
        {"athlete_id": 2, "date": "2025-11-12", "context": "meet",     "squat_kg": 185.0, "bench_kg": 120.0, "deadlift_kg": 220.0},
    ):
        client.post("/v1/performances", json=p)

    # list par athlete_id
    r = client.get("/v1/performances", params={"athlete_id": 2})
    assert r.status_code == 200
    items = r.json()
    assert isinstance(items, list)
    assert len(items) >= 2

    # bests
    r = client.get("/v1/athletes/2/bests")
    assert r.status_code == 200
    bests = r.json()
    assert set(bests.keys()) == {"squat_kg", "bench_kg", "deadlift_kg", "total_kg"}
    assert bests["squat_kg"] == 185.0
    assert bests["bench_kg"] == 120.0
    assert bests["deadlift_kg"] == 220.0
    assert bests["total_kg"] == 185.0 + 120.0 + 220.0


def test_get_not_found_returns_404(client: TestClient):
    r = client.get("/v1/performances/999999")
    assert r.status_code == 404
