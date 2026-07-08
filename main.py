from fastapi import FastAPI
from app.schemas import QueryRequest
from app.anomaly import detect_all_anomalies
from app.query_service import process_query
from app.anomaly import get_anomaly_summary
from app.analytics import (
    get_total_tickets,
    get_open_tickets,
    get_resolved_tickets,
)

app = FastAPI(
    title="AI Support Analytics API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Support Analytics API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/query")
def query(request: QueryRequest):
    return process_query(request.question)


@app.get("/anomalies")
def anomalies():
    return get_anomaly_summary()

@app.get("/summary")
def summary():

    total = get_total_tickets()["total_tickets"]
    open_tickets = get_open_tickets()["open_tickets"]
    resolved_tickets = get_resolved_tickets()["resolved_tickets"]

    return {
        "total_tickets": total,
        "open_tickets": open_tickets,
        "resolved_tickets": resolved_tickets
    }
@app.get("/anomalies/report")
def anomaly_report():
    return detect_all_anomalies()