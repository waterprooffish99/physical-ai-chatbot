# RAG Chatbot Frontend

This is the frontend application for the RAG Chatbot, built with Next.js 14, TypeScript, Tailwind CSS, and Lucide React.

## Features

- Chat Interface (ChatGPT-style UI)
- API Integration with `http://localhost:8001` backend
- Streaming responses from AI
- Chat History sidebar
- User ID settings modal
- Dark mode by default

## Getting Started

### Prerequisites

*   Node.js (latest LTS recommended)
*   npm or yarn (preferred)
*   Backend API running at `http://localhost:8001` (refer to the main project's `backend/README.md` for setup)

### Setup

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

3.  **Environment Variables:**
    Create a `.env.local` file in the `frontend/` directory with the following content:
    ```
    NEXT_PUBLIC_BACKEND_API_URL=http://localhost:8001
    ```
    (Adjust the URL if your backend is running on a different address).

4.  **Start the development server:**
    ```bash
    npm run dev
    # or
    yarn dev
    ```

    The application should now be accessible in your web browser, usually at `http://localhost:3000`.

## Configuration

*   **User ID:** You can set your User ID via the settings modal within the application. This ID is used to identify your sessions with the backend.

## Scripts

*   `npm run dev`: Starts the development server.
*   `npm run build`: Builds the application for production.
*   `npm run start`: Starts a production-ready Next.js server.
*   `npm run lint`: Runs ESLint for code quality checks.
*   `npm run format`: Formats code using Prettier.