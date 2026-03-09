from app.generator.test_generator import GeneratedTestPlanner


def test_generator_produces_unit_functional_and_integration_candidates():
    content = """
import requests
from fastapi import FastAPI
app = FastAPI()

def calculate_total(x, y):
    return x + y

@app.get('/health')
def health():
    return {'ok': True}


def persist(session):
    session.execute('select 1')
"""
    tests = GeneratedTestPlanner().generate("service/app.py", content)
    kinds = {test.test_type for test in tests}
    assert {"unit", "functional", "integration"}.issubset(kinds)
