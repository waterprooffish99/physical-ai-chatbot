# Data Model: RAG Chatbot Backend

This document defines the data models for the RAG Chatbot Backend, based on the entities identified in the feature specification and the need to store chat history and user information.

## Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USER ||--o{ CHAT_SESSION : "has"
    CHAT_SESSION ||--o{ CHAT_MESSAGE : "contains"

    USER {
        UUID id PK
        String email
        Timestamp created_at
    }

    CHAT_SESSION {
        UUID id PK
        UUID user_id FK
        Timestamp created_at
    }

    CHAT_MESSAGE {
        UUID id PK
        UUID session_id FK
        String role
        Text content
        Text source_text
        JSONB source_snippets
        Timestamp created_at
    }
```

## Entities

### User

Represents a user of the chatbot.

| Attribute | Type | Description | Constraints |
|---|---|---|---|
| id | UUID | Primary key | Not Null, Unique |
| email | String | User's email address | Not Null, Unique |
| created_at| Timestamp| Timestamp of creation | Not Null |

### ChatSession

Represents a single chat conversation.

| Attribute | Type | Description | Constraints |
|---|---|---|---|
| id | UUID | Primary key | Not Null, Unique |
| user_id | UUID | Foreign key to the `USER` table | Not Null |
| created_at| Timestamp| Timestamp of creation | Not Null |

### ChatMessage

Represents a single message within a `ChatSession`.

| Attribute | Type | Description | Constraints |
|---|---|---|---|
| id | UUID | Primary key | Not Null, Unique |
| session_id| UUID | Foreign key to the `CHAT_SESSION` table | Not Null |
| role | String | The role of the message sender, either "user" or "assistant" | Not Null |
| content | Text | The text of the message. | Not Null |
| source_text| Text | For user messages, the block of text the user provided for context. | Nullable |
| source_snippets| JSONB | For assistant messages, snippets from the source text that support the answer. | Nullable |
| created_at| Timestamp| Timestamp of creation | Not Null |

### Skill (Conceptual)

Represents a reusable function for advanced response generation (e.g., Summarize, Extract Key Points). This is a conceptual entity and will be implemented in the application logic using the Claude Agent SDK, not as a database table.
