
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from settings import settings
from exceptions import SalesOrderNotFoundError
from starlette.responses import JSONResponse
import logging
from logging_config import setup_logging
import time
import uuid
from security import get_api_key
from fastapi import Depends
from rate_limiter import limiter
from fastapi import Request
from llm.router import router as llm_router


class SalesOrder(BaseModel):
    sales_order: str = Field(min_length=10, max_length=10)
    customer: str = Field(min_length=1, max_length=100)
    material: str = Field(min_length=1, max_length=20)
    quantity: int = Field(ge=1)
    status: str = Field(min_length=1, max_length=30)

setup_logging()

logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.app_name,
    description="API for enterprise data and supply chain operations",
    version="1.0.0",
)

app.include_router(llm_router)

app.state.limiter = limiter

from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler,
)

logger.info("Enterprise Data API initialized")

@app.middleware("http")
async def request_tracking_middleware(request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    logger.info(
        "Request completed | request_id=%s | method=%s | path=%s | status_code=%s | duration=%.4fs",
        request_id,
        request.method,
        request.url.path,
        response.status_code,
        process_time,
    )

    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = str(process_time)

    return response




@app.exception_handler(SalesOrderNotFoundError)
async def sales_order_not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"detail": exc.message},
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    logger.exception(
        "Unexpected error | method=%s | path=%s",
        request.method,
        request.url.path,
    )

    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )

sales_orders = [
    {
        "sales_order": "0001200350",
        "customer": "Customer A",
        "material": "DG-1001",
        "quantity": 25,
        "status": "Delivered",
    },
    {
        "sales_order": "0001200351",
        "customer": "Customer B",
        "material": "HB-2002",
        "quantity": 10,
        "status": "Open",
    },
    {
        "sales_order": "0001200352",
        "customer": "Customer C",
        "material": "JB-3003",
        "quantity": 50,
        "status": "In Process",
    },
]


@app.get("/")
def root():
    return {
        "message": "Enterprise Data API is running",
        "status": "success",
    }


@app.get(
    "/sales-orders",
    response_model=list[SalesOrder],
    summary="Get all sales orders",
    description="Retrieve all sales orders from the enterprise data API.",
    responses={
        401: {"description": "Invalid or missing API Key"},
        429: {"description": "Rate limit exceeded"},
    },
)
@limiter.limit("5/minute")
def get_sales_orders(
    request: Request,
    api_key: str = Depends(get_api_key),
):
    logger.info("Retrieving all sales orders")
    return sales_orders


# IMPORTANT: This route must be before /sales-orders/{sales_order}
@app.get(
    "/sales-orders/filter",
    response_model=list[SalesOrder],
    summary="Filter sales orders by minimum quantity",
    description=(
        "Retrieve sales orders whose quantity is greater than "
        "or equal to the specified minimum quantity."
    ),
    responses={
        401: {"description": "Invalid or missing API Key"},
    },
)
def filter_sales_orders(
    min_quantity: int = Query(10, ge=1, le=1000000),
    api_key: str = Depends(get_api_key),
):
    logger.info("Filtering sales orders with min_quantity=%s", min_quantity)

    filtered_orders = [
        order
        for order in sales_orders
        if order["quantity"] >= min_quantity
    ]

    return filtered_orders


@app.get(
    "/sales-orders/{sales_order}",
    response_model=SalesOrder,
    responses={404: {"description": "Sales order not found"}},
)

def get_sales_order(
    sales_order: str,
    api_key: str = Depends(get_api_key),
):
    logger.info("Retrieving sales order: %s", sales_order)

    for order in sales_orders:
        if order["sales_order"] == sales_order:
            return order

    logger.warning("Sales order not found: %s", sales_order)
    raise SalesOrderNotFoundError(sales_order)
