# Enterprise Knowledge Assistant

uk: Enterprise Knowledge Assistant
en: Enterprise Knowledge Assistant
order: 1
skills: rag-pipelines 2, retrieval-quality 2, eval-pipelines 1, llm-observability 1, backend-api 2, docker-ci 1, messaging-event-driven 2

## Description

uk: Асистент, що відповідає на питання за корпоративними документами: завантаження PDF, DOCX і Markdown, асинхронна індексація, RAG з hybrid retrieval і reranking, відповіді з джерелами, ізоляція даних між tenants, оцінка якості та tracing. Стек: Python, FastAPI, PostgreSQL, pgvector, Redis, Amazon SQS/SNS (LocalStack), OpenAI, LangChain.
en: An assistant that answers questions over company documents: PDF, DOCX and Markdown upload, asynchronous indexing, RAG with hybrid retrieval and reranking, answers with sources, data isolation between tenants, quality evaluation and tracing. Stack: Python, FastAPI, PostgreSQL, pgvector, Redis, Amazon SQS/SNS (LocalStack), OpenAI, LangChain.

## Requirements

- uk: Завантаження PDF, DOCX і Markdown
  en: PDF, DOCX and Markdown upload
- uk: Асинхронна індексація
  en: Asynchronous indexing
- uk: Індексація через SQS/SNS (LocalStack): transactional outbox, ідемпотентні consumers і DLQ з redrive
  en: Indexing through SQS/SNS (LocalStack): a transactional outbox, idempotent consumers and a DLQ with redrive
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
