from fastapi.testclient import TestClient

import app
from reader.local_guard import TOKEN_HEADER


def test_validation_errors_do_not_echo_body() -> None:
    client = TestClient(app.app, base_url="http://127.0.0.1:8787")
    headers = {TOKEN_HEADER: app.LOCAL_REQUEST_TOKEN}
    response = client.post("/api/local/manual-scan", headers=headers, json={"reader_id": "synthetic-canary"})
    assert response.status_code == 422
    assert "synthetic-canary" not in response.text
    assert response.headers["cache-control"] == "no-store"


def test_conflicting_origin_signals_are_denied() -> None:
    client = TestClient(app.app, base_url="http://127.0.0.1:8787")
    headers = {TOKEN_HEADER: app.LOCAL_REQUEST_TOKEN, "Origin": "http://127.0.0.1:8787", "Sec-Fetch-Site": "cross-site"}
    response = client.post("/api/local/manual-scan", headers=headers, json={})
    assert response.status_code == 403
    assert response.headers["cache-control"] == "no-store"
