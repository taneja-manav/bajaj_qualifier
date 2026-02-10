from fastapi.testclient import TestClient
from main import app, OFFICIAL_EMAIL
import os
from unittest.mock import patch

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "is_success": True,
        "official_email": OFFICIAL_EMAIL
    }

def test_fibonacci():
    response = client.post("/bfhl", json={"fibonacci": 7})
    assert response.status_code == 200
    assert response.json()["data"] == [0, 1, 1, 2, 3, 5, 8]

def test_prime():
    response = client.post("/bfhl", json={"prime": [2, 4, 7, 9, 11]})
    assert response.status_code == 200
    assert response.json()["data"] == [2, 7, 11]

def test_lcm():
    response = client.post("/bfhl", json={"lcm": [12, 18, 24]})
    assert response.status_code == 200
    assert response.json()["data"] == 72

def test_hcf():
    response = client.post("/bfhl", json={"hcf": [24, 36, 60]})
    assert response.status_code == 200
    assert response.json()["data"] == 12

def test_ai_integration_mock():
    # Mocking AI response to avoid needing API key during automated tests
    with patch("main.get_ai_response") as mock_ai:
        mock_ai.return_value = "Mumbai"
        response = client.post("/bfhl", json={"AI": "What is the capital of Maharashtra?"})
        assert response.status_code == 200
        assert response.json()["data"] == "Mumbai"

def test_invalid_input_double_keys():
    response = client.post("/bfhl", json={"fibonacci": 5, "prime": [2,3]})
    assert response.status_code == 400

def test_invalid_input_fibonacci_negative():
    response = client.post("/bfhl", json={"fibonacci": -5})
    assert response.status_code == 400

def test_invalid_input_prime_structure():
    response = client.post("/bfhl", json={"prime": "not a list"})
    assert response.status_code == 400
