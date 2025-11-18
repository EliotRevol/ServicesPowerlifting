import pytest
from app.domain.models import Performance
from app.domain.errors import MissingFieldException, InvalidNumberException


# ---- TESTS VALIDES ----

def test_create_valid_performance():
    perf = Performance(
        id=None,
        athlete_id=1,
        date="2025-11-11",
        context="training",
        squat_kg=200,
        bench_kg=120,
        deadlift_kg=None,
        notes="Good session",
    )
    assert perf.athlete_id == 1
    assert perf.squat_kg == 200
    assert perf.context == "training"


# ---- TESTS D’ERREURS ----

def test_raise_if_no_lifts():
    """Doit lever MissingFieldException si aucun lift n'est renseigné"""
    with pytest.raises(MissingFieldException):
        Performance(
            id=None,
            athlete_id=1,
            date="2025-11-11",
            context="training",
            squat_kg=None,
            bench_kg=None,
            deadlift_kg=None,
            notes=None,
        )


def test_raise_if_invalid_weight():
    """Doit lever InvalidNumberException si un lift <= 0"""
    with pytest.raises(InvalidNumberException):
        Performance(
            id=None,
            athlete_id=1,
            date="2025-11-11",
            context="training",
            squat_kg=-100,
            bench_kg=None,
            deadlift_kg=None,
            notes=None,
        )


def test_raise_if_invalid_context():
    """Contexte doit être 'training' ou 'meet'"""
    with pytest.raises(InvalidNumberException):
        Performance(
            id=None,
            athlete_id=1,
            date="2025-11-11",
            context="competition",  
            squat_kg=150,
            bench_kg=None,
            deadlift_kg=None,
            notes=None,
        )


def test_raise_if_invalid_date():
    """Date non au format ISO doit lever InvalidNumberException"""
    with pytest.raises(InvalidNumberException):
        Performance(
            id=None,
            athlete_id=1,
            date="11-11-2025",  
            context="training",
            squat_kg=150,
            bench_kg=None,
            deadlift_kg=None,
            notes=None,
        )
