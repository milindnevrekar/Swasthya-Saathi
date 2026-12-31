from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_content_is_unavailable_without_approved_pack():
    response = client.get("/content/status")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "not_available"
    assert body["scheme_claims_loaded"] is False
