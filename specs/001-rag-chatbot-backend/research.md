# Research: RAG Chatbot Backend

This document records the research findings for the RAG Chatbot Backend feature.

## Research Tasks

### 1. Claude Subagents/SDK

**Task**: Research "Claude Subagents" and any associated Python SDKs for integrating reusable skills into the RAG chatbot, as mentioned in the feature specification.

**Findings**:

*   The official SDK is the **Claude Agent SDK for Python**, developed by Anthropic.
*   It can be installed via `pip install claude-agent-sdk` and requires Python 3.10+.
*   The SDK directly supports the concept of **subagents**, which can be defined in Markdown files or programmatically. This aligns perfectly with the requirement for "reusable intelligence" and "predefined skills."
*   It provides a rich feature set for building agents, including:
    *   **Custom Tool Definition**: Allows extending Claude's capabilities with custom Python functions. This is ideal for creating "skills."
    *   **Permission Control**: Fine-grained control over the tools Claude can use.
    *   **Asynchronous Support**: Built with an async-first approach.
    *   **Context Management**: Handles context automatically to prevent overflow.
*   This SDK appears to be the correct and most robust solution for implementing the optional advanced features described in the specification.

### 2. Scale and Scope

**Task**: Determine the expected initial user base size and data volume to inform database and infrastructure decisions.

**Findings**:

*   This information is not available in the provided specification and requires input from the product owner or user.
*   **Recommendation**: For the initial implementation, we will assume a small to medium scale:
    *   **Users**: ~100-1000 active users.
    *   **Data Volume**: A few gigabytes of text data for the RAG system.
    *   **Concurrency**: The spec mentions 50 concurrent requests, which will be the target.
*   The architecture should be designed to be scalable, but the initial infrastructure will be provisioned for this estimated load. This decision should be revisited if the expected load changes.

### 3. OpenAI Agents SDK

**Task**: Investigate the "OpenAI Agents SDK" mentioned in the spec. Determine if this is a specific library or a general reference to using the OpenAI API for agent-like behavior.

**Findings**:

*   There is an official Python framework called **openai-agents** designed for building agentic AI applications.
*   It can be installed via `pip install openai-agents`.
*   It provides a structured way to build agents by combining LLMs with tools and a coordination layer.
*   Key features include:
    *   **Agent Loop**: A built-in mechanism that orchestrates the interaction between the LLM and tools.
    *   **Function Tools**: Easily convert Python functions into tools the agent can use.
    *   **Provider Agnostic**: It supports OpenAI models as well as over 100 other LLMs.
*   This SDK seems well-suited for the core requirement of generating answers based on the provided text, as it formalizes the process of creating an "agent" that can use tools (e.g., a tool to read the provided text).
