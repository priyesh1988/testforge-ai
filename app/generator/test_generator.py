from __future__ import annotations

from app.analyzer import CodeAnalyzer, FileInsights
from app.models.schemas import GeneratedTest


class GeneratedTestPlanner:
    def __init__(self) -> None:
        self.analyzer = CodeAnalyzer()

    def generate(self, path: str, content: str) -> list[GeneratedTest]:
        insights = self.analyzer.analyze(path, content)
        tests: list[GeneratedTest] = []
        tests.extend(self._unit_tests(insights))
        tests.extend(self._functional_tests(insights))
        tests.extend(self._integration_tests(insights))
        return tests

    def _module_name(self, path: str) -> str:
        return path.removesuffix(".py").replace("/", ".")

    def _test_path(self, prefix: str, path: str) -> str:
        base = path.removesuffix(".py").replace("/", "_")
        return f"tests/{prefix}_{base}.py"

    def _unit_tests(self, insights: FileInsights) -> list[GeneratedTest]:
        tests: list[GeneratedTest] = []
        module = self._module_name(insights.path)
        for func in insights.functions[:5]:
            if func.startswith("_"):
                continue
            content = f'''import pytest\nfrom {module} import {func}\n\n\ndef test_{func}_basic_behavior():\n    """Replace placeholders with real inputs and assertions."""\n    pytest.skip("Populate realistic inputs for {func}")\n'''
            tests.append(GeneratedTest(
                test_type="unit",
                target=f"{insights.path}:{func}",
                rationale=f"Exercise the function {func} in isolation with deterministic inputs.",
                filename=self._test_path("unit", insights.path),
                content=content,
                confidence=0.82,
            ))
        return tests

    def _functional_tests(self, insights: FileInsights) -> list[GeneratedTest]:
        if not insights.api_routes:
            return []
        module = self._module_name(insights.path)
        routes = "\n".join(
            f"def test_{route}_endpoint(client):\n    pytest.skip(\"Wire request/response assertions for {route}\")\n"
            for route in insights.api_routes
        )
        content = f'''import pytest\nfrom fastapi.testclient import TestClient\nfrom {module} import app\n\n\n@pytest.fixture()\ndef client():\n    return TestClient(app)\n\n\n{routes}'''
        return [GeneratedTest(
            test_type="functional",
            target=insights.path,
            rationale="Validate endpoint contracts and user-visible behavior.",
            filename=self._test_path("functional", insights.path),
            content=content,
            confidence=0.76,
        )]

    def _integration_tests(self, insights: FileInsights) -> list[GeneratedTest]:
        if not insights.db_touchpoints and not any("requests" in imp or "httpx" in imp for imp in insights.imports):
            return []
        module = self._module_name(insights.path)
        content = f'''import pytest\n\n\ndef test_{insights.path.removesuffix('.py').replace('/', '_')}_integration_flow():\n    """Replace with real dependency wiring such as DB/session/http mocks or ephemeral containers."""\n    pytest.skip("Add integration environment setup for {module}")\n'''
        return [GeneratedTest(
            test_type="integration",
            target=insights.path,
            rationale="Validate service boundaries, persistence, and external dependency behavior.",
            filename=self._test_path("integration", insights.path),
            content=content,
            confidence=0.71,
        )]
