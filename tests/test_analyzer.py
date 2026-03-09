from app.analyzer import CodeAnalyzer


def test_analyzer_detects_functions_routes_and_db_touchpoints():
    content = """
from fastapi import FastAPI
app = FastAPI()

@app.post('/items')
def create_item(session):
    session.execute('select 1')
    return {'ok': True}
"""
    insights = CodeAnalyzer().analyze("api/items.py", content)
    assert "create_item" in insights.functions
    assert "create_item" in insights.api_routes
    assert "execute" in insights.db_touchpoints
