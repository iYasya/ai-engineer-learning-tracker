# Rails AI Features

uk: Rails AI Features
en: Rails AI Features
order: 7
skills: llm-apis 1, structured-output 2, tool-calling 2, embeddings 2, rag-pipelines 1, llm-reliability 2, llm-cost-latency 1, eval-pipelines 1, prompt-injection 1, sql-postgres 1, docker-ci 1

## Description

uk: AI-фічі всередині звичайного Rails-застосунку (helpdesk або CRM): семантичний пошук по записах, автоматичний triage звернень зі structured output, асистент з tool calling над моделями застосунку і streaming-відповіді в UI. LLM-виклики йдуть через Sidekiq з retries, rate limits та idempotency, вартість рахується по акаунту, а якість перевіряється evals у RSpec. Показує, як принести AI в існуючий Ruby-продукт без переписування на Python. Стек: Ruby on Rails, ruby_llm або langchainrb, neighbor, PostgreSQL + pgvector, Sidekiq, Redis, Hotwire.
en: AI features inside a regular Rails app (a helpdesk or CRM): semantic search over records, automatic ticket triage with structured output, an assistant with tool calling over the app's models, and streaming answers in the UI. LLM calls run through Sidekiq with retries, rate limits and idempotency, cost is tracked per account, and quality is checked with evals in RSpec. Shows how to bring AI into an existing Ruby product without a rewrite in Python. Stack: Ruby on Rails, ruby_llm or langchainrb, neighbor, PostgreSQL + pgvector, Sidekiq, Redis, Hotwire.

## Requirements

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
