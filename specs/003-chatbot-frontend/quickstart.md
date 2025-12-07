# Quickstart: RAG Chatbot Frontend

This document provides a quick guide to setting up and running the RAG Chatbot Frontend.

## Prerequisites

*   Node.js (latest LTS recommended)
*   npm or yarn (preferred)
*   Backend API running at `http://localhost:8001` (refer to `specs/001-rag-chatbot-backend/quickstart.md` for backend setup)

## Setup

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install dependencies:**
    ```bash
    npm install
    # or
    yarn install
    ```

3.  **Start the development server:**
    ```bash
    npm run dev
    # or
    yarn dev
    ```

    The application should now be accessible in your web browser, usually at `http://localhost:3000`.

## Configuration

*   **API Endpoint:** The frontend expects the backend API to be running at `http://localhost:8001`. If your backend is running on a different address, you may need to configure this in the frontend's environment variables (e.g., in a `.env.local` file).

*   **User ID:** The settings modal allows you to input and update the User ID, which is used for identifying chat sessions with the backend.
