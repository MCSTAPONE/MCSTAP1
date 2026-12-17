"""Local integration checks. Build frontend first. No SAP or PostgreSQL required."""
import os
import sqlite3
import subprocess
import threading
import time
from unittest.mock import MagicMock

import httpx
import pytest
import uvicorn
from fastapi.testclient import TestClient

from api import main, execution_detail, execution_history, reports


def credentials():
    return {"username": "admin", "password": os.getenv("MCSTAP_ADMIN_PASSWORD") or "admin"}


def test_login_logout():
    client = TestClient(main.app, follow_redirects=False)
    assert client.get("/api/v1/dashboard").status_code == 401
    assert client.post("/pm/run").status_code == 401
    assert client.get("/dashboard", headers={"accept": "text/html"}).headers["location"] == "/login"
    assert client.get("/login").status_code == 200
    wrong = client.post("/auth/login", data={"username":"admin", "password":"wrong"})
    assert wrong.headers["location"] == "/login?error=1"
    assert client.get("/auth/session").status_code == 401
    result = client.post("/auth/login", data=credentials())
    assert result.headers["location"] == "/dashboard"
    assert "httponly" in result.headers["set-cookie"].lower()
    token = client.cookies["mcstap_session"]
    assert client.get("/auth/session").json()["username"] == "admin"
    client.post("/auth/logout")
    assert client.get("/auth/session", headers={"cookie":"mcstap_session="+token}).status_code == 401


def history_db():
    db = sqlite3.connect(":memory:")
    db.create_function("to_regclass", 1, lambda name: name)
    db.executescript("""
        CREATE TABLE execution_master(execution_id, test_case_id, start_time,
          end_time, duration_seconds, execution_status);
        INSERT INTO execution_master VALUES
          (40,'TC1',NULL,NULL,10,'SUCCESS'),
          (41,'TC2',NULL,NULL,20,'FAILED'),
          (42,'TC3',NULL,NULL,NULL,'RUNNING');
    """)
    return db


@pytest.fixture
def backend(monkeypatch):
    for module in (main, execution_history):
        monkeypatch.setattr(module, "get_connection", history_db)
    db = MagicMock()
    db.cursor.return_value.fetchall.return_value = [
        (40, 1, "TC1", "Sample test", "SUCCESS", {"Order": "XYZ"}, "2026-01-01",
         10, "QA", "Test", "SYS", "001", "EN", "SAP")
    ]
    monkeypatch.setattr(reports, "get_connection", lambda: db)
    client = TestClient(main.app)
    assert client.post("/auth/login", data=credentials(), follow_redirects=False).status_code == 303
    return client


def test_compatibility(backend):
    assert backend.get("/api/v1/dashboard").json() == {
        "total_executions": 3, "success_count": 1, "failed_count": 1,
        "running_count": 1, "avg_runtime": 15, "latest_execution": [42, "TC3", "RUNNING", None]
    }
    assert backend.get("/api/v1/executions").json()[0][0] == 42
    for path in ("/dashboard", "/executions", "/reports/executions", "/pm", "/pm/execution"):
        assert backend.get(path).status_code == 200


def test_runs_schema(backend, monkeypatch):
    db = MagicMock()
    cursor = db.cursor.return_value
    cursor.fetchone.side_effect = [(False,), (0, 0, 0, 0, 0), None, (False,)]
    for module in (main, execution_detail):
        monkeypatch.setattr(module, "get_connection", lambda: db)
    assert backend.get("/api/v1/dashboard").json()["latest_execution"] is None
    assert "test_execution_runs" in cursor.execute.call_args.args[0]
    response = backend.get("/executions/42", follow_redirects=False)
    assert response.headers["location"] == "/reports/executions/42"


def test_production_frontend(backend):
    server = uvicorn.Server(uvicorn.Config(main.app, host="127.0.0.1", port=8000))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    process = subprocess.Popen(
        ["node", "node_modules/next/dist/bin/next", "start", "-H", "127.0.0.1", "-p", "18282"],
        cwd="frontend", env=dict(os.environ, FASTAPI_URL="http://127.0.0.1:8000")
    )
    try:
        with httpx.Client(base_url="http://127.0.0.1:18282", timeout=10, trust_env=False) as client:
            for _ in range(100):
                assert process.poll() is None
                try:
                    if server.started and client.get("/login").status_code == 200:
                        break
                except httpx.ConnectError:
                    pass
                time.sleep(.15)
            assert client.get("/dashboard").headers["location"].endswith("/login")
            assert client.get("/api/v1/dashboard").status_code == 401
            assert client.post("/auth/login", data=credentials()).status_code == 303
            assert client.get("/health").json() == {"framework": "OK"}
            for path, content in [
                ("/dashboard", "/executions/42"), ("/executions", "TC3"),
                ("/pm", "Maintenance Order Lifecycle"), ("/pm/execution", "Run PM Flow"),
                ("/reports", "Execution Evidence"), ("/reports/executions", "Sample test"),
                ("/static/css/dashboard.css", ".tile"), ("/risk", "<html"), ("/test-scripts", "test_iw31.py")
            ]:
                result = client.get(path)
                assert result.status_code == 200 and content in result.text, path
    finally:
        process.terminate()
        process.wait(timeout=10)
        server.should_exit = True
        thread.join(timeout=5)

