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
- uk: Демонстрація роботи: hosted demo (наприклад, Hugging Face Spaces, Vercel або Fly.io) або відеозапис
  en: A demo of the system working: a hosted demo (for example on Hugging Face Spaces, Vercel or Fly.io) or a video recording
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
skills: rag-pipelines, retrieval-quality, eval-pipelines, llm-observability, backend-api, docker-ci, messaging-event-driven

### Description

uk: Асистент, що відповідає на питання за корпоративними документами: завантаження PDF, DOCX і Markdown, асинхронна індексація, RAG з hybrid retrieval і reranking, відповіді з джерелами, ізоляція даних між tenants, оцінка якості та tracing. Стек: Python, FastAPI, PostgreSQL, pgvector, Redis, Amazon SQS/SNS (LocalStack), OpenAI, LangChain.
en: An assistant that answers questions over company documents: PDF, DOCX and Markdown upload, asynchronous indexing, RAG with hybrid retrieval and reranking, answers with sources, data isolation between tenants, quality evaluation and tracing. Stack: Python, FastAPI, PostgreSQL, pgvector, Redis, Amazon SQS/SNS (LocalStack), OpenAI, LangChain.

### Requirements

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

## Project: llm-platform-gateway

uk: LLM Platform Gateway
en: LLM Platform Gateway
skills: llm-gateway, guardrails, prompt-injection, llm-data-privacy, eval-pipelines, llm-observability, llm-release-management, llm-cost-latency, docker-ci, api-design

### Description

uk: Сервіс між застосунками та LLM-провайдерами з єдиним API для різних моделей: routing і fallback між провайдерами, кешування, rate limits і бюджет на tenant, guardrails (prompt injection, PII redaction), tracing з вартістю та latency кожного запиту. Набір eval проганяється в CI при зміні prompt чи моделі й блокує реліз при регресії. Стек: Python, FastAPI, gRPC, PostgreSQL, Redis, LiteLLM або власний adapter, Langfuse, GitHub Actions.
en: A service between applications and LLM providers with one API for different models: routing and fallback between providers, caching, rate limits and a budget per tenant, guardrails (prompt injection, PII redaction), tracing with the cost and latency of every request. An eval suite runs in CI when a prompt or model changes and blocks the release on a regression. Stack: Python, FastAPI, gRPC, PostgreSQL, Redis, LiteLLM or an own adapter, Langfuse, GitHub Actions.

### Requirements

- uk: Єдиний API для щонайменше двох LLM-провайдерів
  en: One API for at least two LLM providers
- uk: Внутрішній gRPC API зі streaming-відповідями, deadlines і `buf breaking` у CI поруч з OpenAI-сумісним REST
  en: An internal gRPC API with streaming responses, deadlines and `buf breaking` in CI next to the OpenAI-compatible REST API
- uk: Routing і fallback між провайдерами
  en: Routing and fallback between providers
- uk: Кешування відповідей
  en: Response caching
- uk: Rate limits і бюджет на tenant
  en: Rate limits and a budget per tenant
- uk: Захист від prompt injection
  en: Prompt injection protection
- uk: PII redaction у запитах і логах
  en: PII redaction in requests and logs
- uk: Tracing з вартістю та latency кожного запиту
  en: Tracing with the cost and latency of every request
- uk: Eval suite у CI, що блокує реліз при регресії
  en: An eval suite in CI that blocks the release on a regression

## Project: document-intelligence-pipeline

uk: Document Intelligence Pipeline
en: Document Intelligence Pipeline
skills: document-parsing, vision-language-models, structured-output, peft-lora, fine-tuning-data, model-serving, quantization, eval-design, data-quality

### Description

uk: Pipeline, що витягує поля зі сканів рахунків або договорів у structured output з валідацією. Порівнює два підходи: API-модель і власну малу модель, дотреновану через LoRA та розгорнуту на vLLM з quantization, за якістю, вартістю й latency. Має розмічений golden dataset, eval точності по кожному полю та моніторинг якості на нових документах. Стек: Python, FastAPI, PostgreSQL, Hugging Face Transformers, PEFT, vLLM, OpenAI.
en: A pipeline that extracts fields from scanned invoices or contracts into validated structured output. It compares two approaches, an API model and an own small model fine-tuned with LoRA and served on vLLM with quantization, by quality, cost and latency. It has a labelled golden dataset, per-field accuracy eval and quality monitoring on new documents. Stack: Python, FastAPI, PostgreSQL, Hugging Face Transformers, PEFT, vLLM, OpenAI.

### Requirements

- uk: Парсинг сканів через OCR або VLM
  en: Scan parsing with OCR or a VLM
- uk: Structured output з валідацією полів
  en: Structured output with field validation
- uk: Розмічений golden dataset
  en: A labelled golden dataset
- uk: Мала модель, дотренована через LoRA
  en: A small model fine-tuned with LoRA
- uk: Serving на vLLM з quantization
  en: Serving on vLLM with quantization
- uk: Порівняння API-моделі та власної за якістю, вартістю й latency
  en: A comparison of the API model and the own model by quality, cost and latency
- uk: Eval точності по кожному полю
  en: Per-field accuracy eval
- uk: Моніторинг якості на нових документах
  en: Quality monitoring on new documents

## Project: ai-creative-studio

uk: AI Creative Studio
en: AI Creative Studio
skills: image-generation, video-generation, vision-language-models, model-serving, eval-design, llm-cost-latency, backend-api, docker-ci

### Description

uk: Сервіс, що з брифу й фото товару генерує рекламні креативи: зображення сцен зі збереженим товаром, з них короткі відео через image-to-video і варіанти під формати 1:1, 4:5 і 9:16. Генерації йдуть через чергу на GPU workers з fallback на hosted API, VLM автоматично перевіряє креативи на дефекти й відповідність брифу, а для кожного креативу рахується вартість. Стек: Python, FastAPI, PostgreSQL, Redis, diffusers, S3-сумісне сховище, OpenAI.
en: A service that turns a brief and a product photo into ad creatives: scene images that keep the product intact, short videos made from them with image-to-video, and variants for the 1:1, 4:5 and 9:16 formats. Generations run through a queue on GPU workers with a fallback to a hosted API, a VLM checks every creative for defects and brief adherence, and the cost of every creative is tracked. Stack: Python, FastAPI, PostgreSQL, Redis, diffusers, S3-compatible storage, OpenAI.

### Requirements

- uk: Генерація зображень сцен зі збереженими пікселями товару
  en: Scene image generation that keeps the product pixels intact
- uk: Image-to-video для коротких кліпів
  en: Image-to-video for short clips
- uk: Варіанти під формати 1:1, 4:5 і 9:16
  en: Variants for the 1:1, 4:5 and 9:16 formats
- uk: Черга задач на GPU workers з fallback на hosted API
  en: A job queue on GPU workers with a fallback to a hosted API
- uk: Автоматична перевірка креативів через VLM, зокрема незмінність товару в кадрах відео
  en: Automatic creative review with a VLM, including product fidelity in video frames
- uk: Відтворюваність: модель, revision, seed і параметри для кожного креативу
  en: Reproducibility: model, revision, seed and parameters for every creative
- uk: Safety-фільтри та C2PA-маркування AI-контенту
  en: Safety filters and C2PA labelling of AI content
- uk: Облік вартості й latency кожного креативу
  en: Cost and latency tracking for every creative

## Project: ai-copilot-workspace

uk: AI Copilot Workspace
en: AI Copilot Workspace
skills: typescript, nextjs, ai-sdk-ui, fullstack-ai-integration, ai-ux, llm-apis, tool-calling, structured-output, rag-pipelines, llm-cost-latency, backend-api, docker-ci, api-design

### Description

uk: Веб-застосунок на Next.js, де команда працює з AI-асистентом над своїми документами: streaming-чат з джерелами у відповідях, tool calling з результатами у вигляді інтерактивних компонентів (таблиці, графіки, картки), завантаження файлів, історія розмов і feedback на кожну відповідь. LLM-логіка й RAG живуть у Python-бекенді, а фронтенд отримує типізований streaming через SSE. Стек: TypeScript, Next.js, Vercel AI SDK, Zod, Python, FastAPI, Strawberry GraphQL, PostgreSQL, pgvector.
en: A Next.js web app where a team works with an AI assistant over its own documents: a streaming chat with sources in the answers, tool calling whose results render as interactive components (tables, charts, cards), file upload, conversation history and feedback on every answer. LLM logic and RAG live in a Python backend, and the frontend receives a typed stream over SSE. Stack: TypeScript, Next.js, Vercel AI SDK, Zod, Python, FastAPI, Strawberry GraphQL, PostgreSQL, pgvector.

### Requirements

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

## Project: rails-ai-features

uk: Rails AI Features
en: Rails AI Features
skills: llm-apis, structured-output, tool-calling, embeddings, rag-pipelines, llm-reliability, llm-cost-latency, eval-pipelines, prompt-injection, sql-postgres, docker-ci

### Description

uk: AI-фічі всередині звичайного Rails-застосунку (helpdesk або CRM): семантичний пошук по записах, автоматичний triage звернень зі structured output, асистент з tool calling над моделями застосунку і streaming-відповіді в UI. LLM-виклики йдуть через Sidekiq з retries, rate limits та idempotency, вартість рахується по акаунту, а якість перевіряється evals у RSpec. Показує, як принести AI в існуючий Ruby-продукт без переписування на Python. Стек: Ruby on Rails, ruby_llm або langchainrb, neighbor, PostgreSQL + pgvector, Sidekiq, Redis, Hotwire.
en: AI features inside a regular Rails app (a helpdesk or CRM): semantic search over records, automatic ticket triage with structured output, an assistant with tool calling over the app's models, and streaming answers in the UI. LLM calls run through Sidekiq with retries, rate limits and idempotency, cost is tracked per account, and quality is checked with evals in RSpec. Shows how to bring AI into an existing Ruby product without a rewrite in Python. Stack: Ruby on Rails, ruby_llm or langchainrb, neighbor, PostgreSQL + pgvector, Sidekiq, Redis, Hotwire.

### Requirements

- uk: Семантичний і hybrid пошук по записах через neighbor і pgvector
  en: Semantic and hybrid search over records with neighbor and pgvector
- uk: Triage звернень зі structured output, провалідованим схемою
  en: Ticket triage with schema-validated structured output
- uk: Асистент з tool calling над моделями застосунку з перевіркою прав користувача
  en: An assistant with tool calling over the app's models that checks user permissions
- uk: Streaming-відповіді через Turbo Streams
  en: Streaming answers through Turbo Streams
- uk: LLM-задачі в Sidekiq з retries, rate limits та idempotency
  en: LLM jobs in Sidekiq with retries, rate limits and idempotency
- uk: Облік токенів і вартості по акаунту
  en: Token and cost tracking per account
- uk: Evals у RSpec на golden set, що запускаються в CI
  en: Evals in RSpec on a golden set that run in CI
- uk: Захист від prompt injection через вміст записів
  en: Protection against prompt injection through record content

## Project: voice-support-agent

uk: Voice Support Agent
en: Voice Support Agent
skills: realtime-voice, speech-to-text, text-to-speech, audio-basics, tool-calling, llm-cost-latency, eval-design, llm-data-privacy, async-python, backend-api, docker-ci

### Description

uk: Голосовий агент першої лінії підтримки, що відповідає на дзвінки по телефону та у браузері: розпізнає намір, через tools перевіряє статус замовлення чи створює звернення, а за потреби передає дзвінок оператору разом із коротким підсумком. Після кожного дзвінка запис транскрибується з мітками спікерів, з транскрипту витягується structured summary, а latency, вартість і результат дзвінка видно на дашборді. Порівнює chained pipeline (STT → LLM → TTS) і speech-to-speech модель за latency, вартістю та успішністю сценаріїв. Стек: Python, FastAPI, Pipecat або LiveKit Agents, Twilio, Deepgram або faster-whisper, PostgreSQL, Redis, OpenAI.
en: A first-line support voice agent that answers calls over the phone and in the browser: it recognises the intent, checks an order status or opens a ticket through tools, and hands the call to a human agent with a short summary when needed. After every call the recording is transcribed with speaker labels, a structured summary is extracted from the transcript, and latency, cost and call outcome are shown on a dashboard. It compares a chained pipeline (STT → LLM → TTS) with a speech-to-speech model by latency, cost and scenario success. Stack: Python, FastAPI, Pipecat or LiveKit Agents, Twilio, Deepgram or faster-whisper, PostgreSQL, Redis, OpenAI.

### Requirements

- uk: Дзвінки по телефону (SIP або Twilio) і в браузері (WebRTC) з однією бізнес-логікою
  en: Calls over the phone (SIP or Twilio) and in the browser (WebRTC) with one set of business logic
- uk: Tools для статусу замовлення і створення звернення з перевіркою, що абонент має доступ до даних
  en: Tools for order status and ticket creation that check the caller is allowed to see the data
- uk: Barge-in: перебивання зупиняє відтворення, а в історії лишається лише прозвучена частина
  en: Barge-in: an interruption stops playback, and the history keeps only the part that was played
- uk: Передача дзвінка оператору з підсумком розмови
  en: Handoff to a human agent with a summary of the conversation
- uk: Latency від кінця мовлення до першого звуку агента з p50/p95 по етапах на дашборді
  en: Latency from the end of user speech to the agent's first audio, with p50/p95 per stage on a dashboard
- uk: Порівняння chained pipeline і speech-to-speech моделі за latency, вартістю та успішністю сценаріїв
  en: A comparison of the chained pipeline and a speech-to-speech model by latency, cost and scenario success
- uk: Пост-обробка дзвінка: транскрипт із мітками спікерів і structured summary, WER виміряний на розміченому наборі
  en: Post-call processing: a transcript with speaker labels and a structured summary, with WER measured on a labelled set
- uk: 20+ автоматичних сценаріїв із синтезованим голосом, успіх перевіряється за фінальним станом у БД
  en: 20+ automated scenarios with a synthesised voice, with success checked by the final state in the DB
- uk: Маскування PII у транскриптах і логах та політика зберігання записів
  en: PII masking in transcripts and logs, and a retention policy for recordings
- uk: Вартість кожного дзвінка в розрізі STT, LLM і TTS
  en: The cost of every call broken down by STT, LLM and TTS
