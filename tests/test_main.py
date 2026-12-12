from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_discount_endpoint() -> None:
    response = client.get("/discount", params={"amount": 5000})
    assert response.status_code == 200
    assert response.json() == {"amount": 5000, "final_price": 4750}


def test_invalid_amount() -> None:
    response = client.get("/discount", params={"amount": 0})
    assert response.status_code == 400


def test_content_delivery() -> None:
    response = client.get("/test-content-delivery")
    assert response.status_code == 200
    assert response.json() == {"status": "content delivery test passed"}


def test_openapi_metadata() -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["version"] == "1.1.0"