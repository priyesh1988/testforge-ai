# TestForge AI MVP

An AI-assisted MVP that reads Python production code, identifies likely test targets, and generates starter **unit**, **functional**, and **integration** tests with rationale and confidence scores.

## What it does

- scans Python source files
- detects functions, API routes, and integration touchpoints
- generates starter test files for:
  - unit testing
  - functional testing
  - integration testing
- returns an AI-style summary of impacted components and suggested validation focus
- exposes the workflow through a FastAPI API

## Why it is different

Most tools stop at “generate some tests.”

This MVP is structured around a fuller workflow:
- code understanding
- test-type planning
- generated test artifacts
- confidence scoring
- impact summary for reviewers

That makes it a better foundation for a real product around production test generation.

## Repo structure

```text
app/
  analyzer.py
  ai_layer.py
  main.py
  service.py
  generator/
    test_generator.py
  models/
    schemas.py
examples/
  sample_payload.json
tests/
.github/workflows/
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
uvicorn app.main:app --reload
```

Server:
- API docs: `http://127.0.0.1:8000/docs`
- health: `GET /health`
- generator: `POST /v1/generate-tests`

## How to use

### 1. Start the API

```bash
uvicorn app.main:app --reload
```

### 2. Send a repository payload

```bash
curl -X POST http://127.0.0.1:8000/v1/generate-tests \
  -H "Content-Type: application/json" \
  -d @examples/sample_payload.json
```

### 3. Review generated tests

The response includes:
- impacted components
- AI summary
- generated test files
- rationale for each test
- confidence scores
- warnings

## Example response shape

```json
{
  "repository_name": "payments-api",
  "impacted_components": ["api/routes.py", "services/payments.py"],
  "summary": "AI review for payments-api: generated 4 tests ...",
  "generated_tests": [
    {
      "test_type": "unit",
      "target": "services/payments.py:calculate_fee",
      "filename": "tests/unit_services_payments.py",
      "confidence": 0.82
    }
  ],
  "warnings": []
}
```

## Included test generation behavior

### Unit tests
Generated for public functions.

### Functional tests
Generated when FastAPI-style route decorators are detected.

### Integration tests
Generated when database or outbound dependency patterns are detected.

## Running tests

```bash
pytest -q
```

## MVP limitations

This is an MVP, so the generated tests are starter artifacts rather than fully executable production-grade suites.

Current limitations:
- Python only
- heuristic analysis, not full repo graph reasoning
- generated assertions are placeholders where domain inputs are unknown
- no sandboxed execution of generated tests yet
- no automatic PR creation yet

## Good next steps

- add AST-level dependency graphing
- add sandbox validation for generated tests
- add repo cloning and file system scanning
- add LLM provider abstraction for richer summaries and assertion synthesis
- add PR comment bot integration
- add coverage diffing and flaky test feedback loops

## License

All Rights Reserved.
