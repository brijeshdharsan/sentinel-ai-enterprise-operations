import streamlit as st
import requests
import pandas as pd
st.markdown('<div id="ticket-operations"></div>', unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: #E5E7EB;
}

[data-testid="stSidebar"] {
    background: #111827;
}

[data-testid="stMetric"] {
    background: #151F32;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #263449;
}

[data-testid="stMetricValue"] {
    color: #60A5FA;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

.stButton > button {
    background: linear-gradient(90deg, #2563EB, #7C3AED);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 8px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    border: 1px solid #60A5FA;
    color: white;
}

input, textarea {
    background: #151F32 !important;
    color: white !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #263449;
    border-radius: 12px;
}

.ai-reply-card {
    background: linear-gradient(135deg, #172554, #1E293B);
    border: 1px solid #3B82F6;
    border-radius: 16px;
    padding: 22px;
    margin: 15px 0;
    color: #E2E8F0;
}

.ai-reply-card h3 {
    color: #60A5FA !important;
    margin-bottom: 12px;
}

.ai-reply-card p {
    color: #CBD5E1;
    line-height: 1.7;
}

.section-label {
    color: #60A5FA;
    font-weight: 700;
    letter-spacing: 1px;
    font-size: 12px;
    text-transform: uppercase;
}

/* Dashboard section spacing */
.stSubheader {
    color: #93C5FD !important;
    font-weight: 700;
    margin-top: 20px;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #151F32 !important;
    color: #F8FAFC !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
}

/* Select boxes */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #151F32;
    border: 1px solid #334155;
    border-radius: 10px;
}

/* Upload area */
[data-testid="stFileUploader"] {
    background: #151F32;
    border: 1px dashed #3B82F6;
    border-radius: 14px;
    padding: 15px;
}

/* Divider */
hr {
    border-color: #263449 !important;
}

</style>
""", unsafe_allow_html=True)

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Sentinel AI Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.markdown('<div id="ticket-operations"></div>', unsafe_allow_html=True)

st.markdown("""
<style>
[data-testid="stSidebar"] h1 {
    color: #60A5FA !important;
}

.sidebar-brand {
    padding: 18px 10px;
    margin-bottom: 20px;
    border-bottom: 1px solid #263449;
}

.sidebar-brand p {
    color: #94A3B8;
    font-size: 13px;
}

.hero-box {
    background: linear-gradient(120deg, #172554, #312E81);
    padding: 28px;
    border-radius: 16px;
    border: 1px solid #3730A3;
    margin-bottom: 25px;
}

.hero-box h1 {
    color: #FFFFFF !important;
    font-size: 30px;
}

.hero-box p {
    color: #CBD5E1;
    margin-bottom: 0;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.markdown('<div id="ticket-operations"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="sidebar-brand">
        <h1>🛡️ SENTINEL AI</h1>
        <p>Enterprise AI Operations</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Navigation")
    st.markdown('<div id="ticket-operations"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="line-height: 3;">
        <a href="#ticket-operations">📊 Ticket Operations</a><br>
        <a href="#ask-sentinel-ai">🤖 AI Assistant</a><br>
        <a href="#knowledge-base-management">📚 Knowledge Base</a><br>
        <a href="#ticket-management">🎫 Ticket Management</a><br>
        <a href="#ai-reply-management">✉️ AI Reply Management</a><br>
        <a href="#audit-logs">📋 Audit Logs</a>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.caption("AI-powered support platform")


st.markdown('<div id="ticket-operations"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="hero-box">
    <h1>🛡️ Sentinel AI</h1>
    <p>Intelligent Enterprise Support & Operations Platform</p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.subheader("Ticket Operations")

if st.button("Refresh Dashboard"):
    st.rerun()

try:
    response = requests.get(f"{API_URL}/tickets", timeout=10)
    response.raise_for_status()
    tickets = response.json()

    if isinstance(tickets, dict):
        tickets = tickets.get("tickets", [])

    if not isinstance(tickets, list):
        tickets = []

    total = len(tickets)
    open_count = sum(
        1 for t in tickets if t.get("status") == "Open"
    )
    critical_count = sum(
        1 for t in tickets if t.get("priority") == "Critical"
    )
    escalated_count = sum(
        1 for t in tickets if t.get("escalated") is True
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", total)
    col2.metric("Open Tickets", open_count)
    col3.metric("Critical Tickets", critical_count)
    col4.metric("Escalated Tickets", escalated_count)


    st.divider()
    st.subheader("📊 Support Analytics")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("#### Ticket Status Distribution")

        status_data = pd.DataFrame({
            "Status": ["Open", "In Progress", "Resolved"],
            "Tickets": [
                sum(1 for t in tickets if t.get("status") == "Open"),
                sum(1 for t in tickets if t.get("status") == "In Progress"),
                sum(1 for t in tickets if t.get("status") == "Resolved")
            ]
        })

        st.bar_chart(
            status_data.set_index("Status"),
            color="#3B82F6"
        )

    with chart_col2:
        st.markdown("#### Ticket Priority Distribution")

        priority_data = pd.DataFrame({
            "Priority": ["Low", "Medium", "High", "Critical"],
            "Tickets": [
                sum(1 for t in tickets if t.get("priority") == "Low"),
                sum(1 for t in tickets if t.get("priority") == "Medium"),
                sum(1 for t in tickets if t.get("priority") == "High"),
                sum(1 for t in tickets if t.get("priority") == "Critical")
            ]
        })

        st.bar_chart(
            priority_data.set_index("Priority"),
            color="#8B5CF6"
        )


    st.divider()
    st.subheader("All Support Tickets")

    if tickets:
        ticket_df = pd.DataFrame(tickets)

        display_columns = [
            "customer_name",
            "category",
            "priority",
            "status",
            "sentiment"
        ]

        available_columns = [
            col for col in display_columns
            if col in ticket_df.columns
        ]

        display_df = ticket_df[available_columns].rename(
            columns={
                "customer_name": "Customer",
                "category": "Category",
                "priority": "Priority",
                "status": "Status",
                "sentiment": "Sentiment"
            }
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=350
        )

    else:
        st.info("No tickets available yet.")

except requests.exceptions.RequestException:
    st.error("Cannot connect to Sentinel AI API. Please start the FastAPI server.")

st.divider()


st.markdown("""
<div class="ai-reply-card">
    <div class="section-label">AI-Powered Knowledge Assistant</div>
    <h3>🤖 Ask Sentinel AI</h3>
    <p>Get intelligent answers from your organization's knowledge base.</p>
</div>
""", unsafe_allow_html=True)

question = st.text_input(
    "Ask a question about company policies:"
)

if st.button("Ask AI"):

    if question.strip():

        try:
            response = requests.post(
                f"{API_URL}/knowledge/ask",
                json={"question": question},
                timeout=60
            )

            response.raise_for_status()

            answer = response.json()["answer"]

            st.success(answer)

        except requests.exceptions.RequestException:
            st.error("Unable to get an AI response.")

    else:
        st.warning("Please enter a question.")

st.divider()


st.markdown("""
<div class="ai-reply-card">
    <div class="section-label">Enterprise Knowledge Intelligence</div>
    <h3>📚 Knowledge Base Management</h3>
    <p>Upload company documents and empower Sentinel AI with
    organization-specific knowledge using Retrieval-Augmented Generation.</p>
</div>
""", unsafe_allow_html=True)


uploaded_file = st.file_uploader(
    "Upload Company Document",
    type=["txt", "pdf"]
)

if st.button("Upload & Index Document"):

    if uploaded_file is None:
        st.warning("Please select a PDF or TXT file.")

    else:
        try:
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type
                )
            }

            response = requests.post(
                f"{API_URL}/knowledge/upload",
                files=files,
                timeout=60
            )

            if response.status_code == 200:
                st.success(response.json()["message"])
            else:
                st.error(response.text)

        except requests.exceptions.RequestException:
            st.error("Unable to upload document.")


st.divider()

st.header("🎫 Ticket Management")

try:
    response = requests.get(f"{API_URL}/tickets", timeout=10)
    response.raise_for_status()
    ticket_list = response.json()

    if isinstance(ticket_list, dict):
        ticket_list = ticket_list.get("tickets", [])

    if ticket_list:
        st.subheader("Manage Individual Tickets")

        ticket_options = {
            f"{t.get('customer_name', 'Customer')} | "
            f"{t.get('priority', 'N/A')} | "
            f"{t.get('ticket_id', '')}": t
            for t in ticket_list
        }

        selected_label = st.selectbox(
            "Select a ticket",
            list(ticket_options.keys())
        )

        selected_ticket = ticket_options[selected_label]

        st.write("**Customer:**", selected_ticket.get("customer_name"))
        st.write("**Email:**", selected_ticket.get("customer_email"))
        st.write("**Description:**", selected_ticket.get("description"))
        st.write("**Priority:**", selected_ticket.get("priority"))
        st.write("**Category:**", selected_ticket.get("category"))
        st.write("**Current Status:**", selected_ticket.get("status"))

        new_status = st.selectbox(
            "Update Ticket Status",
            ["Open", "In Progress", "Resolved"],
            index=["Open", "In Progress", "Resolved"].index(
                selected_ticket.get("status", "Open")
            )
        )

        if st.button("Update Ticket Status"):
            update_response = requests.patch(
                f"{API_URL}/tickets/{selected_ticket['ticket_id']}/status",
                params={"status": new_status},
                timeout=15
            )

            if update_response.ok:
                st.success("Ticket status updated successfully!")
                st.rerun()
            else:
                st.error(update_response.text)

    else:
        st.info("No tickets available.")

except requests.exceptions.RequestException as e:
    st.error(f"Unable to load tickets: {e}")

st.divider()

st.divider()
st.markdown("""
<div class="ai-reply-card">
    <div class="section-label">Intelligent Customer Communication</div>
    <h3>🤖 AI Reply Management</h3>
    <p>Generate, review, approve and send AI-powered customer responses.</p>
</div>
""", unsafe_allow_html=True)

try:
    response = requests.get(f"{API_URL}/tickets", timeout=10)
    response.raise_for_status()
    tickets = response.json()

    if isinstance(tickets, dict):
        tickets = tickets.get("tickets", [])

    if tickets:
        ticket_options = {
            f"{t.get('customer_name')} | {t.get('ticket_id')}": t
            for t in tickets
        }

        selected = st.selectbox(
            "Select Ticket for AI Reply",
            list(ticket_options.keys()),
            key="ai_reply_ticket"
        )

        ticket = ticket_options[selected]
        ticket_id = ticket["ticket_id"]

        approval = ticket.get(
            "reply_approval_status", "Not Generated"
        )

        if st.button("Generate AI Reply"):
            result = requests.post(
                f"{API_URL}/tickets/{ticket_id}/generate-reply",
                timeout=60
            )

            if result.ok:
                st.success("AI reply generated successfully!")
                st.rerun()
            else:
                st.error(result.text)

        if ticket.get("ai_reply"):
            st.subheader("Generated Customer Reply")
            st.write(ticket["ai_reply"])
            st.write("Approval Status:", approval)

            if approval == "Pending Approval":
                col1, col2 = st.columns(2)

                with col1:
                    if st.button("Approve Reply"):
                        result = requests.patch(
                            f"{API_URL}/tickets/{ticket_id}/approve-reply",
                            timeout=15
                        )

                        if result.ok:
                            st.success("Reply approved!")
                            st.rerun()
                        else:
                            st.error(result.text)

                with col2:
                    if st.button("Reject Reply"):
                        result = requests.patch(
                            f"{API_URL}/tickets/{ticket_id}/reject-reply",
                            timeout=15
                        )

                        if result.ok:
                            st.warning("Reply rejected!")
                            st.rerun()
                        else:
                            st.error(result.text)

            elif approval == "Approved":
                st.success("This reply has been approved.")

                if st.button("Send Approved Reply via Email"):
                    result = requests.post(
                        f"{API_URL}/tickets/{ticket_id}/send-email",
                        timeout=30
                    )

                    if result.ok:
                        st.success("Customer email sent successfully!")
                        st.rerun()
                    else:
                        st.error(result.text)

            elif approval == "Sent":
                st.success("Customer email has already been sent.")

            elif approval == "Rejected":
                st.warning("This reply has been rejected.")

        else:
            st.info("No AI reply generated yet. Click Generate AI Reply.")

    else:
        st.info("No tickets available.")

except requests.exceptions.RequestException as e:
    st.error(f"Unable to load AI Reply Management: {e}")



st.divider()
st.header("📋 Audit Logs")

try:
    response = requests.get(
        f"{API_URL}/audit-logs",
        timeout=10
    )
    response.raise_for_status()

    audit_data = response.json()
    logs = audit_data.get("logs", [])

    if logs:
        col1, col2 = st.columns(2)

        col1.metric(
            "Total Activities",
            audit_data.get("total_logs", len(logs))
        )

        unique_actions = len(set(
            log.get("action") for log in logs
        ))

        col2.metric("Unique Actions", unique_actions)

        st.subheader("Activity History")

        actions = ["All"] + sorted(set(
            log.get("action", "Unknown") for log in logs
        ))

        selected_action = st.selectbox(
            "Filter by Action",
            actions,
            key="audit_action_filter"
        )

        search_ticket = st.text_input(
            "Search by Ticket ID",
            key="audit_ticket_search"
        )

        filtered_logs = logs

        if selected_action != "All":
            filtered_logs = [
                log for log in filtered_logs
                if log.get("action") == selected_action
            ]

        if search_ticket.strip():
            filtered_logs = [
                log for log in filtered_logs
                if search_ticket.lower() in
                log.get("ticket_id", "").lower()
            ]
        if filtered_logs:
            audit_df = pd.DataFrame(filtered_logs)
            audit_df = audit_df.reset_index(drop=True)
            audit_df.index = audit_df.index + 1
            audit_df.index.name = "S.No"

            st.dataframe(
                audit_df,
                use_container_width=True,
                height=350
            )
        else:
            st.info("No matching audit logs found.")

    else:
        st.info("No audit activities available yet.")

except requests.exceptions.RequestException as e:
    st.error(f"Unable to load Audit Logs: {e}")





                   