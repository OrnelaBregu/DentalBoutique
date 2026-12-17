"""Smoke tests: the app imports and its home page renders without API keys."""
from app import app


def test_home_page_renders():
    response = app.test_client().get("/")
    assert response.status_code == 200


def test_chat_rejects_empty_message():
    response = app.test_client().post("/chat", json={})
    assert response.status_code == 400
