# LLM Platform Gateway

uk: LLM Platform Gateway
en: LLM Platform Gateway
order: 3
skills: llm-gateway 2, guardrails 1, prompt-injection 2, llm-data-privacy 2, eval-pipelines 2, llm-observability 1, llm-release-management 1, llm-cost-latency 1, docker-ci 1, api-design 2

## Description

uk: Сервіс між застосунками та LLM-провайдерами з єдиним API для різних моделей: routing і fallback між провайдерами, кешування, rate limits і бюджет на tenant, guardrails (prompt injection, PII redaction), tracing з вартістю та latency кожного запиту. Набір eval проганяється в CI при зміні prompt чи моделі й блокує реліз при регресії. Стек: Python, FastAPI, gRPC, PostgreSQL, Redis, LiteLLM або власний adapter, Langfuse, GitHub Actions.
en: A service between applications and LLM providers with one API for different models: routing and fallback between providers, caching, rate limits and a budget per tenant, guardrails (prompt injection, PII redaction), tracing with the cost and latency of every request. An eval suite runs in CI when a prompt or model changes and blocks the release on a regression. Stack: Python, FastAPI, gRPC, PostgreSQL, Redis, LiteLLM or an own adapter, Langfuse, GitHub Actions.

## Requirements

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
