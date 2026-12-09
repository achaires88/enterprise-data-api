# Enterprise Data API

A REST API built with Python, FastAPI, and Pydantic to expose enterprise sales order data.

## Features

- Retrieve API status.
- Retrieve all sales orders.
- Retrieve a sales order by its ID.
- Validate responses using Pydantic.
- Handle missing sales orders with HTTP 404.
- Automated testing with Pytest and HTTPX.
- Interactive API documentation with Swagger UI.

## Tech Stack

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX

## Installation

Clone the repository and navigate to the project directory.

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Run the API

```powershell
python -m uvicorn main:app --reload
```

API URL:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs

## Run Tests

```powershell
python -m pytest -v
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health status |
| GET | `/sales-orders` | Retrieve all sales orders |
| GET | `/sales-orders/{sales_order}` | Retrieve a sales order by ID |

## Project Status

Initial version completed. Further improvements will include request validation, database integration, and production deployment.