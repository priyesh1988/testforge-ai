from __future__ import annotations

from app.ai_layer import AISummaryEngine
from app.analyzer import CodeAnalyzer
from app.generator.test_generator import GeneratedTestPlanner
from app.models.schemas import GenerateRequest, GenerateResponse


class GenerationService:
    def __init__(self) -> None:
        self.generator = GeneratedTestPlanner()
        self.analyzer = CodeAnalyzer()
        self.ai = AISummaryEngine()

    def generate(self, req: GenerateRequest) -> GenerateResponse:
        generated_tests = []
        warnings: list[str] = []
        for item in req.files:
            path = item["path"]
            content = item["content"]
            if not path.endswith(".py"):
                warnings.append(f"Skipped unsupported file: {path}")
                continue
            generated_tests.extend(self.generator.generate(path, content))

        impacted = self.analyzer.impacted_components(req.files, req.changed_files)
        summary = self.ai.summarize(req.repository_name, generated_tests, impacted)
        if not generated_tests:
            warnings.append("No test candidates generated. Provide Python production files with functions, routes, or integrations.")
        return GenerateResponse(
            repository_name=req.repository_name,
            impacted_components=impacted,
            summary=summary,
            generated_tests=generated_tests,
            warnings=warnings,
        )
