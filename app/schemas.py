from pydantic import BaseModel
from typing import Optional

class APIReviewRequest(BaseModel):
    api_name:str
    endpoint:str
    method:str
    description:str
    auth_type: str
    avg_latency_ms:float
    error_rate_percent:float
    monthly_requests:int
    data_sensitivity:str
    has_rate_limit:bool
    has_logging:bool


class APIReviewResponse(BaseModel):
    api_name:str
    api_review_result:str
    kpi_result:str
    compliance_result:str
    governance_decision:str
    final_report:str
    