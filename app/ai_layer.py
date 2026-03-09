from __future__ import annotations

from app.models.schemas import GeneratedTest


class AISummaryEngine:
    def summarize(self, repository_name: str, tests: list[GeneratedTest], impacted_components: list[str]) -> str:
        unit_count = sum(t.test_type == "unit" for t in tests)
        functional_count = sum(t.test_type == "functional" for t in tests)
        integration_count = sum(t.test_type == "integration" for t in tests)
        focus = ", ".join(impacted_components[:4]) if impacted_components else "detected modules"
        return (
            f"AI review for {repository_name}: generated {len(tests)} tests "
            f"({unit_count} unit, {functional_count} functional, {integration_count} integration) "
            f"focused on {focus}. Prioritize validating edge cases and real dependency behavior before merge."
        )
