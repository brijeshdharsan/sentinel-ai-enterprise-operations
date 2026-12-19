# Sentinel AI – Enterprise AI Operations Platform

An AI-powered customer support and operations platform that automates ticket analysis, intelligent escalation, knowledge retrieval, customer communication, and activity tracking.

 **Built with:** FastAPI · Streamlit · Google Gemini · ChromaDB (RAG) · Neon PostgreSQL

## Overview

Sentinel AI helps support teams handle customer queries efficiently using Generative AI, Retrieval-Augmented Generation (RAG), and workflow automation.

The platform analyzes incoming support tickets, identifies category, priority, and sentiment, generates grounded customer replies from company documents, and requires human approval before any email is sent.

## Screenshots

### Dashboard Overview
Ticket metrics, status distribution, and priority distribution at a glance.

![Dashboard Overview](screenshots/dashboard-overview.png)

### AI Reply Management
AI-generated replies that support agents can review, approve, or reject before sending.

![AI Reply Management](screenshots/ai-reply-management.png)

### Knowledge Base & Audit Logs
RAG-powered knowledge retrieval and a full record of system activity.

![Knowledge Base and Audit Logs](screenshots/knowledge-base-audit-logs.png)

## Key Features

- **AI Ticket Analysis** – Automatically categorizes tickets and identifies priority, sentiment, and summaries.
- **Intelligent Escalation** – Flags critical and high-priority tickets based on escalation rules.
- **RAG Knowledge Assistant** – Retrieves relevant information from uploaded company documents.
- **AI Customer Reply Generation** – Generates contextual customer responses grounded in company policy.
- **Human-in-the-Loop Approval** – Support teams approve or reject AI-generated replies before they are sent.
- **Email Automation** – Sends approved responses through Gmail.
- **Ticket Management** – Tracks and updates ticket statuses.
- **Audit Logging** – Records important activities and system actions.
- **Analytics Dashboard** – Displays ticket metrics, status distribution, and priority distribution.

## Tech Stack

| Technology      | Purpose               |
| --------------- | --------------------- |
| Python          | Backend development   |
| FastAPI         | REST API              |
| Streamlit       | Interactive dashboard |
| Google Gemini   | Generative AI         |
| ChromaDB        | Vector database       |
| RAG             | Knowledge retrieval   |
| Neon PostgreSQL | Database              |
| SQLAlchemy      | Database ORM          |
| Pandas          | Data processing       |
| Gmail SMTP      | Email automation      |

## System Architecture

```text
              Customer Support Tickets
                         |
                         v
                  FastAPI Backend
                         |
                         v
                  Gemini AI Engine
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
         Ticket       Sentiment    Priority &
        Category      Analysis    Escalation
             |           |           |
             +-----------+-----------+
                         |
                         v
                 Neon PostgreSQL
                         |
             +-----------+-----------+
             |                       |
             v                       v
        AI Reply Generation      Audit Logs
             |
             v
       Human Approval
             |
             v
        Gmail Automation


       Company Documents
              |
              v
          ChromaDB
              |
              v
        RAG Retrieval
              |
              v
        Gemini AI Answers


           Streamlit Dashboard
                    |
                    v
            FastAPI REST API
```

## Project Structure

```text
sentinel-ai-enterprise-operations/
│
├── app/
│   ├── main.py             # FastAPI application
│   ├── dashboard.py        # Streamlit dashboard
│   ├── ai_engine.py        # Gemini integration
│   ├── database.py         # Database connection and models
│   ├── tickets.py          # Ticket management
│   ├── escalation.py       # Escalation rules
│   ├── email_service.py    # Gmail SMTP service
│   └── knowledge_base.py   # RAG indexing and retrieval
│
├── knowledge_base/         # Company documents used for RAG
├── screenshots/            # README images
├── index_knowledge.py      # Builds the ChromaDB index
├── requirements.txt
├── .env.example            # Template for environment variables
└── README.md
```

`chroma_db/` is generated locally when you run the indexing script.

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/brijeshdharsan/sentinel-ai-enterprise-operations.git
cd sentinel-ai-enterprise-operations
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the template and fill in your own values:

```bash
copy .env.example .env      # Windows
cp .env.example .env        # macOS / Linux
```

```env
DATABASE_URL=your_neon_database_url
GEMINI_API_KEY=your_gemini_api_key
GMAIL_ADDRESS=your_gmail_address
GMAIL_APP_PASSWORD=your_gmail_app_password
```

> Never commit your `.env` file or expose API keys and passwords.

### 5. Index the knowledge base

Add your company documents to the `knowledge_base/` folder, then run:

```bash
python index_knowledge.py
```

### 6. Start the FastAPI backend

```bash
python -m uvicorn app.main:app --reload
```

API documentation: <http://127.0.0.1:8000/docs>

### 7. Start the Streamlit dashboard

In a second terminal:

```bash
python -m streamlit run app/dashboard.py
```

The dashboard opens at <http://localhost:8501>.

## How It Works

1. A support ticket is submitted through the dashboard or API.
2. Gemini analyzes it and returns a category, priority, sentiment, and summary.
3. Escalation rules flag critical and high-priority tickets.
4. The system retrieves relevant policy passages from ChromaDB (RAG) and drafts a grounded reply.
5. A support agent reviews the draft and approves or rejects it.
6. Approved replies are sent through Gmail, and every action is written to the audit log.

## Evaluation

> Replace the placeholder values below with your own results after testing on sample tickets.

| Metric                                  | Result |
| --------------------------------------- | ------ |
| Sample tickets tested                   | _N_    |
| Category classification accuracy        | _X%_   |
| Priority classification accuracy        | _X%_   |
| RAG answers judged correct and grounded | _X%_   |
| Average analysis time per ticket        | _X s_  |

## Limitations & Future Work

- Add authentication and role-based access for support agents.
- Add automated tests and a CI workflow.
- Containerize with Docker for one-command setup.
- Deploy the API and dashboard publicly with a demo mode using sample tickets.
- Support more document types and multiple knowledge bases.

## Project Objectives

- Reduce manual customer support workload.
- Improve ticket prioritization and escalation.
- Provide accurate answers using company-specific knowledge.
- Enable controlled AI-generated customer communication.
- Maintain transparency through audit logging.

## Author

**Brijesh Dharsan**
AI Automation & Generative AI Enthusiast

GitHub: [github.com/brijeshdharsan](https://github.com/brijeshdharsan)
LinkedIn: [linkedin.com/in/brijesh-dharsan-773367286](https://linkedin.com/in/brijesh-dharsan-773367286)

---

*Sentinel AI – Bringing intelligence and automation to enterprise customer support.*
