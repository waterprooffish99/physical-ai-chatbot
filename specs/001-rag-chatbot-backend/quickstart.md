# Quickstart: RAG Chatbot Backend

This guide provides instructions for setting up and running the RAG Chatbot Backend.

## Prerequisites

*   Python 3.10+
*   Poetry for dependency management
*   Access to Qdrant Cloud and Neon (or a local PostgreSQL instance)

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd physical-ai-humanoid-robotics-course/integrated-rag-chatbot
    ```

2.  **Install dependencies**:
    ```bash
    poetry install
    ```

3.  **Configure environment variables**:
    Create a `.env` file in the `backend` directory and add the following:
    ```
    DATABASE_URL="<your-neon-database-url>"
    QDRANT_URL="<your-qdrant-cloud-url>"
    QDRANT_API_KEY="<your-qdrant-api-key>"
    OPENAI_API_KEY="<your-openai-api-key>"
    ANTHROPIC_API_KEY="<your-anthropic-api-key>"
    ```

## Running the Backend

1.  **Apply database migrations**:
    (Assuming we will use Alembic for migrations)
    ```bash
    poetry run alembic upgrade head
    ```

2.  **Start the FastAPI server**:
    ```bash
    poetry run uvicorn backend.main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.

## API Documentation

Once the server is running, you can access the interactive API documentation at `http://127.0.0.1:8000/docs`.
