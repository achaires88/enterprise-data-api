from fastapi.testclient import TestClient
from main import app
from settings import settings


client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Enterprise Data API is running",
        "status": "success",
    }

def test_get_sales_orders():
    response = client.get(
        "/sales-orders",
        headers={"X-API-Key": settings.api_key},
    )

    assert response.status_code == 200
    assert len(response.json()) == 3

def test_get_sales_order():
    response = client.get(
        "/sales-orders/0001200350",
        headers={"X-API-Key": settings.api_key},
    )

    assert response.status_code == 200
    assert response.json()["sales_order"] == "0001200350"

def test_sales_order_not_found():
    response = client.get(
        "/sales-orders/9999999999",
        headers={"X-API-Key": settings.api_key},
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Sales order 9999999999 not found"
    }


def test_filter_sales_orders():
    response = client.get(
        "/sales-orders/filter?min_quantity=25",
        headers={"X-API-Key": settings.api_key},
    )

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_sales_orders_invalid_quantity():
    response = client.get(
        "/sales-orders/filter?min_quantity=0",
        headers={"X-API-Key": settings.api_key},
    )

    assert response.status_code == 422

def test_filter_sales_orders_max_quantity():
    response = client.get(
        "/sales-orders/filter?min_quantity=1000001",
        headers={"X-API-Key": settings.api_key},
    )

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

def test_get_sales_orders_invalid_api_key():
    response = client.get(
        "/sales-orders",
        headers={"X-API-Key": "invalid-api-key"},
    )

    assert response.status_code == 401
    assert response.json() == {
        "detail": "Invalid or missing API Key"
    }

def test_get_sales_orders_missing_api_key():
    response = client.get("/sales-orders")

    assert response.status_code == 401
    assert response.json() == {
        "detail": "Invalid or missing API Key"
    }

def test_get_sales_orders_rate_limit():
    from rate_limiter import limiter

    limiter.reset()

    try:
        for _ in range(5):
            response = client.get(
                "/sales-orders",
                headers={"X-API-Key": settings.api_key},
            )
            assert response.status_code == 200

        response = client.get(
            "/sales-orders",
            headers={"X-API-Key": settings.api_key},
        )

        assert response.status_code == 429

    finally:
        limiter.reset()

def test_unexpected_error_returns_generic_500():
    from fastapi import Request

    async def trigger_error(request: Request):
        raise RuntimeError("Sensitive internal detail")

    app.add_api_route(
        "/test-unexpected-error",
        trigger_error,
        methods=["GET"],
    )

    test_client = TestClient(
        app,
        raise_server_exceptions=False,
    )

    try:
        response = test_client.get("/test-unexpected-error")
    finally:
        app.router.routes = [
            route
            for route in app.router.routes
            if getattr(route, "path", None) != "/test-unexpected-error"
        ]

    assert response.status_code == 500
    assert response.json() == {
        "detail": "Internal server error"
    }
    assert "Sensitive internal detail" not in response.text