# Data Model: RAG Chatbot Frontend

This document outlines the inferred data model for the RAG Chatbot Frontend, primarily based on the functional requirements and anticipated backend API interactions.

## 1. Chat Message

Represents a single message within a chat session.

| Field       | Type     | Description                           |
| :---------- | :------- | :------------------------------------ |
| `id`        | `string` | Unique identifier for the message.    |
| `text`      | `string` | The content of the message.           |
| `sender`    | `enum`   | The originator of the message (`user` or `ai`). |
| `timestamp` | `string` | ISO 8601 formatted date/time of message creation. |

## 2. Chat Session (for History Sidebar)

Represents a single chat conversation session, displayed in the sidebar.

| Field          | Type     | Description                           |
| :------------- | :------- | :------------------------------------ |
| `id`           | `string` | Unique identifier for the chat session. |
| `title`        | `string` | A brief title or summary of the chat session. |
| `last_updated` | `string` | ISO 8601 formatted date/time of the last message in the session. |

## 3. User Settings

Represents user-specific settings managed by the frontend.

| Field     | Type     | Description                                |
| :-------- | :------- | :----------------------------------------- |
| `user_id` | `string` | The unique identifier for the current user, used for API authentication/identification. |
