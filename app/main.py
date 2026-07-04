from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI(
    title="Alawadi API Example",
    description="A minimal FastAPI service for alawadi.cloud deployment.",
    version="1.0.0",
)


class HealthResponse(BaseModel):
    status: str


class SumResponse(BaseModel):
    a: float
    b: float
    result: float


class EchoRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=500)


class EchoResponse(BaseModel):
    message: str
    length: int


@app.get("/healthz", response_model=HealthResponse, tags=["health"])
def healthz() -> HealthResponse:
    """Platform health probe used by alawadi.cloud."""
    return HealthResponse(status="ok")


@app.get("/api/sum", response_model=SumResponse, tags=["demo"])
def sum_numbers(
    a: float = Query(..., description="First number"),
    b: float = Query(..., description="Second number"),
) -> SumResponse:
    """Simple operation to verify the API is working."""
    return SumResponse(a=a, b=b, result=a + b)


@app.post("/api/echo", response_model=EchoResponse, tags=["demo"])
def echo(payload: EchoRequest) -> EchoResponse:
    """Echo a message back with its length."""
    return EchoResponse(message=payload.message, length=len(payload.message))
