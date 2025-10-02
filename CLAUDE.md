# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Frontend (React/TypeScript)
- **Build**: `npm run build` - Builds the React frontend using Webpack
- **Development**: `npx concurrently "npm run build -- --watch" "uv run uvicorn app:app --host 0.0.0.0 --port 8000 --reload"` - Runs both frontend build in watch mode and backend server with hot reload

### Backend (Python/FastAPI)
- **Run server**: `uv run uvicorn app:app --host 0.0.0.0 --port 8000 --reload`
- **Run tests**: `uv run pytest` - Runs tests using pytest
- **Single test**: `uv run pytest test_chat.py::test_beurre_monte_knowledge` - Run specific test

### Environment Setup
- Python dependencies are managed with `uv` and defined in `pyproject.toml`
- Node.js dependencies in `package.json`
- Environment variables required: `LLM_MODEL`, `LLM_BASE_URL`, `LLM_API_KEY`

## Architecture Overview

### Backend Structure
- **app.py**: FastAPI application entry point with chat API endpoints
  - `/api/chat` - Main chat endpoint using AI SDK streaming protocol
  - `/api/json-stream` - Event streaming endpoint for structured data
  - Serves static files from `dist/` directory
- **chat.py**: Core chat functionality using Pydantic AI
  - Uses OpenAI-compatible API with configurable base URL
  - Maintains conversation history globally
  - Implements streaming responses with tool support
- **events.py**: Pydantic models for type-safe data contracts
  - Defines AI SDK message formats and event structures
  - Uses discriminated unions for polymorphic event types

### Frontend Structure
- **src/App.tsx**: Main React component with dual functionality:
  - Chat interface using `@ai-sdk/react`
  - Stream renderer for JSON events demo
- **src/Chat.tsx**: Chat component using AI SDK's `useChat` hook
  - Handles streaming messages with proper TypeScript types
  - Styled with CSS classes for chat interface

### Key Technologies
- **Backend**: FastAPI, Pydantic AI, Pydantic models, OpenAI-compatible APIs
- **Frontend**: React 18, TypeScript, AI SDK React, Webpack
- **Testing**: pytest with deepeval for LLM evaluation using custom metrics
- **Type Safety**: Shared type definitions between Python (Pydantic) and TypeScript

### Data Flow
1. Frontend sends messages via AI SDK to `/api/chat`
2. Backend extracts last user message and streams response via Pydantic AI
3. Conversation history maintained server-side
4. Response formatted according to AI SDK streaming protocol
5. Frontend receives and displays streaming chunks in real-time

### Type Generation
The codebase uses Pydantic models in `events.py` that can be converted to TypeScript types using `pydantic-to-typescript` for type safety across the stack.