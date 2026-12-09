# Portfolio

## Common requirements

- uk: Окремий GitHub repository
  en: A separate GitHub repository
- uk: Якісний README англійською
  en: A high-quality README in English
- uk: Architecture diagram
  en: An architecture diagram
- uk: Запуск через Docker Compose
  en: Runs with Docker Compose
- uk: `.env.example` без секретів
  en: An `.env.example` with no secrets
- uk: Unit та integration tests
  en: Unit and integration tests
- uk: Демонстрація роботи
  en: A demo of the system working
- uk: Опис обмежень та trade-offs
  en: A description of limitations and trade-offs

## Job search

- uk: Підготовлено CV англійською
  en: CV in English is ready
- uk: Підготовлено GitHub-профіль
  en: GitHub profile is ready
- uk: Проведено щонайменше 2 mock interviews
  en: At least 2 mock interviews done
- uk: Відібрано релевантні вакансії Middle AI Engineer
  en: Relevant Middle AI Engineer vacancies shortlisted
- uk: Почато відгуки на вакансії
  en: Started applying to vacancies
- uk: Можу захистити архітектуру власного проєкту перед Senior Engineer
  en: Can defend the architecture of my own project before a Senior Engineer

## Project: enterprise-knowledge-assistant

uk: Enterprise Knowledge Assistant
en: Enterprise Knowledge Assistant
skills: rag-pipelines, retrieval-quality, eval-pipelines, llm-observability, backend-api, docker-ci

### Description

uk: Асистент, що відповідає на питання за корпоративними документами: завантаження PDF, DOCX і Markdown, асинхронна індексація, RAG з hybrid retrieval і reranking, відповіді з джерелами, ізоляція даних між tenants, оцінка якості та tracing. Стек: Python, FastAPI, PostgreSQL, pgvector, Redis, OpenAI, LangChain.
en: An assistant that answers questions over company documents: PDF, DOCX and Markdown upload, asynchronous indexing, RAG with hybrid retrieval and reranking, answers with sources, data isolation between tenants, quality evaluation and tracing. Stack: Python, FastAPI, PostgreSQL, pgvector, Redis, OpenAI, LangChain.

### Requirements

- uk: Завантаження PDF, DOCX і Markdown
  en: PDF, DOCX and Markdown upload
- uk: Асинхронна індексація
  en: Asynchronous indexing
- uk: RAG з hybrid retrieval
  en: RAG with hybrid retrieval
- Reranking
- uk: Multi-tenant support
  en: Multi-tenant support
- uk: Відповіді з джерелами
  en: Answers with sources
- uk: Evaluation pipeline
  en: An evaluation pipeline
- uk: Tracing у Langfuse
  en: Langfuse tracing
- uk: Authentication та authorization
  en: Authentication and authorization

## Project: ai-business-automation-agent

uk: AI Business Automation Agent
en: AI Business Automation Agent
skills: agent-architecture, agent-memory, mcp, tool-calling, llm-cost-latency, backend-api, docker-ci

### Description

uk: Агент, що виконує багатокрокові бізнес-операції в CRM: працює на LangGraph, отримує доступ до CRM через власний MCP server, просить підтвердження людини, зберігає стан між кроками, відновлюється після помилок, веде audit log і контролює вартість. Стек: Python, FastAPI, LangGraph, MCP, PostgreSQL, Redis, OpenAI.
en: An agent that carries out multi-step business operations in a CRM: built on LangGraph, it reaches the CRM through its own MCP server, asks a human for approval, keeps state between steps, recovers from errors, writes an audit log and controls cost. Stack: Python, FastAPI, LangGraph, MCP, PostgreSQL, Redis, OpenAI.

### Requirements

- uk: AI agent на LangGraph
  en: An AI agent built with LangGraph
- uk: Інтеграція з CRM
  en: CRM integration
- MCP server
- uk: Багатокрокові операції
  en: Multi-step operations
- Human approval
- uk: Persistent state
  en: Persistent state
- uk: Error recovery
  en: Error recovery
- uk: Audit logging
  en: Audit logging
- uk: Cost control
  en: Cost control
