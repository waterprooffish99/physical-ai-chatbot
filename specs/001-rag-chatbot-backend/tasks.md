# Tasks: RAG Chatbot Backend

This document breaks down the implementation of the RAG Chatbot Backend into smaller, manageable tasks.

## Task Breakdown

### Phase 1: Project Setup

-   [ ] **Task 1.1**: Initialize a new Python project with Poetry in the `backend` directory.
-   [ ] **Task 1.2**: Add FastAPI, uvicorn, qdrant-client, openai-agents, claude-agent-sdk, psycopg2-binary, and other necessary dependencies to `pyproject.toml`.
-   [ ] **Task 1.3**: Set up the basic FastAPI application structure in `backend/src/main.py`.
-   [ ] **Task 1.4**: Configure database connection using environment variables.
-   [ ] **Task 1.5**: Set up Alembic for database migrations.

### Phase 2: Database and Models

-   [ ] **Task 2.1**: Create SQLAlchemy models for `User`, `ChatSession`, and `ChatMessage` in `backend/src/models/`.
-   [ ] **Task 2.2**: Generate the initial database migration with Alembic.
-   [ ] **Task 2.3**: Apply the migration to the database.

### Phase 3: Core RAG Service

-   [ ] **Task 3.1**: Implement a service in `backend/src/services/qdrant_service.py` to interact with Qdrant Cloud for vector storage and retrieval.
-   [ ] **Task 3.2**: Implement a service in `backend/src/services/rag_service.py` that encapsulates the core RAG logic:
    -   Receives source text and a query.
    -   Uses the `qdrant_service` to store and search for relevant text chunks.
    -   Uses the `openai-agents` SDK to generate an answer based on the retrieved chunks.
-   [ ] **Task 3.3 (Optional)**: Implement a mechanism to use the `claude-agent-sdk` for advanced skills, such as summarization.

### Phase 4: API Endpoints

-   [ ] **Task 4.1**: Implement the `POST /users` endpoint in `backend/src/api/users.py`.
-   [ ] **Task 4.2**: Implement the `GET /users/{user_id}` endpoint in `backend/src/api/users.py`.
-   [ ] **Task 4.3**: Implement the `POST /chat` endpoint in `backend/src/api/chat.py`.
-   [ ] **Task 4.4**: Implement the `GET /chat/{session_id}` endpoint in `backend/src/api/chat.py`.
-   [ ] **Task 4.5**: Implement Pydantic models for API request and response bodies.

### Phase 5: Testing

-   [ ] **Task 5.1**: Write unit tests for the RAG service, mocking the Qdrant and LLM clients.
-   [ ] **Task 5.2**: Write integration tests for the API endpoints, using a test database.
-   [ ] **Task 5.3**: Set up a CI/CD pipeline to run tests automatically.

### Phase 6: Deployment

-   [ ] **Task 6.1**: Create a Dockerfile for the backend application.
-   [ ] **Task 6.2**: Write a deployment script or documentation for deploying the application to a cloud provider.
