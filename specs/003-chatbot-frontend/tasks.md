# RAG Chatbot Frontend - Implementation Tasks

**Branch**: `003-chatbot-frontend` | **Date**: 2025-12-07 | **Spec**: [specs/003-chatbot-frontend/spec.md](specs/003-chatbot-frontend/spec.md) | **Plan**: [specs/003-chatbot-frontend/plan.md](specs/003-chatbot-frontend/plan.md)

## Summary

This document outlines the implementation tasks for the RAG Chatbot Frontend. The implementation will follow an MVP-first, incremental delivery approach, focusing initially on the core chat interface and API integration.

## Phase 1: Setup

These tasks focus on initializing the project environment and establishing the foundational structure.

- [X] T001 Create Next.js project with TypeScript, Tailwind CSS, and Lucide React in `frontend/`
- [X] T002 Configure Tailwind CSS for dark mode and Physical AI theme in `frontend/tailwind.config.js`, `frontend/app/globals.css`
- [X] T003 Create `frontend/.env.local.example` for API endpoint configuration in `frontend/.env.local.example`

## Phase 2: Foundational Components (Blocking Prerequisites)

These tasks create core, reusable components or services that are prerequisites for user stories.

- [X] T004 Create `chatService.ts` for API integration with the backend at `http://localhost:8001` in `frontend/services/chatService.ts`
- [X] T005 Implement basic streaming utility for API responses in `frontend/lib/streaming.ts`

## Phase 3: User Story 1 - Chat Interface and API Integration (P1)

**Goal**: Implement the core chat interface, including message input, display, and real-time interaction with the backend API.

**Independent Test Criteria**:
- Send a message from the UI and see a streamed response from the backend.
- New messages appear at the bottom of the chat history, and the view scrolls automatically.

- [X] T006 [US1] Create the main chat page component and layout in `frontend/app/(chat)/page.tsx`, `frontend/app/(chat)/layout.tsx`
- [X] T007 [P] [US1] Implement the `ChatInput` component for message entry in `frontend/components/chat/ChatInput.tsx`
- [X] T008 [P] [US1] Implement the `ChatMessages` component for displaying messages in `frontend/components/chat/ChatMessages.tsx`
- [X] T009 [US1] Integrate `ChatInput` and `ChatMessages` into the chat page in `frontend/app/(chat)/page.tsx`
- [X] T010 [US1] Implement API call in `chatService.ts` for sending messages and handling streaming responses in `frontend/services/chatService.ts`
- [X] T011 [US1] Connect chat UI to `chatService.ts` for sending and receiving messages in `frontend/app/(chat)/page.tsx`, `frontend/components/chat/ChatInput.tsx`
- [X] T012 [US1] Implement automatic scrolling to the bottom of the chat history in `frontend/components/chat/ChatMessages.tsx`

## Phase 4: User Story 2 - Chat History and Sidebar (P2)

**Goal**: Develop the sidebar to display chat history and enable switching between sessions.

**Independent Test Criteria**:
- Sidebar displays a list of past chat sessions.
- Clicking on a session in the sidebar loads its history into the main chat view.

- [X] T013 [US2] Create `Sidebar` component for displaying chat sessions in `frontend/components/chat/Sidebar.tsx`
- [X] T014 [US2] Implement state management for chat sessions and current session ID in `frontend/lib/chatStore.ts` (or similar)
- [X] T015 [US2] Fetch and display chat history in the `Sidebar` component in `frontend/components/chat/Sidebar.tsx`, `frontend/services/chatService.ts`
- [X] T016 [US2] Implement functionality to switch between chat sessions in `frontend/components/chat/Sidebar.tsx`, `frontend/app/(chat)/page.tsx`

## Phase 5: User Story 3 - User Settings Modal (P2)

**Goal**: Provide a modal for users to input and update their User ID, which is used for API requests.

**Independent Test Criteria**:
- The settings modal can be opened and closed.
- User ID entered in the modal is saved and used in subsequent API calls.

- [X] T017 [P] [US3] Create a reusable `SettingsModal` component in `frontend/components/SettingsModal.tsx`
- [X] T018 [P] [US3] Implement logic to store and retrieve User ID (e.g., using local storage or context) in `frontend/lib/userSettings.ts` (or similar)
- [X] T019 [US3] Integrate `SettingsModal` into the main application layout in `frontend/app/layout.tsx`
- [X] T020 [US3] Update `chatService.ts` to include User ID in API requests in `frontend/services/chatService.ts`

## Phase 6: Styling (P3)

**Goal**: Apply dark mode styling consistent with the "Physical AI" theme across the application.

**Independent Test Criteria**:
- The application uses a dark theme by default.
- Colors (slate/blue/cyan) match the "Physical AI" theme as per Tailwind CSS configuration.

- [X] T021 [P] [US4] Apply dark mode styling to main layout and components in `frontend/app/globals.css`, `frontend/app/layout.tsx`, `frontend/components/**/*.tsx`
- [X] T022 [P] [US4] Refine Tailwind CSS configuration for specific color palette (slate/blue/cyan) in `frontend/tailwind.config.js`

## Dependencies

- **US1 (Chat Interface and API Integration)**: No direct story dependencies.
- **US2 (Chat History and Sidebar)**: Depends on US1 for basic chat functionality.
- **US3 (User Settings Modal)**: Independent, but will leverage API integration from US1.
- **US4 (Styling)**: Cross-cutting, can be done in parallel or incrementally after US1.

## Parallel Execution Examples

- **Setup Phase**: T001 and T002 can be started in parallel if different team members are setting up the project and configuring Tailwind.
- **US1 (Chat Interface)**: T007 (`ChatInput`) and T008 (`ChatMessages`) can be developed in parallel as independent components.
- **US3 (User Settings Modal)**: Can be developed largely in parallel with US1 and US2, assuming its API integration logic is separate from the main chat flow.
- **US4 (Styling)**: Can be applied incrementally across components as they are built, or as a dedicated parallel effort.

## Implementation Strategy

The implementation will follow an MVP-first, incremental delivery approach.
- **MVP Scope**: Focus on completing **User Story 1: Chat Interface and API Integration**. This provides core chat functionality and a demonstrable product.
- **Incremental Delivery**: Subsequent user stories (Chat History, User Settings, Styling) will be integrated in follow-up iterations, building upon the core MVP. This allows for continuous feedback and reduces time-to-market for essential features.

## Final Polish & Cross-Cutting Concerns

- [X] T023 Implement comprehensive error handling and loading states in `frontend/app/(chat)/page.tsx`, `frontend/services/chatService.ts`, `frontend/components/**/*.tsx`
- [X] T024 Ensure accessibility (ARIA labels, keyboard navigation) in `frontend/components/**/*.tsx`
- [X] T025 Add basic unit tests for critical components and services (Jest/RTL) in `frontend/tests/**/*.test.ts` (or `.tsx`)
- [X] T026 Perform linting and code formatting across the project in `frontend/.eslintrc.js`, `frontend/prettier.config.js`
- [X] T027 Update `README.md` with setup, configuration, and usage instructions in `frontend/README.md`
