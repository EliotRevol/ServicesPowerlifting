import pytest
from unittest.mock import MagicMock,patch
from app.service.services import PerformanceService
from app.domain.models import Performance

@pytest.fixture
def fake_repo():
    return MagicMock()

@pytest.fixture
def service(fake_repo):
    return PerformanceService(fake_repo)

def test_call(fake_repo,service):
    fake_repo.create.return_value = 42
    data = {
        "athlete_id": 1,
        "date": "2025-11-11",
        "context": "training",
        "squat_kg": 180.0,
        "bench_kg": 120.0,
        "deadlift_kg": None,
        "notes": "test",
    }

    perf = service.create(data)

    assert perf.id==42
    assert isinstance(perf,Performance)


def test_get_returns_performance(service, fake_repo):
    fake_repo.get.return_value = {
        "id": 1,
        "athlete_id": 1,
        "date": "2025-11-11",
        "context": "training",
        "squat_kg": 180,
        "bench_kg": 120,
        "deadlift_kg": None,
        "notes": "test",
    }

    result = service.get(1)

    fake_repo.get.assert_called_once_with(1)
    assert isinstance(result, Performance)
    assert result.athlete_id == 1