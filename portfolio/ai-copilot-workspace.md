# AI Copilot Workspace

uk: AI Copilot Workspace
en: AI Copilot Workspace
order: 6
skills: typescript 2, nextjs 2, ai-sdk-ui 2, fullstack-ai-integration 2, ai-ux 1, llm-apis 2, tool-calling 1, structured-output 1, rag-pipelines 1, llm-cost-latency 1, backend-api 2, docker-ci 1, api-design 2

## Description

uk: Веб-застосунок на Next.js, де команда працює з AI-асистентом над своїми документами: streaming-чат з джерелами у відповідях, tool calling з результатами у вигляді інтерактивних компонентів (таблиці, графіки, картки), завантаження файлів, історія розмов і feedback на кожну відповідь. LLM-логіка й RAG живуть у Python-бекенді, а фронтенд отримує типізований streaming через SSE. Стек: TypeScript, Next.js, Vercel AI SDK, Zod, Python, FastAPI, Strawberry GraphQL, PostgreSQL, pgvector.
en: A Next.js web app where a team works with an AI assistant over its own documents: a streaming chat with sources in the answers, tool calling whose results render as interactive components (tables, charts, cards), file upload, conversation history and feedback on every answer. LLM logic and RAG live in a Python backend, and the frontend receives a typed stream over SSE. Stack: TypeScript, Next.js, Vercel AI SDK, Zod, Python, FastAPI, Strawberry GraphQL, PostgreSQL, pgvector.

## Requirements

- uk: Streaming-відповіді з можливістю зупинити генерацію
  en: Streaming answers with a way to stop generation
- uk: Відповіді з клікабельними джерелами
  en: Answers with clickable sources
- uk: Generative UI: результати tool calls рендеряться як компоненти
  en: Generative UI: tool call results render as components
- uk: Завантаження файлів з прогресом індексації
  en: File upload with indexing progress
- uk: Автентифікація та історія розмов у PostgreSQL
  en: Authentication and conversation history in PostgreSQL
- uk: Feedback, regenerate і редагування повідомлень
  en: Feedback, regenerate and message editing
- uk: Типи API згенеровані з OpenAPI-схеми бекенду
  en: API types generated from the backend OpenAPI schema
- uk: GraphQL API для даних робочого простору (документи, розмови, feedback) з DataLoader і обмеженням складності запитів
  en: A GraphQL API for workspace data (documents, conversations, feedback) with DataLoader and query complexity limits
- uk: Вартість і latency кожної розмови
  en: Cost and latency of every conversation
- uk: E2E-тести ключових сценаріїв через Playwright
  en: E2E tests of the key flows with Playwright
