# Blog Generator

An agentic blog generation application built with **LangGraph**, **FastAPI**, and **Groq**, with **LangSmith** tracing and **LangGraph Studio** support.

## Features

- Two-step LangGraph workflow (`title_creation` → `content_generation`) defined in `src/graphs/graph_builder.py`
- FastAPI endpoint (`POST /blog`) in `app.py`
- LangGraph Studio / Agent Server configuration via `langgraph.json` (`blog_generator_agent`)
- LangSmith tracing support via `.env`
- Docker support via `Dockerfile` and `.dockerignore`

## Project Structure

```text
Blog_Generator/
├── app.py                        # FastAPI server (GET /, POST /blog)
├── langgraph.json                # LangGraph Studio / CLI configuration
├── pyproject.toml                # Project dependencies (uv / PEP 621)
├── requirement.txt               # Pip requirements
├── Dockerfile                    # Container build definition
└── src/
    ├── graphs/graph_builder.py   # StateGraph builder and Studio `blog_graph`
    ├── llm/groq.py               # Groq LLM initialization
    ├── node/blog_node.py         # Title creation and content generation nodes
    └── state/state.py            # Blog & BlogState definitions
```

## Setup

### 1. Install Dependencies

Using `uv`:

```powershell
uv sync
```

Or using `pip`:

```powershell
pip install -r requirement.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGSMITH_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=Blog_Agentic
LANGSMITH_PROJECT=Blog_Agentic
LANGSMITH_TRACING=true
LANGCHAIN_TRACING_V2=true
```

## Running Locally

### Option A: FastAPI Server

```powershell
.\.venv\Scripts\Activate.ps1
python app.py
```

- **Localhost API**: http://127.0.0.1:8000
- **API Docs (Swagger UI)**: http://127.0.0.1:8000/docs
- **Generate Blog**: `POST http://127.0.0.1:8000/blog` with JSON body `{"topic": "AI Agents"}`

### Option B: LangGraph Dev Server & Studio

```powershell
.\.venv\Scripts\Activate.ps1
langgraph dev
```

- **Local Agent Server**: http://127.0.0.1:2024
- **Local API Docs**: http://127.0.0.1:2024/docs
- **LangGraph Studio UI (Localhost)**: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024

### Option C: Local Docker Deployment

```powershell
docker build -t blog-generator .
docker run -d --name blog-generator -p 8000:8000 --env-file .env blog-generator
```

- **Localhost API**: http://127.0.0.1:8000
- **API Docs (Swagger UI)**: http://127.0.0.1:8000/docs

> Note: In Chromium/Edge, allow **Local network access** for `https://smith.langchain.com` if prompted, or run `langgraph dev --tunnel` when connecting from browsers that block localhost access.
