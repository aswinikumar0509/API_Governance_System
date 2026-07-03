from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from app.config import load_dotenv

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

class GovernanceState(TypedDict):
    api_name: str
    endpoint: str
    method: str
    description: str
    auth_type: str
    avg_latency_ms: float
    error_rate_percent: float
    monthly_requests: int
    data_sensitivity: str
    has_rate_limit: bool
    has_logging: bool

    api_review_result: str
    kpi_result: str
    compliance_result: str
    governance_decision: str
    final_report: str



### Agent - > API Review Agent

def api_review_agent(state:GovernanceState):
    prompt = f"""
    You are an API Review Agent.

    Review this API design.

    API Name: {state["api_name"]}
    Endpoint: {state["endpoint"]}
    Method: {state["method"]}
    Description: {state["description"]}
    Authentication: {state["auth_type"]}

    Check:
    - REST naming quality
    - HTTP method correctness
    - authentication strength
    - API design clarity
    - enterprise readiness

    Return a short review with status:
    Approved, Needs Improvement, or Rejected.

    """
    response = llm.invoke(prompt)
    return {
        "api_review_result":response.content
    }

### Agent2 --> KPI Agent

def kpi_agent(state:GovernanceState):
    prompt = f"""
    You are an API KPI Agent.

    Evaluate API performance KPIs.

    API Name: {state["api_name"]}
    Average Latency: {state["avg_latency_ms"]} ms
    Error Rate: {state["error_rate_percent"]} %
    Monthly Requests: {state["monthly_requests"]}

    Rules:
    - Latency below 500ms is good
    - Error rate below 2% is good
    - Monthly requests above 1000 means API has business usage

    Return KPI health as:
    Healthy, Warning, or Critical.

    Also explain briefly.
    """

    response = llm.invoke(prompt)

    return {
        "kpi_result":response.content
    }

### Agent3 - > Compliance Agent

def compliance_agent(state:GovernanceState):
    prompt = f"""
    You are an API Compliance Agent.

    Review API compliance.

    API Name: {state["api_name"]}
    Data Sensitivity: {state["data_sensitivity"]}
    Authentication: {state["auth_type"]}
    Rate Limit Enabled: {state["has_rate_limit"]}
    Logging Enabled: {state["has_logging"]}

    Compliance rules:
    - Sensitive or PII data must not use 'None' authentication
    - Sensitive data should have logging enabled
    - Public APIs should have rate limiting
    - APIs should be auditable

    Return compliance status:
    Compliant, Partially Compliant, or Non-Compliant.

    Explain briefly.
    """

    response = llm.invoke(prompt)
    return {
        "compliance_result":response.content
    }


### Agent4 -> Governance Decision Agent

def governance_decision_agent(state:GovernanceState):
    prompt = f"""
    You are an API Governance Decision Agent.
    Make final decision using all agent outputs.

    API Review Result:
    {state["api_review_result"]}

    KPI Result:
    {state["kpi_result"]}

    Compliance Result:
    {state["compliance_result"]}

    Decision rules:
    - If compliance is Non-Compliant, decision should be Rejected
    - If KPI is Critical, decision should be Manual Review
    - If API Review says Rejected, decision should be Rejected
    - If all are good, decision should be Approved
    - Otherwise decision should be Needs Improvement

    Return only one decision:
    Approved
    Needs Improvement
    Manual Review
    Rejected
    """

    response = llm.invoke(prompt)
    return {
        "governance_decision":response.content
    }

### Final report agent

def final_report_agent(state:GovernanceState):
    prompt = f"""
    Create a professional API governance review report.

    API Name: {state["api_name"]}
    Endpoint: {state["endpoint"]}
    Method: {state["method"]}

    API Review:
    {state["api_review_result"]}

    KPI Review:
    {state["kpi_result"]}

    Compliance Review:
    {state["compliance_result"]}

    Final Governance Decision:
    {state["governance_decision"]}

    Keep report clear and concise.
    """
       
    response = llm.invoke(prompt)
    return {
        "final_report":response.content
    }

### Building the langgraph orchestration

graph = StateGraph(GovernanceState)
graph.add_node("api_review_agent", api_review_agent)
graph.add_node("kpi_agent",kpi_agent)
graph.add_node("compliance_agent",compliance_agent)
graph.add_node("governance_decision_agent",governance_decision_agent)
graph.add_node("final_report_agent",final_report_agent)

graph.set_entry_point("api_review_agent")

graph.add_edge("api_review_agent","kpi_agent")
graph.add_edge("kpi_agent","compliance_agent")
graph.add_edge("compliance_agent","governance_decision_agent")
graph.add_edge("governance_decision_agent","final_report_agent")
graph.add_edge("final_report_agent",END)

api_governance_graph = graph.compile()
