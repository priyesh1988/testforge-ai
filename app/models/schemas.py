from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field

TestType = Literal["unit", "functional", "integration"]


class GenerateRequest(BaseModel):
    repository_name: str = Field(..., min_length=1)
    files: list[dict[str, str]] = Field(default_factory=list)
    changed_files: list[str] = Field(default_factory=list)
    language: Literal["python"] = "python"


class GeneratedTest(BaseModel):
    test_type: TestType
    target: str
    rationale: str
    filename: str
    content: str
    confidence: float = Field(ge=0.0, le=1.0)


class GenerateResponse(BaseModel):
    repository_name: str
    impacted_components: list[str]
    summary: str
    generated_tests: list[GeneratedTest]
    warnings: list[str] = Field(default_factory=list)
