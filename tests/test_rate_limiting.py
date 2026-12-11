
import time
import pytest

from droplet import Droplet
from droplet.core.exceptions import RateLimitExceededError


@pytest.fixture
def db():
    return Droplet(mode='memory')



def test_create_rate_limit(db):
    db.consume_rate_limit("api", limit=5, window=60)

    data = db.rate_limits["api"]

    assert data["count"] == 1
    assert data["limit"] == 5
    assert data["window"] == 60
    assert data["exp"] > time.time()


@pytest.mark.parametrize(
    ("limit", "window"),
    [
        (0, 60),
        (5, 0),
        (0, 0),
        (-1, 60),
        (5, -1),
    ],
)
def test_consume_rate_limit_invalid_values(db, limit, window):
    with pytest.raises(ValueError):
        db.consume_rate_limit("api", limit, window)


@pytest.mark.parametrize(
    ("limit", "window"),
    [
        ("5", 60),
        (5, "60"),
        (5.5, 60),
        (5, 60.5),
    ],
)
def test_consume_rate_limit_invalid_types(db, limit, window):
    with pytest.raises(ValueError):
        db.consume_rate_limit("api", limit, window)


def test_increment_rate_limit(db):
    db.consume_rate_limit("api", limit=5, window=60)
    db.consume_rate_limit("api", limit=5, window=60)

    assert db.rate_limits["api"]["count"] == 2


def test_increment_rate_limit_multiple_times(db):
    db.consume_rate_limit("api", limit=5, window=60)

    for _ in range(3):
        db.consume_rate_limit("api", limit=5, window=60)

    assert db.rate_limits["api"]["count"] == 4


def test_increment_exceeding_limit(db):
    db.consume_rate_limit("api", limit=2, window=60)
    db.consume_rate_limit("api", limit=2, window=60)

    with pytest.raises(RateLimitExceededError, match="exceeded"):
        db.consume_rate_limit("api", limit=2, window=60)

    assert db.rate_limits["api"]["count"] == 2


def test_increment_after_window_expiration(db, monkeypatch):
    current_time = 1000.0

    monkeypatch.setattr(time, "time", lambda: current_time)

    db.consume_rate_limit("api", limit=2, window=60)
    db.consume_rate_limit("api", limit=2, window=60)

    assert db.rate_limits["api"]["count"] == 2

    current_time += 61

    db.consume_rate_limit("api", limit=2, window=60)

    data = db.rate_limits["api"]

    assert data["count"] == 1
    assert data["exp"] == current_time + 60


def test_increment_before_window_expiration(db, monkeypatch):
    current_time = 1000.0

    monkeypatch.setattr(time, "time", lambda: current_time)

    db.consume_rate_limit("api", limit=5, window=60)

    current_time += 30
    db.consume_rate_limit("api", limit=5, window=60)

    assert db.rate_limits["api"]["count"] == 2
