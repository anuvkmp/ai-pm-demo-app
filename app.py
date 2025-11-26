import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import json

# Configuration for different industry themes
INDUSTRY_THEMES = {
    "Healthcare": {
        "primary_color": "#2E7D32",
        "bg_color": "#E8F5E9",
        "input_label": "Patient Symptoms/Medical Records",
        "risk_label": "Patient Risk Score",
        "workflow_title": "Patient Triage Workflow",
        "sample_docs": [
            "Chest pain is a common symptom requiring immediate assessment",
            "Diabetes management requires regular monitoring and medication",
            "Hypertension guidelines recommend lifestyle modifications first"
        ]
    },
    "Fintech": {
        "primary_color": "#1976D2",
        "bg_color": "#E3F2FD",
        "input_label": "Transaction Details",
        "risk_label": "Fraud Risk Score",
        "workflow_title": "Transaction Review Workflow",
        "sample_docs": [
            "Large international wire transfers require enhanced due diligence",
            "Multiple small transactions from same IP may indicate structuring",
            "KYC verification must be completed within 48 hours"
        ]
    },
    "Logistics": {
        "primary_color": "#F57C00",
        "bg_color": "#FFF3E0",
        "input_label": "Package/Shipment Info",
        "risk_label": "Delay Risk Score",
        "workflow_title": "Shipment Management Workflow",
        "sample_docs": [
            "Weather delays are most common during winter months",
            "Urban delivery routes typically have 85% on-time rate",
            "International customs can add 2-5 days processing time"
        ]
    }
}

# Page config
st.set_page_config(
    page_title="AI PM Demo App",
    page_icon="🤖",
    layout="wide"
)

# Sidebar for industry selection
st.sidebar.title("🎯 Industry Selector")
industry = st.sidebar.selectbox(
    "Choose Target Industry",
    list(INDUSTRY_THEMES.keys()),
    help="Switch between different industry configurations"
)

theme = INDUSTRY_THEMES[industry]

# Custom CSS based on selected industry
st.markdown(f"""
<style>
    .stApp {{
        background-color: {theme['bg_color']};
    }}
    .main-header {{
        color: {theme['primary_color']};
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }}
    .section-header {{
        color: {theme['primary_color']};
        font-size: 1.5rem;
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }}
    .metric-card {{
        background-color: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid {theme['primary_color']};
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }}
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown(f'<div class="main-header">🤖 AI PM Demo: {industry}</div>', unsafe_allow_html=True)
st.markdown(f"**Industry-Tailored AI Solution** | Customized for {industry} Applications")

st.divider()

# ===== SECTION 1: RAG (Retrieval-Augmented Generation) =====
st.markdown(f'<div class="section-header">📚 RAG: Knowledge Retrieval</div>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.write(f"Query our {industry}-specific knowledge base")
    rag_query = st.text_area(
        f"Ask a question about {industry.lower()}",
        placeholder=f"e.g., What are the key regulations in {industry.lower()}?",
        height=100
    )
    
    if st.button("🔍 Search Knowledge Base", use_container_width=True):
        if rag_query:
            with st.spinner("Searching documents..."):
                # Simulate RAG retrieval
                relevant_docs = theme['sample_docs']
                
                st.success("✅ Found relevant information")
                
                # Display retrieved documents
                st.write("**Retrieved Documents:**")
                for i, doc in enumerate(relevant_docs, 1):
                    st.info(f"{i}. {doc}")
                
                # Simulate LLM-generated answer
                st.write("**Generated Answer:**")
                answer = f"Based on {industry.lower()} best practices, {rag_query.lower()} requires careful consideration of multiple factors including compliance, operational efficiency, and risk management."
                st.write(answer)
        else:
            st.warning("Please enter a question")

with col2:
    st.metric(
        "Knowledge Base",
        f"{len(theme['sample_docs'])} docs",
        "Active"
    )
    st.write("**Available Categories:**")
    st.write("- Compliance")
    st.write("- Operations")
    st.write("- Risk Management")

st.divider()

# ===== SECTION 2: Classification/Risk Scoring =====
st.markdown(f'<div class="section-header">⚠️ {theme["risk_label"]} Model</div>', unsafe_allow_html=True)

col1, col2 = st.columns([3, 2])

with col1:
    st.write(f"Analyze {theme['input_label'].lower()} to assess risk")
    
    # Input form
    user_input = st.text_input(
        theme['input_label'],
        placeholder=f"Enter {theme['input_label'].lower()}..."
    )
    
    # Additional features for risk scoring
    if industry == "Healthcare":
        age = st.slider("Patient Age", 0, 120, 50)
        severity = st.selectbox("Symptom Severity", ["Mild", "Moderate", "Severe"])
    elif industry == "Fintech":
        amount = st.number_input("Transaction Amount ($)", 0, 1000000, 1000)
        location = st.selectbox("Location", ["Domestic", "International"])
    elif industry == "Logistics":
        distance = st.slider("Distance (miles)", 0, 5000, 500)
        weather = st.selectbox("Weather Condition", ["Clear", "Rain", "Snow"])
    
    if st.button(f"🎯 Calculate {theme['risk_label']}", use_container_width=True):
        if user_input:
            with st.spinner("Analyzing..."):
                # Simulate risk scoring
                base_score = np.random.randint(20, 80)
                
                # Adjust based on industry-specific factors
                if industry == "Healthcare" and severity == "Severe":
                    base_score += 15
                elif industry == "Fintech" and amount > 50000:
                    base_score += 20
                elif industry == "Logistics" and weather in ["Rain", "Snow"]:
                    base_score += 10
                
                risk_score = min(base_score, 100)
                
                # Determine risk level
                if risk_score < 30:
                    risk_level = "Low"
                    color = "green"
                elif risk_score < 70:
                    risk_level = "Medium"
                    color = "orange"
                else:
                    risk_level = "High"
                    color = "red"
                
                st.markdown(f"### Risk Score: {risk_score}/100")
                st.progress(risk_score / 100)
                
                if color == "green":
                    st.success(f"Risk Level: {risk_level}")
                elif color == "orange":
                    st.warning(f"Risk Level: {risk_level}")
                else:
                    st.error(f"Risk Level: {risk_level}")
                
                # Recommendations
                st.write("**Recommended Actions:**")
                if risk_level == "High":
                    st.write("- 🚨 Immediate review required")
                    st.write("- 📞 Escalate to senior team")
                    st.write("- 📝 Document all findings")
                elif risk_level == "Medium":
                    st.write("- ⚠️ Schedule review within 24 hours")
                    st.write("- 📊 Monitor closely")
                else:
                    st.write("- ✅ Proceed with standard process")
        else:
            st.warning("Please enter input data")

with col2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.write("**Model Performance**")
    st.metric("Accuracy", "94.3%", "+2.1%")
    st.metric("Predictions Today", "1,247", "+156")
    st.metric("Avg Processing Time", "1.2s", "-0.3s")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# ===== SECTION 3: Workflow UI =====
st.markdown(f'<div class="section-header">⚙️ {theme["workflow_title"]}</div>', unsafe_allow_html=True)

st.write(f"Streamlined workflow for {industry.lower()} operations")

tab1, tab2, tab3 = st.tabs(["📝 Data Entry", "📊 Review", "✅ Approve"])

with tab1:
    with st.form("workflow_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            case_id = st.text_input("Case/Reference ID", value=f"{industry[:3].upper()}-{datetime.now().strftime('%Y%m%d-%H%M')}")
            priority = st.selectbox("Priority", ["Low", "Medium", "High", "Critical"])
        
        with col2:
            assigned_to = st.text_input("Assigned To", "AI System")
            due_date = st.date_input("Due Date")
        
        details = st.text_area(
            "Case Details",
            placeholder=f"Enter detailed information about this {industry.lower()} case...",
            height=150
        )
        
        submitted = st.form_submit_button("Submit to Workflow", use_container_width=True)
        
        if submitted:
            st.success(f"✅ Case {case_id} submitted successfully!")
            st.balloons()

with tab2:
    st.write("**Cases Pending Review:**")
    
    # Sample data
    review_data = pd.DataFrame({
        "Case ID": [f"{industry[:3].upper()}-{i:04d}" for i in range(1, 6)],
        "Priority": np.random.choice(["Low", "Medium", "High"], 5),
        "Risk Score": np.random.randint(20, 95, 5),
        "Status": ["Pending"] * 5,
        "Created": pd.date_range(end=datetime.now(), periods=5)
    })
    
    st.dataframe(
        review_data,
        use_container_width=True,
        hide_index=True
    )

with tab3:
    st.write("**Approval Dashboard:**")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Pending Approval", "12")
    with col2:
        st.metric("Approved Today", "48", "+8")
    with col3:
        st.metric("Rejected", "3", "-2")
    with col4:
        st.metric("Auto-Approved", "156", "+12")
    
    st.write("---")
    st.write("**Recent Approvals:**")
    approval_data = pd.DataFrame({
        "Case ID": [f"{industry[:3].upper()}-{i:04d}" for i in range(100, 105)],
        "Approved By": ["AI System", "Manager A", "AI System", "Manager B", "AI System"],
        "Timestamp": pd.date_range(end=datetime.now(), periods=5)
    })
    st.dataframe(approval_data, use_container_width=True, hide_index=True)

st.divider()

# Footer with portfolio info
st.markdown("---")
col1, col2, col3 = st.columns(3)

with col1:
    st.write("**🎯 Built for AI PM Recruiting**")
    st.write(f"Industry: {industry}")

with col2:
    st.write("**🛠️ Tech Stack**")
    st.write("Streamlit • LangChain • RAG • ML")

with col3:
    st.write("**📊 Customizable**")
    st.write("Easily adapt theme and logic")

st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Built by [Your Name] for {industry} AI Solutions")
