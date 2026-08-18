from datetime import datetime
import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Cấu hình trang
st.set_page_config(
    page_title="Pham Duy Lan | Operations Portfolio",
    page_icon="📊",
    layout="wide",
)

# 2. Header & Bio ngắn gọn
col_img, col_text = st.columns([1, 3])
with col_text:
    st.title("PHAM DUY LAN")
    st.subheader(
        "Data-driven Operations Executive | Key Account Specialist | SME"
    )
    st.write(
        "📍 Ho Chi Minh, Vietnam | ✉️ duylan66@gmail.com | 🎓 FPT Jetking & British Council (IELTS 6.0)"
    )
    st.markdown(
        """
    Data-driven Operations Executive & SME with 5+ years of experience in operational quality assurance, 
    client liaison, and performance analytics. Skilled in Root Cause Analysis (RCA), workflow optimization, 
    and SLA tracking using Advanced Excel, SQL, and Python.
    """
    )

st.divider()

# 3. Sidebar điều hướng
st.sidebar.title("📌 Portfolio Navigation")
selection = st.sidebar.radio(
    "Go to",
    ["Overview", "Project 1: SLA Analytics", "Project 2: RCA & Escalation"],
)

# 4. TAB OVERVIEW (Kỹ năng & Kinh nghiệm)
if selection == "Overview":
    st.header("🛠️ Core Competencies & Skills")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Key Account & Ops")
        st.write("• Primary Client Contact")
        st.write("• Escalation Handling")
        st.write("• Cross-Functional Collaboration")
    with col2:
        st.subheader("Data & Analytics")
        st.write("• SQL (Querying & Extraction)")
        st.write("• Advanced Excel & Power BI")
        st.write("• Trend Analysis & RCA")
    with col3:
        st.subheader("Platforms & Tech")
        st.write("• Salesforce, Zendesk, Jira")
        st.write("• Python Automation")
        st.write("• System Administration")

    st.divider()
    st.header("🏆 Work History Highlights")
    st.markdown(
        "**Subject Matter Expert (SME) @ Concentrix** *(Nov 2023 - Dec 2024)*"
    )
    st.write(
        "- Managed high-severity issue escalations to maintain SLA stability across high-volume workflows."
    )
    st.write(
        "- Designed operational reporting using SQL & Excel to visually track SLA performance and resource allocation."
    )

# 5. TAB PROJECT 1: Dashboard SLA Interactive (Trình diễn kỹ năng Data)
elif selection == "Project 1: SLA Analytics":
    st.header("📊 Interactive SLA & Volume Tracking Dashboard")
    st.caption(
        "Case Study: Operational Performance Monitoring for Enterprise Clients (Abbott Account)"
    )

    # Giả lập dữ liệu SLA 7 ngày bằng Python
    data = {
        "Date": [
            "2026-08-10",
            "2026-08-11",
            "2026-08-12",
            "2026-08-13",
            "2026-08-14",
            "2026-08-15",
            "2026-08-16",
        ],
        "Total Tickets": [1200, 1350, 1100, 1450, 1600, 950, 800],
        "SLA Met (%)": [98.5, 97.2, 99.0, 94.5, 96.8, 99.5, 99.8],
        "Escalations": [5, 8, 2, 14, 9, 1, 0],
    }
    df = pd.DataFrame(data)

    # Thống kê nhanh (KPI Cards)
    m1, m2, m3 = st.columns(3)
    m1.metric(label="Average SLA Met", value="97.9%", delta="1.2%")
    m2.metric(label="Total Volume", value="8,450 Tickets")
    m3.metric(label="Total Escalations", value="39 Cases", delta="-5")

    st.subheader("Operational SLA Trend (7-Day Performance)")
    fig = px.line(
        df,
        x="Date",
        y="SLA Met (%)",
        title="SLA Performance vs Target (95%)",
        markers=True,
    )
    fig.add_hline(
        y=95,
        line_dash="dot",
        annotation_text="Target SLA (95%)",
        line_color="red",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Raw Data Query (SQL Output)")
    st.dataframe(df)

# 6. TAB PROJECT 2: Quy trình xử lý Escalation
elif selection == "Project 2: RCA & Escalation":
    st.header("🔍 Root Cause Analysis (RCA) & Escalation Framework")
    st.markdown(
        """
    ### Problem Statement
    On Aug 13, SLA dropped to **94.5%** due to an unexpected volume spike in healthcare device parameter queries.
    
    ### Action Taken (SME Response)
    1. **Data Deep-Dive (SQL):** Extracted ticket logs to isolate root causes -> Found 40% spike in authentication errors.
    2. **Resource Re-allocation:** Shifted headcount from lower-priority queues to high-severity escalations in real time.
    3. **De-escalation Flow:** Created an updated SOP for tier-1 agents to resolve parameter issues without escalating.
    
    ### Result
    SLA recovered to **96.8%** within 24 hours and stabilized above **99%** over the weekend.
    """
    )