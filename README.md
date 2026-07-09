# 🤖 AI Support Analytics Assistant

An AI-powered support analytics platform that enables users to query customer support data using natural language. The system combines deterministic data analytics with a Large Language Model (LLM) to deliver accurate insights and conversational responses.

---

## 📌 Overview

Traditional support dashboards require users to manually search reports or write SQL queries to answer business questions.

This project allows users to simply ask questions such as:

- How many tickets are currently open?
- Which agent has the lowest customer rating?
- Show the category summary.
- Detect anomalies in support tickets.
- What is the average customer rating?

The application converts natural language into structured analytics requests, executes deterministic calculations using Pandas, and generates human-friendly responses using a Groq-powered Large Language Model.

---

# ✨ Features

- Natural Language Query Interface
- LLM-based Intent Classification
- Deterministic Analytics using Pandas
- Rule-Based Anomaly Detection
- Interactive Streamlit Dashboard
- REST API built with FastAPI
- Downloadable Anomaly Report (CSV)
- Automatic API Documentation (Swagger)

---

# 🏗️ System Architecture

```
                User
                  │
                  ▼
        Streamlit Frontend
                  │
          REST API Request
                  │
                  ▼
          FastAPI Backend
                  │
          process_query()
                  │
                  ▼
     LLM Intent Classification
          (Groq + LangChain)
                  │
                  ▼
               Router
                  │
     ┌────────────┴─────────────┐
     ▼                          ▼
Analytics Engine         Anomaly Engine
   (Pandas)             (Rule-Based)
     │                          │
     └────────────┬─────────────┘
                  ▼
         Analytics Result
                  │
                  ▼
     LLM Response Generation
                  │
                  ▼
      Natural Language Answer
                  │
                  ▼
          Streamlit Dashboard
```

---

# 🛠️ Tech Stack

| Layer | Technology |
|--------|------------|
| Backend | FastAPI |
| Frontend | Streamlit |
| Data Processing | Pandas |
| AI Framework | LangChain |
| LLM | Groq |
| Language | Python |
| Data Source | CSV Dataset |

---

# 📂 Project Structure

```
AI_SUPPORT_ASSISTANT/

│
├── app/
│   ├── analytics.py
│   ├── anomaly.py
│   ├── config.py
│   ├── intent_classifier.py
│   ├── llm_service.py
│   ├── loader.py
│   ├── query_service.py
│   ├── router.py
│   └── schemas.py
│
├── data/
│   └── support_tickets.csv
│
├── prompts/
│   └── system_prompt.py
│
├── ui/
│   └── streamlit_app.py
│
├── main.py
├── run.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/nidhinsreenivas/AI-SUPPORT-ASSISSTANT.git
```

Navigate into the project

```bash
cd AI-SUPPORT-ASSISSTANT
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=llama-3.3-70b-versatile
```

---

# ▶️ Running the Application

Start the complete application with a single command:

```bash
python run.py
```

This automatically launches:

- FastAPI Backend
- Streamlit Dashboard

Backend API

```
http://127.0.0.1:8000/docs
```

Frontend

```
http://localhost:8501
```

---


# 💬 Example Queries

```
How many open tickets are there?

Which agent has the lowest customer rating?

Show category summary.

Detect anomalies.

What is the average customer rating?

Show all critical tickets not resolved within 12 hours.
```

---

# 🚨 Anomaly Detection Rules

The system currently detects:

- Long Resolution Time
- Slow Initial Response
- Critical Tickets Pending More Than 24 Hours
- Low Customer Rating

Each anomaly is categorized and summarized for easier analysis.

---

# 📈 Design Decisions

The system separates AI reasoning from numerical computation.

- LLM handles natural language understanding.
- Pandas performs all numerical calculations.
- FastAPI manages API communication.
- Streamlit provides the user interface.

This architecture minimizes hallucinations while maintaining a conversational user experience.

---



---

# 👨‍💻 Author

**Nidhin Sreenivas**

AI & Data Science Developer

GitHub:
https://github.com/nidhinsreenivas

---

# 📄 License

This project was developed as part of an AI Engineer technical assessment and is intended for educational and demonstration purposes.
