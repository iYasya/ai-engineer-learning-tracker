# AI Business Automation Agent

uk: AI Business Automation Agent
en: AI Business Automation Agent
order: 2
skills: agent-architecture 2, agent-memory 1, mcp 2, tool-calling 2, llm-cost-latency 1, backend-api 2, docker-ci 1

## Description

uk: Агент, що виконує багатокрокові бізнес-операції в CRM: працює на LangGraph, отримує доступ до CRM через власний MCP server, просить підтвердження людини, зберігає стан між кроками, відновлюється після помилок, веде audit log і контролює вартість. Стек: Python, FastAPI, LangGraph, MCP, PostgreSQL, Redis, OpenAI.
en: An agent that carries out multi-step business operations in a CRM: built on LangGraph, it reaches the CRM through its own MCP server, asks a human for approval, keeps state between steps, recovers from errors, writes an audit log and controls cost. Stack: Python, FastAPI, LangGraph, MCP, PostgreSQL, Redis, OpenAI.

## Requirements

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
