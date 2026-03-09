from app.models.schemas import GenerateRequest
from app.service import GenerationService


def test_service_skips_unsupported_files_and_returns_warnings():
    req = GenerateRequest(
        repository_name="demo",
        changed_files=["README.md"],
        files=[{"path": "README.md", "content": "hello"}],
    )
    resp = GenerationService().generate(req)
    assert any("Skipped unsupported file" in warning for warning in resp.warnings)
    assert resp.generated_tests == []


def test_service_returns_summary_and_impacted_components():
    req = GenerateRequest(
        repository_name="demo",
        changed_files=["svc/core.py"],
        files=[{"path": "svc/core.py", "content": "def add(x, y):\n    return x + y\n"}],
    )
    resp = GenerationService().generate(req)
    assert "AI review for demo" in resp.summary
    assert resp.impacted_components == ["svc/core.py"]
    assert len(resp.generated_tests) >= 1
