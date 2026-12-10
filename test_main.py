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
    assert response.json() == {
        "detail": "Sales order 9999999999 not found"
    }


def test_filter_sales_orders():
    response = client.get("/sales-orders/filter?min_quantity=25")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_sales_orders_invalid_quantity():
    response = client.get("/sales-orders/filter?min_quantity=0")

    assert response.status_code == 422

def test_filter_sales_orders_max_quantity():
    response = client.get("/sales-orders/filter?min_quantity=1000001")

    assert response.status_code == 422

def test_request_tracking_headers():
    response = client.get("/")

    assert response.status_code == 200
    assert "X-Request-ID" in response.headers
    assert "X-Process-Time" in response.headers


def test_request_tracking_process_time_is_numeric():
    response = client.get("/")

    process_time = response.headers["X-Process-Time"]

    assert float(process_time) >= 0