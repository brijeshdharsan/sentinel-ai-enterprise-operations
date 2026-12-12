# Sentinel AI – Enterprise AI Operations Platform

An AI-powered customer support and operations platform that automates ticket analysis, intelligent escalation, knowledge retrieval, customer communication, and activity tracking.

## Overview

Sentinel AI helps support teams manage customer queries efficiently using Generative AI, Retrieval-Augmented Generation (RAG), and workflow automation.

The platform analyzes incoming support tickets, identifies priority and sentiment, generates customer replies, and supports human approval before sending emails.

## &#x20;Key Features

- **AI Ticket Analysis** – Automatically categorizes tickets and identifies priority, sentiment, and summaries.
- **Intelligent Escalation** – Flags critical and high-priority tickets based on escalation rules.
- **RAG Knowledge Assistant** – Retrieves relevant information from uploaded company documents.
- **AI Customer Reply Generation** – Generates contextual customer responses.
- **Human-in-the-Loop Approval** – Allows support teams to approve or reject AI-generated replies.
- **Email Automation** – Sends approved customer responses through Gmail.
- **Ticket Management** – Tracks and updates ticket statuses.
- **Audit Logging** – Records important activities and system actions.
- **Analytics Dashboard** – Displays ticket metrics, status distribution, and priority distribution.

## &#x20;Tech Stack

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

## &#x20;System Architecture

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

## 📂Project Structure

```text
SentinelAI/
│
├── app/
│   ├── main.py
│   ├── dashboard.py
│   ├── ai_engine.py
│   ├── database.py
│   ├── tickets.py
│   ├── escalation.py
│   ├── email_service.py
│   └── knowledge_base.py
│
├── knowledge_base/
├── chroma_db/
├── index_knowledge.py
├── .env
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SentinelAI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and configure:

```env
DATABASE_URL=your_neon_database_url
GEMINI_API_KEY=your_gemini_api_key
GMAIL_ADDRESS=your_gmail_address
GMAIL_APP_PASSWORD=your_gmail_app_password
```

Never commit your `.env` file or expose API keys and passwords.

### 6. Start the FastAPI backend

```bash
python -m uvicorn app.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the Streamlit dashboard

Open another terminal:

```bash
python -m streamlit run app/dashboard.py
```

## 🎯 Project Objectives

- Reduce manual customer support workload.
- Improve ticket prioritization and escalation.
- Provide accurate answers using company-specific knowledge.
- Enable controlled AI-generated customer communication.
- Maintain transparency through audit logging.

## 👨‍💻 Author

**Brijesh Dharsan**

AI Automation & Generative AI Enthusiast

GitHub: [https://github.com/brijeshdharsan](https://github.com/brijeshdharsan)

LinkedIn: [https://linkedin.com/in/brijesh-dharsan-773367286](https://linkedin.com/in/brijesh-dharsan-773367286)

---

*Sentinel AI – Bringing intelligence and automation to enterprise customer support.*
