# Specification: RAG Chatbot Frontend

## Requirements
I need a modern, responsive Frontend for the RAG Chatbot.

1.  **Tech Stack:** Next.js 14 (App Router), Tailwind CSS, Lucide React (icons).
2.  **Core Features:**
    * **Chat Interface:** A clean, ChatGPT-style UI with a message input at the bottom and a scrollable chat history.
    * **API Integration:** Connect to the Backend API at `http://localhost:8001`.
    * **Streaming:** Handle streaming responses from the AI.
    * **Sidebar:** A sidebar to show "Chat History".
3.  **Settings:** A small settings modal to input/update the User ID.
4.  **Styling:** Dark mode by default, matching the "Physical AI" theme (slate/blue/cyan).