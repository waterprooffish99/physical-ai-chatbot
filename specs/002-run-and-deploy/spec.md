# Specification: Backend Deployment and Verification Setup

## Context
The RAG Chatbot backend has been implemented using FastAPI, Qdrant, and LangChain. The project is currently in a "code-complete" state but lacks the necessary tooling for easy environment setup, local verification, and automated deployment. We need to bridge the gap between "code exists" and "app runs."

## Requirements

### 1. Local Setup Script
- **File:** `backend/setup_env.py`
- **Purpose:** Automate the initialization of the developer environment.
- **Logic:**
    - Check if `poetry` is installed; warn if missing.
    - Run `poetry install` to install dependencies.
    - Check if `.env` exists. If not, copy `.env.example` to `.env`.
    - Print clear success/failure messages.

### 2. Verification Script
- **File:** `backend/verify.py`
- **Purpose:** specific smoke test to ensure the server starts.
- **Logic:**
    - Use Python's `subprocess` or `requests` to start the FastAPI app in a background process (e.g., port 8001).
    - Poll the `/health` or root endpoint.
    - If it responds 200 OK, print "Verification Passed" and kill the process.
    - If it fails or times out, print "Verification Failed" with logs.

### 3. CI/CD Pipeline
- **File:** `.github/workflows/deploy.yml`
- **Purpose:** Automate testing and build on GitHub.
- **Triggers:** Push to `main` branch.
- **Steps:**
    - Checkout code.
    - Setup Python 3.10+.
    - Install Poetry.
    - Install dependencies.
    - Run `pytest` (if tests exist).
    - Build a Docker image (tag: `latest`).

## Constraints
- Use standard Python libraries for scripts where possible.
- Ensure scripts are OS-agnostic (work on WSL/Linux).
