import streamlit as st
from app.graph import api_governance_graph

st.set_page_config(
    page_title="API Governance Agent",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ API Governance Agent")

with st.form("governance_form"):

    api_name = st.text_input(
        "API Name",
        "Customer Profile API"
    )

    endpoint = st.text_input(
        "Endpoint",
        "/api/v1/customers/profile"
    )

    method = st.selectbox(
        "HTTP Method",
        ["GET", "POST", "PUT", "PATCH", "DELETE"]
    )

    description = st.text_area(
        "API Description",
        "Returns customer profile information"
    )

    auth_type = st.selectbox(
        "Authentication Type",
        ["OAuth2", "JWT", "API Key", "Basic Auth", "None"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        avg_latency_ms = st.number_input(
            "Average Latency (ms)",
            min_value=0.0,
            value=320.0
        )

    with col2:
        error_rate_percent = st.number_input(
            "Error Rate %",
            min_value=0.0,
            value=1.2
        )

    with col3:
        monthly_requests = st.number_input(
            "Monthly Requests",
            min_value=0,
            value=25000
        )

    data_sensitivity = st.selectbox(
        "Data Sensitivity",
        ["Public", "Internal", "PII", "Sensitive"]
    )

    has_rate_limit = st.checkbox(
        "Rate Limit Enabled",
        value=True
    )

    has_logging = st.checkbox(
        "Logging Enabled",
        value=True
    )

    submitted = st.form_submit_button(
        "Run Governance Review"
    )

if submitted:

    input_data = {
        "api_name": api_name,
        "endpoint": endpoint,
        "method": method,
        "description": description,
        "auth_type": auth_type,
        "avg_latency_ms": avg_latency_ms,
        "error_rate_percent": error_rate_percent,
        "monthly_requests": monthly_requests,
        "data_sensitivity": data_sensitivity,
        "has_rate_limit": has_rate_limit,
        "has_logging": has_logging
    }

    with st.spinner("Running Multi-Agent Governance Workflow..."):

        result = api_governance_graph.invoke(input_data)

    st.success("Governance Review Completed")

    st.metric(
        "Governance Decision",
        result["governance_decision"]
    )

    st.subheader("API Review Agent")
    st.write(result["api_review_result"])

    st.subheader("KPI Agent")
    st.write(result["kpi_result"])

    st.subheader("Compliance Agent")
    st.write(result["compliance_result"])

    st.subheader("Final Governance Report")
    st.write(result["final_report"])