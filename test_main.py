from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Enterprise Data API is running",
        "status": "success",
    }

def test_get_sales_orders():
    response = client.get("/sales-orders")

    assert response.status_code == 200
    assert len(response.json()) == 3

def test_get_sales_order():
    response = client.get("/sales-orders/0001200350")

    assert response.status_code == 200
    assert response.json()["sales_order"] == "0001200350"


def test_sales_order_not_found():
    response = client.get("/sales-orders/9999999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Sales order 9999999999 not found"