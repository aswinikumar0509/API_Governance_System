from fastapi import FastAPI
from app.schemas import APIReviewRequest,APIReviewResponse
from app.graph import api_governance_graph

app = FastAPI(
    title = "Multi agent API Governance Agent"
)


@app.get("/")
def home():
    return {
        "message": " Multi-Agent API Governance Review Agent"
    }

@app.post("/review_api",response_model=APIReviewResponse)
def review_api(request:APIReviewRequest):
    result = api_governance_graph.invoke({
        "api_name": request.api_name,
        "endpoint": request.endpoint,
        "method": request.method,
        "description": request.description,
        "auth_type": request.auth_type,
        "avg_latency_ms": request.avg_latency_ms,
        "error_rate_percent": request.error_rate_percent,
        "monthly_requests": request.monthly_requests,
        "data_sensitivity": request.data_sensitivity,
        "has_rate_limit": request.has_rate_limit,
        "has_logging": request.has_logging
    })

    return {
        "api_name": result["api_name"],
        "api_review_result": result["api_review_result"],
        "kpi_result": result["kpi_result"],
        "compliance_result": result["compliance_result"],
        "governance_decision": result["governance_decision"],
        "final_report": result["final_report"]
    }
