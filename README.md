# GitHub Cloud Connector

A simple cloud connector to GitHub built with **Python** and **FastAPI**. It authenticates with GitHub using a Personal Access Token (PAT) and exposes REST API endpoints for common GitHub operations.

## Features

- Fetch repositories for any GitHub user/org
- List issues from a repository
- Create new issues in a repository
- Fetch commits from a repository
- Create pull requests (bonus)
- Interactive API docs via Swagger UI

## Tech Stack

- **Python 3.10+**
- **FastAPI** — modern async web framework
- **httpx** — async HTTP client for GitHub API calls
- **Pydantic** — request validation
- **python-dotenv** — secure environment variable management

## Project Structure

```
github-connector/
├── app/
│   ├── __init__.py
│   ├── main.py            — FastAPI app entry point
│   ├── config.py          — Environment config (token, base URL)
│   ├── github_client.py   — HTTP client wrapper for GitHub API
│   ├── schemas.py         — Pydantic request/response models
│   └── routers/
│       ├── __init__.py
│       ├── repos.py       — /repos endpoints
│       ├── issues.py      — /issues endpoints
│       ├── commits.py     — /commits endpoints
│       └── pull_requests.py — /pull-requests endpoints
├── .env.example           — Template for environment variables
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or above
- A GitHub Personal Access Token (PAT)

### 1. Clone the repository

```bash
git clone https://github.com/vivekananda28/github-connector.git
cd github-connector
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate    # macOS/Linux
# venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and add your GitHub PAT:

```
GITHUB_TOKEN=ghp_your_token_here
```

> To create a PAT: GitHub → Settings → Developer settings → Personal access tokens → Generate new token (classic) → check `repo` scope.

### 5. Run the server

```bash
uvicorn app.main:app --reload --port 8000
```

> If you get a `ModuleNotFoundError: No module named 'app'`, make sure you are running the command from inside the `github-connector/` directory.

The API will be available at `http://localhost:8000`

Swagger docs: `http://localhost:8000/docs`

## API Endpoints

| Method | Endpoint                        | Description               |
| ------ | ------------------------------- | ------------------------- |
| `GET`  | `/`                             | Health check              |
| `GET`  | `/repos/?username=octocat`      | Fetch repos for a user    |
| `GET`  | `/issues/{owner}/{repo}`        | List issues from a repo   |
| `POST` | `/issues/{owner}/{repo}`        | Create a new issue        |
| `GET`  | `/commits/{owner}/{repo}`       | Fetch commits from a repo |
| `POST` | `/pull-requests/{owner}/{repo}` | Create a pull request     |

### Example Requests

**Fetch repositories:**

```bash
curl "http://localhost:8000/repos/?username=octocat"
```

**List issues:**

```bash
curl "http://localhost:8000/issues/facebook/react?state=open&per_page=5"
```

**Create an issue:**

```bash
curl -X POST "http://localhost:8000/issues/owner/repo" \
  -H "Content-Type: application/json" \
  -d '{"title": "Bug report", "body": "Something is broken", "labels": ["bug"]}'
```

**Fetch commits:**

```bash
curl "http://localhost:8000/commits/facebook/react?per_page=5"
```
