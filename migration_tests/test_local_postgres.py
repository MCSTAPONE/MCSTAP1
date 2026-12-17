from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient
from api.main import app
from database import local_postgres as db


def test_offline_probe_and_recovery(monkeypatch):
    clock = MagicMock()
    clock.monotonic.return_value = 10
    monkeypatch.setattr(db, "time", clock)
    monkeypatch.setattr(db, "_next_check", 0)
    monkeypatch.setattr(db, "_address", None)
    reachable = MagicMock()
    reachable.__enter__.return_value.getpeername.return_value = ("127.0.0.1", 5432)
    probe = MagicMock(side_effect=[TimeoutError(), reachable])
    monkeypatch.setattr(db.socket, "create_connection", probe)
    for _ in range(2):
        with pytest.raises(db.LocalDatabaseOffline):
            db.local_address()
    assert probe.call_count == 1
    assert probe.call_args.kwargs["timeout"] == 0.1
    clock.monotonic.return_value += 1.1
    assert db.local_address() == "127.0.0.1"
    assert db.local_address() == "127.0.0.1"
    assert probe.call_count == 2


def test_offline_api_response(monkeypatch):
    from api import main
    import os
    client = TestClient(app)
    client.post("/auth/login", data={"username": "admin", "password": os.getenv("MCSTAP_ADMIN_PASSWORD") or "admin"}, follow_redirects=False)
    monkeypatch.setattr(main, "get_connection", MagicMock(side_effect=db.LocalDatabaseOffline()))
    result = client.get("/api/v1/dashboard")
    assert result.status_code == 503
    assert result.headers["Retry-After"] == "1"
