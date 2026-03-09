from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_generate_tests_endpoint():
    payload = {
        "repository_name": "demo-repo",
        "changed_files": ["svc/logic.py"],
        "files": [{"path": "svc/logic.py", "content": "def score(x):\n    return x * 2\n"}],
    }
    response = client.post("/v1/generate-tests", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["repository_name"] == "demo-repo"
    assert len(body["generated_tests"]) >= 1
