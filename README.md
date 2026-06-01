# Multi-Agent Workflow Automation

A complete multi-agent automation project that demonstrates:

- LangGraph-style orchestration with four agents: **Planner**, **Researcher**, **Executor**, and **Validator**
- FastAPI backend exposing a REST API consumed by a React frontend
- Persistent agent memory using Redis and Mem0-style context recall
- Docker Compose containerization for backend, Redis, LangFuse observability, and frontend
- Structured test coverage for agent workflow validation

## Project Structure

```text
multi_agent_workflow_automation/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routers.py
│   │   ├── agents/
│   │   │   ├── planner.py
│   │   │   ├── researcher.py
│   │   │   ├── executor.py
│   │   │   ├── validator.py
│   │   │   ├── memory.py
│   │   │   ├── service.py
│   │   │   └── models.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── dependencies.py
│   │   ├── schemas/
│   │   │   ├── request.py
│   │   │   └── response.py
│   │   ├── tests/
│   │   │   ├── test_api.py
│   │   │   └── test_agents.py
│   │   └── main.py
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.tsx
│   │   ├── api.ts
│   │   ├── main.tsx
│   │   └── styles.css
│   ├── Dockerfile
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env
├── .dockerignore
└── README.md
```

## Backend Overview

The backend exposes a single API endpoint:

- `POST /api/v1/task` — executes a multi-agent pipeline for a requested task
- `GET /api/v1/health` — returns service health status

The pipeline is orchestrated through:

- `PlannerAgent` — decomposes the task
- `ResearcherAgent` — generates research content and tool hints
- `ExecutorAgent` — performs execution via typed state graphs
- `ValidatorAgent` — validates the execution result

Agent memory is persisted in Redis for repeated task optimization.

## Getting Started

### 1. Install dependencies

```bash
python -m pip install -r <(echo "fastapi[all]>=0.109.0\nuvicorn[standard]>=0.23.0\nredis[asyncio]>=5.0\npydantic>=2.7.0\nhttpx>=0.24.0\npython-dotenv>=1.0.0\nlanggraph>=0.1.0\nmem0-client>=0.1.0\nlangfuse-sdk>=0.1.0")
```

### 2. Run the backend locally

```bash
python main.py
```

### 3. Run the frontend locally

```bash
cd frontend
npm install
npm run dev -- --host 0.0.0.0 --port 4173
```

### 4. Run the stack with Docker Compose

```bash
docker compose up --build
```

The backend will be available at `http://localhost:8000` and the frontend at `http://localhost:4173`.

## API Example

Request:

```bash
curl -X POST http://localhost:8000/api/v1/task \
  -H 'Content-Type: application/json' \
  -d '{"task": "Build a new product launch workflow"}'
```

Response:

```json
{
  "task": "Build a new product launch workflow",
  "status": "completed",
  "plan": "Step 1: Analyze task ...",
  "trace": [
    {"agent": "Planner", "result": "..."},
    {"agent": "Researcher", "result": "..."},
    {"agent": "Executor", "result": "..."},
    {"agent": "Validator", "result": "..."}
  ]
}
```

## Testing

Run backend tests with:

```bash
pytest backend/app/tests
```

## Notes

- Redis is the persistent store for agent memory.
- LangFuse is included in the stack for observability and trace analysis.
- The frontend consumes the REST API and visualizes the multi-agent trace.
