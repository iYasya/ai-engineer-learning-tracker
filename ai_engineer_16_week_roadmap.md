# AI Engineer Learning Roadmap

## Senior Ruby Backend Developer → Middle Applied AI / LLM Engineer

**Тривалість:** 16 тижнів\
**Навантаження:** 40 годин на тиждень\
**Загальний бюджет:** 640 годин\
**Ціль:** підготуватися до співбесід на Middle Applied AI / LLM Engineer
та зібрати портфоліо з production-oriented AI-проєктів.

> План розрахований на розробника з Senior-рівнем Ruby/Backend, базовими
> знаннями Python та практичним досвідом SQL, API, тестування й
> архітектури сервісів. Backend-фундамент не вивчаємо з нуля ---
> фокусуємося на Python та AI-специфічних компетенціях.

------------------------------------------------------------------------

## Як користуватися планом

-   [ ] Перед початком тижня переглянути цілі та розподілити 40 годин.
-   [ ] Позначати завдання чекбоксами після фактичного виконання.
-   [ ] Наприкінці тижня пройти критерії перевірки.
-   [ ] Записати фактично витрачені години та висновки.
-   [ ] Не вважати тему завершеною лише після перегляду курсу: потрібна
    практична реалізація.
-   [ ] Зберігати код, експерименти та README у GitHub.

### Статуси

-   `Not started` --- не почато.
-   `In progress` --- у роботі.
-   `Blocked` --- є блокер.
-   `Done` --- критерії завершення виконані.

### Трекер прогресу

  Метрика                                      Значення
  ------------------------------- ---------------------
  Заплановано годин                                 640
  Фактично витрачено годин                            0
  Завершено тижнів                               0 / 16
  Завершено практичних проєктів                   0 / 3
  Поточний етап                     Python fundamentals

Оновлюй значення в міру проходження плану.

------------------------------------------------------------------------

# 1. Цільовий технологічний стек

  -----------------------------------------------------------------------
  Категорія               Основні технології      Пріоритет
  ----------------------- ----------------------- -----------------------
  Мова                    Python 3, typing,       Обов'язково
                          asyncio                 

  Backend                 FastAPI, Pydantic,      Обов'язково
                          SQLAlchemy              

  Testing                 pytest, mocking,        Обов'язково
                          integration tests       

  LLM                     OpenAI API, Anthropic   Обов'язково
                          API                     

  Orchestration           LangChain, LangGraph    Обов'язково

  RAG                     Embeddings, hybrid      Обов'язково
                          search, reranking       

  Database                PostgreSQL, pgvector    Обов'язково

  Cache / jobs            Redis, background       Бажано
                          workers                 

  Agents protocol         MCP                     Обов'язково

  Evaluation              Ragas, Langfuse,        Обов'язково
                          LLM-as-a-Judge          

  Security                OWASP GenAI guidance    Обов'язково

  Infrastructure          Docker, Docker Compose, Обов'язково
                          GitHub Actions          

  Observability           OpenTelemetry, Langfuse Бажано

  ML fundamentals         NumPy, Pandas, Hugging  Основи
                          Face, PyTorch basics    
  -----------------------------------------------------------------------

**Не є пріоритетом у цих 16 тижнях:** глибокий PyTorch, тренування
власних LLM, fine-tuning/LoRA, Kubernetes на поглибленому рівні, Spark
та складні data platforms.

------------------------------------------------------------------------

# 2. Розподіл 640 годин

  Напрям                                               Години
  ------------------------------------------------- ---------
  Python та ML fundamentals                                80
  LLM Engineering                                          80
  RAG Engineering                                         120
  AI Agents та MCP                                        120
  Evaluation та Security                                   40
  Infrastructure та Deployment                             40
  Portfolio та Interview Preparation                       80
  Інші практичні вправи, повторення та інтеграція          80
  **Разом**                                           **640**

Рекомендований типовий тиждень:

  Активність                             Години
  ------------------------------------ --------
  Документація та курси                       8
  Практичне програмування                    20
  Архітектура та технічні статті              4
  Тести та code review                        4
  Повторення й interview preparation          4
  **Разом**                              **40**

------------------------------------------------------------------------

# 3. Детальний план на 16 тижнів

## Етап 1 --- Python для Backend Engineer

## Тиждень 1 --- Python language, typing та asyncio

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Python syntax, collections, comprehensions.
-   [ ] Functions, closures, decorators.
-   [ ] Classes, inheritance, dataclasses.
-   [ ] Type hints, generics, Protocol.
-   [ ] Iterators та generators.
-   [ ] Context managers.
-   [ ] Exceptions.
-   [ ] Async/await, asyncio, tasks, semaphores.
-   [ ] Virtual environments та dependency management.

### Матеріали

-   [Python Tutorial](https://docs.python.org/3/tutorial/) --- розділи
    3--10 та 12.
-   [Python typing](https://docs.python.org/3/library/typing.html).
-   [Python asyncio](https://docs.python.org/3/library/asyncio.html).
-   [Real Python --- Async IO](https://realpython.com/async-io-python/).

### Практичне завдання

Створити асинхронний HTTP-клієнт:

-   [ ] Приймає список URL.
-   [ ] Виконує запити паралельно.
-   [ ] Обмежує кількість одночасних запитів.
-   [ ] Має timeout та retry.
-   [ ] Обробляє помилки.
-   [ ] Збирає статистику часу виконання.
-   [ ] Має unit tests.

**Технології:** `httpx`, `asyncio`, `pytest`.

### Критерії завершення

-   [ ] Можу пояснити різницю між `async def` та звичайною функцією.
-   [ ] Розумію concurrency та parallelism.
-   [ ] Можу реалізувати decorator та generator.
-   [ ] Можу типізувати складні структури даних.
-   [ ] Написано щонайменше 15 unit tests.
-   [ ] Код відформатований, типізований та опублікований у GitHub.

------------------------------------------------------------------------

## Тиждень 2 --- Python Backend та архітектура

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] FastAPI routing.
-   [ ] Dependency Injection.
-   [ ] Pydantic models та validation.
-   [ ] Middleware.
-   [ ] Exception handlers.
-   [ ] Lifespan events.
-   [ ] SQLAlchemy 2.0.
-   [ ] Database migrations.
-   [ ] Async database access.
-   [ ] pytest, fixtures, mocking.
-   [ ] Logging та configuration.

### Матеріали

-   [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/).
-   [FastAPI Advanced User
    Guide](https://fastapi.tiangolo.com/advanced/).
-   [Pydantic
    Models](https://docs.pydantic.dev/latest/concepts/models/).
-   [SQLAlchemy Unified
    Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/).
-   [pytest Getting
    Started](https://docs.pytest.org/en/stable/getting-started.html).

### Практичне завдання --- Document Management API

-   [ ] Реєстрація та авторизація користувача.
-   [ ] Завантаження документів.
-   [ ] Зберігання метаданих у PostgreSQL.
-   [ ] CRUD API.
-   [ ] Background processing.
-   [ ] Database migrations.
-   [ ] Docker Compose.
-   [ ] Unit та integration tests.

### Критерії завершення

-   [ ] Зрозуміла структура модулів.
-   [ ] API має OpenAPI documentation.
-   [ ] Є міграції БД.
-   [ ] Є обробка помилок та логування.
-   [ ] Проєкт запускається однією командою.
-   [ ] Тести проходять без залежності від зовнішніх сервісів.

**Результат етапу:** комфортна розробка Python Backend-сервісів.

------------------------------------------------------------------------

## Етап 2 --- Machine Learning та LLM Fundamentals

## Тиждень 3 --- Machine Learning та Neural Networks

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Supervised та Unsupervised Learning.
-   [ ] Classification та Regression.
-   [ ] Features та Labels.
-   [ ] Training, Validation, Test.
-   [ ] Overfitting та Underfitting.
-   [ ] Loss functions.
-   [ ] Gradient Descent.
-   [ ] Precision, Recall, F1.
-   [ ] Confusion Matrix.
-   [ ] Neural Networks.
-   [ ] Backpropagation на концептуальному рівні.

### Матеріали

-   [Google Machine Learning Crash
    Course](https://developers.google.com/machine-learning/crash-course)
    --- Linear Regression, Logistic Regression, Classification,
    Datasets, Neural Networks, Embeddings.
-   [3Blue1Brown --- Neural
    Networks](https://www.3blue1brown.com/topics/neural-networks).
-   [NumPy
    Quickstart](https://numpy.org/doc/stable/user/quickstart.html).
-   [Pandas Getting
    Started](https://pandas.pydata.org/docs/getting_started/index.html).

### Практичне завдання

Побудувати модель класифікації текстів:

-   [ ] Взяти датасет з відгуками.
-   [ ] Підготувати та очистити дані.
-   [ ] Розділити дані на train/test.
-   [ ] Навчити просту classification model.
-   [ ] Виміряти Precision, Recall та F1.
-   [ ] Проаналізувати помилки моделі.

### Критерії завершення

-   [ ] Можу пояснити, навіщо потрібен test dataset.
-   [ ] Розумію overfitting.
-   [ ] Можу пояснити Precision та Recall.
-   [ ] Розумію, чому accuracy може бути оманливою.
-   [ ] Можу описати процес навчання нейромережі.

------------------------------------------------------------------------

## Тиждень 4 --- Transformers та Embeddings

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] NLP fundamentals.
-   [ ] Tokenization.
-   [ ] Word та Sentence Embeddings.
-   [ ] Vector representations.
-   [ ] Cosine Similarity.
-   [ ] Self-Attention.
-   [ ] Multi-Head Attention.
-   [ ] Transformer architecture.
-   [ ] Encoder та Decoder.
-   [ ] Pretraining та Inference.
-   [ ] Context Window.

### Матеріали

-   [Hugging Face NLP
    Course](https://huggingface.co/learn/nlp-course/chapter1/1).
-   [The Illustrated
    Transformer](https://jalammar.github.io/illustrated-transformer/).
-   [Attention Is All You Need](https://arxiv.org/abs/1706.03762).
-   [Sentence Transformers](https://sbert.net/).

### Практичне завдання --- Semantic Search

-   [ ] Завантажити 500--1000 текстових документів.
-   [ ] Отримати embeddings.
-   [ ] Зберегти embeddings локально.
-   [ ] Реалізувати cosine similarity.
-   [ ] Зробити пошук за текстовим запитом.
-   [ ] Порівняти keyword search та semantic search.

### Критерії завершення

-   [ ] Можу пояснити, як текст перетворюється на токени та embeddings.
-   [ ] Розумію базову ідею Attention.
-   [ ] Можу пояснити semantic search.
-   [ ] Можу самостійно реалізувати cosine similarity.

------------------------------------------------------------------------

## Етап 3 --- LLM Engineering

## Тиждень 5 --- LLM APIs та Prompt Engineering

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] LLM inference.
-   [ ] System та user instructions.
-   [ ] Context window.
-   [ ] Temperature та sampling.
-   [ ] Token usage.
-   [ ] Prompt templates.
-   [ ] Few-shot prompting.
-   [ ] Structured Outputs.
-   [ ] JSON Schema.
-   [ ] Pydantic integration.
-   [ ] Streaming.
-   [ ] Conversation state.
-   [ ] Error handling.
-   [ ] Rate limits.

### Матеріали

-   [OpenAI API
    Quickstart](https://developers.openai.com/api/docs/quickstart).
-   [OpenAI Text
    Generation](https://developers.openai.com/api/docs/guides/text).
-   [OpenAI Structured
    Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).
-   [Anthropic Prompt
    Engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview).

### Практичне завдання --- AI Document Extractor

Сервіс приймає текст документа та повертає структуровані дані:

-   [ ] Назва документа.
-   [ ] Дата.
-   [ ] Організація.
-   [ ] Суми.
-   [ ] Контрагенти.
-   [ ] Тип документа.
-   [ ] Обробка невизначеності та відсутніх полів.
-   [ ] Pydantic schema.
-   [ ] Structured Outputs.
-   [ ] Streaming endpoint.
-   [ ] Збереження token usage.
-   [ ] Unit tests.

### Критерії завершення

-   [ ] 50 тестових документів обробляються без порушення схеми.
-   [ ] Некоректні документи обробляються контрольовано.
-   [ ] Є облік токенів та витрат.
-   [ ] Можу пояснити різницю між JSON mode та Structured Outputs.

------------------------------------------------------------------------

## Тиждень 6 --- Function Calling та LLM Integration

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Function Calling.
-   [ ] Tool definitions.
-   [ ] Tool arguments.
-   [ ] Tool execution lifecycle.
-   [ ] Multiple tool calls.
-   [ ] Tool errors.
-   [ ] Tool permissions.
-   [ ] Idempotency.
-   [ ] Retry policies.
-   [ ] Model routing.
-   [ ] Provider abstraction.

### Матеріали

-   [OpenAI Function
    Calling](https://developers.openai.com/api/docs/guides/function-calling).
-   [OpenAI Tools](https://developers.openai.com/api/docs/guides/tools).
-   [OpenAI Python SDK](https://github.com/openai/openai-python).

### Практичне завдання --- CRM Assistant

Реалізувати tools:

-   [ ] `find_customer`
-   [ ] `get_customer_orders`
-   [ ] `get_order_status`
-   [ ] `create_support_ticket`
-   [ ] `search_products`

Додатково:

-   [ ] Валідація аргументів.
-   [ ] Перевірка прав користувача.
-   [ ] Захист від повторного виконання операцій.
-   [ ] Timeout та retry.
-   [ ] Logging кожного tool call.

### Критерії завершення

-   [ ] Асистент виконує багатокрокові сценарії.
-   [ ] Не може виконувати операції без відповідних прав.
-   [ ] Помилки інструментів не руйнують діалог.
-   [ ] Повторний виклик не створює дублікати операцій.

------------------------------------------------------------------------

## Етап 4 --- RAG Engineering

## Тиждень 7 --- Основи RAG

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] RAG architecture.
-   [ ] Document loaders.
-   [ ] Text extraction.
-   [ ] Chunking strategies.
-   [ ] Chunk overlap.
-   [ ] Embedding models.
-   [ ] Vector storage.
-   [ ] Similarity search.
-   [ ] Metadata.
-   [ ] Document lifecycle.
-   [ ] Incremental indexing.

### Матеріали

-   [Microsoft RAG
    Overview](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-overview).
-   [LlamaIndex Documentation](https://docs.llamaindex.ai/).
-   [LangChain
    Retrieval](https://docs.langchain.com/oss/python/langchain/retrieval).
-   [pgvector](https://github.com/pgvector/pgvector).

### Практичне завдання --- Basic RAG

-   [ ] Завантаження Markdown та PDF.
-   [ ] Витягування тексту.
-   [ ] Розбиття на chunks.
-   [ ] Генерація embeddings.
-   [ ] Збереження в PostgreSQL + pgvector.
-   [ ] Semantic retrieval.
-   [ ] Передавання контексту до LLM.
-   [ ] Відповідь із посиланнями на джерела.

### Критерії завершення

-   [ ] Індексується щонайменше 1000 chunks.
-   [ ] Можна повторно індексувати змінені документи.
-   [ ] Є metadata та посилання на джерела.
-   [ ] Система не вигадує джерела для відповідей.

------------------------------------------------------------------------

## Тиждень 8 --- Advanced RAG

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Keyword Search та BM25.
-   [ ] Semantic Search.
-   [ ] Hybrid Search.
-   [ ] Reranking.
-   [ ] Metadata filtering.
-   [ ] Parent-child retrieval.
-   [ ] Multi-query retrieval.
-   [ ] Query expansion.
-   [ ] Query decomposition.
-   [ ] Context compression.
-   [ ] Multi-tenancy.

### Матеріали

-   [Pinecone --- Hybrid
    Search](https://www.pinecone.io/learn/hybrid-search-intro/).
-   [LlamaIndex Documentation](https://docs.llamaindex.ai/).
-   [pgvector Indexing](https://github.com/pgvector/pgvector).
-   [Cohere Rerank](https://docs.cohere.com/docs/rerank-overview).

### Практичне завдання --- Advanced RAG

-   [ ] Реалізувати keyword + vector search.
-   [ ] Додати reranking.
-   [ ] Додати фільтрацію за категорією документа.
-   [ ] Додати фільтрацію за tenant.
-   [ ] Реалізувати query rewriting.
-   [ ] Порівняти різні retrieval strategies.
-   [ ] Задокументувати експеримент мінімум на 50 запитах.

### Критерії завершення

-   [ ] Є baseline semantic search.
-   [ ] Є hybrid search.
-   [ ] Є reranking.
-   [ ] Порівняно Recall@5 та MRR@10.
-   [ ] Є задокументовані результати.
-   [ ] Дані різних користувачів не перетинаються.

------------------------------------------------------------------------

## Тиждень 9 --- RAG Evaluation та Production RAG

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Ground truth datasets.
-   [ ] Retrieval precision та recall.
-   [ ] Context precision.
-   [ ] Context recall.
-   [ ] Faithfulness.
-   [ ] Answer relevance.
-   [ ] Hallucination detection.
-   [ ] LLM-as-a-Judge.
-   [ ] Regression tests.
-   [ ] Tracing.

### Матеріали

-   [Ragas Documentation](https://docs.ragas.io/).
-   [Langfuse Documentation](https://langfuse.com/docs).
-   [OpenAI Evals](https://developers.openai.com/api/docs/guides/evals).

### Практичне завдання --- RAG Evaluation Pipeline

Створити dataset:

-   [ ] 100 питань.
-   [ ] Очікувані відповіді.
-   [ ] Релевантні джерела.
-   [ ] Негативні питання, відповіді на які немає в документах.

Вимірювати:

-   [ ] Retrieval Recall@5.
-   [ ] Context Precision.
-   [ ] Faithfulness.
-   [ ] Answer Relevance.
-   [ ] Вартість запиту.
-   [ ] Latency.

### Критерії завершення

-   [ ] Evaluation запускається автоматично.
-   [ ] Можна порівнювати дві версії RAG.
-   [ ] Є збережені traces.
-   [ ] Зміни retrieval strategy оцінюються метриками.
-   [ ] Є аналіз помилок.

------------------------------------------------------------------------

## Етап 5 --- AI Agents та MCP

## Тиждень 10 --- AI Agents та LangGraph

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Agent vs Workflow.
-   [ ] Agent loop.
-   [ ] State.
-   [ ] Nodes та Edges.
-   [ ] Conditional Edges.
-   [ ] Tool calling.
-   [ ] Planning та execution.
-   [ ] Checkpointing.
-   [ ] Persistence.
-   [ ] Interrupts.
-   [ ] Human-in-the-loop.

### Матеріали

-   [LangGraph
    Overview](https://docs.langchain.com/oss/python/langgraph/overview).
-   [LangGraph
    Tutorials](https://docs.langchain.com/oss/python/langgraph/tutorials).
-   [LangChain Learn](https://docs.langchain.com/oss/python/learn).
-   [Anthropic --- Building Effective
    Agents](https://www.anthropic.com/engineering/building-effective-agents).

### Практичне завдання --- Customer Support Agent

-   [ ] Отримує запит клієнта.
-   [ ] Визначає категорію проблеми.
-   [ ] Шукає інформацію в RAG.
-   [ ] За необхідності перевіряє замовлення через API.
-   [ ] Формує відповідь.
-   [ ] Створює support ticket за потреби.
-   [ ] Запитує підтвердження людини для критичних операцій.

### Критерії завершення

-   [ ] Є state graph.
-   [ ] Стан можна відновити після перезапуску.
-   [ ] Агент використовує декілька tools.
-   [ ] Є контроль циклів та максимальної кількості кроків.
-   [ ] Критичні дії потребують human approval.
-   [ ] Помилки окремого tool не ламають workflow.

------------------------------------------------------------------------

## Тиждень 11 --- Model Context Protocol (MCP)

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] MCP architecture.
-   [ ] Host, Client, Server.
-   [ ] JSON-RPC.
-   [ ] Transports.
-   [ ] Tools.
-   [ ] Resources.
-   [ ] Prompts.
-   [ ] Sampling.
-   [ ] Roots.
-   [ ] Notifications.
-   [ ] Authentication.
-   [ ] Authorization.
-   [ ] Server lifecycle.

### Матеріали

-   [MCP
    Introduction](https://modelcontextprotocol.io/docs/getting-started/intro).
-   [MCP
    Architecture](https://modelcontextprotocol.io/docs/learn/architecture).
-   [MCP Python
    SDK](https://github.com/modelcontextprotocol/python-sdk).
-   [MCP
    Specification](https://modelcontextprotocol.io/specification/latest).

### Практичне завдання --- CRM MCP Server

Tools:

-   [ ] `search_customers`
-   [ ] `get_customer`
-   [ ] `get_orders`
-   [ ] `create_ticket`
-   [ ] `update_ticket`

Resources:

-   [ ] Інформація про клієнта.
-   [ ] Документація CRM.
-   [ ] Статуси замовлень.

Додатково:

-   [ ] Підключити сервер до AI-клієнта.
-   [ ] Перевірити підключення іншим MCP Client.
-   [ ] Реалізувати авторизацію.
-   [ ] Додати обробку помилок.

### Критерії завершення

-   [ ] MCP Server запускається незалежно від AI application.
-   [ ] Інший MCP Client може підключитися.
-   [ ] Tools мають input schemas.
-   [ ] Є обробка помилок.
-   [ ] Є авторизація.
-   [ ] Немає можливості виконувати довільні SQL-запити через MCP.

------------------------------------------------------------------------

## Тиждень 12 --- Advanced Agents та Multi-Agent Systems

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Sequential та parallel agents.
-   [ ] Supervisor architecture.
-   [ ] Agent delegation.
-   [ ] Multi-agent communication.
-   [ ] Short-term та long-term memory.
-   [ ] Context management.
-   [ ] Durable execution.
-   [ ] Retry та recovery.
-   [ ] Human approval.
-   [ ] Agent observability.

### Матеріали

-   [LangGraph Multi-Agent
    Systems](https://docs.langchain.com/oss/python/langgraph/multi-agent).
-   [LangGraph
    Persistence](https://docs.langchain.com/oss/python/langgraph/persistence).
-   [LangGraph
    Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts).
-   [Anthropic --- Multi-Agent Research
    System](https://www.anthropic.com/engineering/multi-agent-research-system).

### Практичне завдання --- Research Agent System

Створити систему з трьох агентів:

-   [ ] Researcher --- збирає інформацію.
-   [ ] Analyst --- аналізує дані.
-   [ ] Writer --- формує звіт.
-   [ ] Supervisor керує виконанням.
-   [ ] Зберігається стан.
-   [ ] Є ліміти виконання.
-   [ ] Є обробка помилок.
-   [ ] Є logging.
-   [ ] Є human approval перед фінальним відправленням звіту.

### Критерії завершення

-   [ ] Є зрозуміла схема взаємодії агентів.
-   [ ] Можна відновити незавершене завдання.
-   [ ] Є контроль вартості та кількості кроків.
-   [ ] Немає нескінченного делегування.
-   [ ] Можна простежити execution trace.
-   [ ] Можу пояснити, чому тут потрібна multi-agent архітектура, а не
    простий workflow.

------------------------------------------------------------------------

## Етап 6 --- Evaluation, Security та Reliability

## Тиждень 13 --- Production AI Quality та Security

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми: Evaluation

-   [ ] Evaluation datasets.
-   [ ] LLM-as-a-Judge.
-   [ ] Agent trajectory evaluation.
-   [ ] Regression testing.
-   [ ] A/B testing.
-   [ ] Human evaluation.

### Теми: Security

-   [ ] Direct Prompt Injection.
-   [ ] Indirect Prompt Injection.
-   [ ] Sensitive Data Disclosure.
-   [ ] Insecure Output Handling.
-   [ ] Excessive Agency.
-   [ ] Tool permission boundaries.
-   [ ] Tenant isolation.
-   [ ] Secrets management.

### Теми: Reliability

-   [ ] Timeouts.
-   [ ] Retries.
-   [ ] Circuit breakers.
-   [ ] Rate limits.
-   [ ] Fallback models.
-   [ ] Idempotency.
-   [ ] Token budgets.

### Матеріали

-   [OWASP GenAI Security Project](https://genai.owasp.org/).
-   [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/).
-   [OpenAI Evals](https://developers.openai.com/api/docs/guides/evals).
-   [Langfuse Evaluation](https://langfuse.com/docs/evaluation).

### Практичне завдання --- Security Audit

Перевірити Customer Support Agent:

-   [ ] Спроба отримати системний prompt.
-   [ ] Спроба отримати дані іншого tenant.
-   [ ] Prompt injection через документ у RAG.
-   [ ] Спроба виконати неавторизовану дію.
-   [ ] Некоректні аргументи tool.
-   [ ] Спроба створити нескінченний цикл.

Після тестів:

-   [ ] Реалізувати захист.
-   [ ] Повторити тести.
-   [ ] Задокументувати результати.

### Критерії завершення

-   [ ] Є щонайменше 30 security test cases.
-   [ ] Критичні операції мають серверну авторизацію.
-   [ ] Є tenant isolation.
-   [ ] Є ліміти витрат та кількості кроків.
-   [ ] Секрети не потрапляють у відповіді.
-   [ ] Результати тестів задокументовані.

------------------------------------------------------------------------

## Етап 7 --- Infrastructure та Deployment

## Тиждень 14 --- Production Infrastructure

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Теми

-   [ ] Docker images та containers.
-   [ ] Docker Compose.
-   [ ] Redis.
-   [ ] Background workers.
-   [ ] Queue-based processing.
-   [ ] GitHub Actions.
-   [ ] CI/CD pipelines.
-   [ ] OpenTelemetry.
-   [ ] Structured logging.
-   [ ] Distributed tracing.
-   [ ] Metrics.
-   [ ] LLM token usage.
-   [ ] Cost tracking.
-   [ ] Latency optimization.
-   [ ] Caching.

### Матеріали

-   [Docker Get Started](https://docs.docker.com/get-started/).
-   [Docker Compose](https://docs.docker.com/compose/).
-   [Redis Documentation](https://redis.io/docs/latest/).
-   [OpenTelemetry
    Python](https://opentelemetry.io/docs/languages/python/).
-   [Langfuse Documentation](https://langfuse.com/docs).

### Практичне завдання --- Deploy AI Applications

-   [ ] Docker Compose для локального запуску.
-   [ ] Окремі API та worker processes.
-   [ ] PostgreSQL + pgvector.
-   [ ] Redis.
-   [ ] Background document ingestion.
-   [ ] CI pipeline.
-   [ ] Автоматичні тести.
-   [ ] Monitoring та tracing.
-   [ ] Environment-based configuration.
-   [ ] Health checks.
-   [ ] Обробка недоступності зовнішнього LLM API.

### Критерії завершення

-   [ ] Система розгортається на чистому середовищі за README.
-   [ ] Є health checks.
-   [ ] Тести запускаються автоматично в CI.
-   [ ] Можна простежити запит від API до LLM та бази даних.
-   [ ] Вимірюється latency та token cost.
-   [ ] Є обробка недоступності LLM provider.

------------------------------------------------------------------------

## Етап 8 --- Portfolio та Interview Preparation

## Тиждень 15 --- Завершення портфоліо

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Проєкт 1 --- Enterprise Knowledge Assistant

-   [ ] Завантаження PDF, DOCX, Markdown.
-   [ ] Асинхронна індексація.
-   [ ] RAG з hybrid retrieval.
-   [ ] Reranking.
-   [ ] Multi-tenant support.
-   [ ] Відповіді з джерелами.
-   [ ] Evaluation pipeline.
-   [ ] Langfuse tracing.
-   [ ] Authentication та authorization.
-   [ ] Docker Compose.
-   [ ] Unit та integration tests.
-   [ ] README англійською.
-   [ ] Architecture diagram.

**Стек:** Python, FastAPI, PostgreSQL, pgvector, Redis, OpenAI,
LangChain.

### Проєкт 2 --- AI Business Automation Agent

-   [ ] AI Agent з LangGraph.
-   [ ] Інтеграція з CRM.
-   [ ] MCP Server.
-   [ ] Багатокрокові операції.
-   [ ] Human approval.
-   [ ] Persistent state.
-   [ ] Error recovery.
-   [ ] Audit logging.
-   [ ] Cost control.
-   [ ] Docker Compose.
-   [ ] Unit та integration tests.
-   [ ] README англійською.
-   [ ] Architecture diagram.

**Стек:** Python, FastAPI, LangGraph, MCP, PostgreSQL, Redis, OpenAI.

### Загальні критерії завершення

-   [ ] Два окремі GitHub repositories.
-   [ ] Якісний README англійською.
-   [ ] Architecture diagrams.
-   [ ] Docker Compose.
-   [ ] `.env.example`.
-   [ ] Unit та integration tests.
-   [ ] Демонстрація роботи.
-   [ ] Опис обмежень та trade-offs.

------------------------------------------------------------------------

## Тиждень 16 --- Interview Preparation

**План:** 40 годин\
**Статус:** Not started\
**Фактично витрачено:** 0 годин

### Python interviews

-   [ ] asyncio.
-   [ ] GIL.
-   [ ] Type hints.
-   [ ] Generators.
-   [ ] Decorators.
-   [ ] Memory management.
-   [ ] Testing.

### LLM interviews

-   [ ] Transformer architecture.
-   [ ] Embeddings.
-   [ ] Tokenization.
-   [ ] Prompt Engineering.
-   [ ] Structured Outputs.
-   [ ] Function Calling.
-   [ ] Model selection.

### RAG interviews

-   [ ] Chunking strategies.
-   [ ] Hybrid search.
-   [ ] Reranking.
-   [ ] Vector databases.
-   [ ] RAG evaluation.
-   [ ] Hallucinations.

### Agents interviews

-   [ ] Agent vs Workflow.
-   [ ] LangGraph.
-   [ ] MCP architecture.
-   [ ] State persistence.
-   [ ] Tool security.
-   [ ] Multi-agent systems.

### System Design

-   [ ] ChatGPT-like application.
-   [ ] Enterprise RAG platform.
-   [ ] Multi-tenant AI service.
-   [ ] AI gateway.
-   [ ] Background ingestion pipeline.
-   [ ] Model routing.
-   [ ] Cost optimization.

### Матеріали

-   [Full Stack Deep Learning](https://fullstackdeeplearning.com/).
-   [System Design
    Primer](https://github.com/donnemartin/system-design-primer).
-   [Made With ML](https://madewithml.com/).
-   [OpenAI API Documentation](https://developers.openai.com/api/docs/).

### Фінальні критерії

-   [ ] Можу самостійно спроєктувати RAG application.
-   [ ] Можу пояснити архітектуру Agent.
-   [ ] Можу обґрунтувати вибір моделі.
-   [ ] Можу пояснити, як оцінюю якість AI-відповідей.
-   [ ] Можу пояснити основні security risks.
-   [ ] Можу захистити архітектуру власного проєкту перед Senior
    Engineer.
-   [ ] Підготовлено CV англійською.
-   [ ] Проведено щонайменше 2 mock interviews.
-   [ ] Відібрано релевантні Middle AI Engineer вакансії.
-   [ ] Почато відгуки на вакансії.

------------------------------------------------------------------------

# 4. Контрольні точки

    Тиждень Очікуваний результат
  --------- ------------------------------
          1 Python async HTTP client
          2 FastAPI Document API
          3 ML classification model
          4 Semantic Search
          5 LLM Document Extractor
          6 CRM Tool Calling Assistant
          7 Basic RAG
          8 Advanced RAG
          9 RAG Evaluation
         10 LangGraph Agent
         11 MCP Server
         12 Multi-Agent workflow
         13 Security test suite
         14 Deployed AI infrastructure
         15 Два оформлені GitHub-проєкти
         16 Mock interviews та готове CV

------------------------------------------------------------------------

# 5. Competency Tracker

Оцінюй кожну компетенцію від 0 до 4:

    Бал Значення
  ----- -----------------------------------------------------------------
      0 Не знаю
      1 Розумію теоретично
      2 Можу реалізувати за документацією
      3 Можу реалізувати самостійно
      4 Можу пояснити архітектуру, trade-offs та production limitations

Цільові значення --- орієнтири для підготовки до Middle, а не формальна
сертифікація.

  Компетенція                       Поточна оцінка   Ціль
  ------------------------------- ---------------- ------
  Python                                         1      3
  Machine Learning fundamentals                  1      2
  LLM Engineering                                0      3
  RAG                                            0      3
  AI Agents                                      0      3
  MCP                                            0      2
  Evaluation                                     0      3
  AI Security                                    0      2
  Infrastructure                                 2      3
  AI System Design                               2      3

Оновлюй поточну оцінку після завершення відповідного етапу. Якщо оцінка
3 не підтверджується самостійною реалізацією, залишай 2.

------------------------------------------------------------------------

# 6. Щотижневий журнал

Копіюй цей шаблон наприкінці кожного тижня.

``` markdown
## Weekly Review — Week N

- Planned hours: 40
- Actual hours:
- Status: Not started / In progress / Blocked / Done

### Completed
- [ ] Task 1
- [ ] Task 2
- [ ] Task 3

### What I learned
-

### What was difficult
-

### What I can now implement independently
-

### Questions to investigate
-

### Project / PR links
-

### Next week priorities
-
```

------------------------------------------------------------------------

# 7. Правила навчання

1.  Практика важливіша за кількість переглянутих курсів.
2.  Кожен великий блок має завершуватися робочим результатом.
3.  Використовуй офіційну документацію як основне джерело.
4.  Не копіюй tutorial-проєкти без розуміння архітектури.
5.  Для кожного AI-рішення документуй trade-offs.
6.  Вимірюй якість, latency та вартість, а не оцінюй AI лише
    суб'єктивно.
7.  Не додавай multi-agent architecture, якщо достатньо простого
    workflow.
8.  Не зберігай секрети та API keys у Git.
9.  Пиши README та технічну документацію англійською.
10. Починай моніторити Middle AI Engineer вакансії приблизно з 10--12
    тижня, якщо вже маєш що показати.

------------------------------------------------------------------------

# 8. Definition of Done --- готовність до пошуку Middle позиції

-   [ ] Завершено 16 тижнів або обґрунтовано закрито всі ключові
    компетенції.
-   [ ] Python --- рівень 3/4.
-   [ ] LLM Engineering --- рівень 3/4.
-   [ ] RAG --- рівень 3/4.
-   [ ] AI Agents --- рівень 3/4.
-   [ ] Evaluation --- рівень 3/4.
-   [ ] Security --- рівень 2/4 або вище.
-   [ ] Infrastructure --- рівень 3/4.
-   [ ] AI System Design --- рівень 3/4.
-   [ ] Є два завершені портфоліо-проєкти.
-   [ ] Є тести, документація та демонстрація.
-   [ ] Можу самостійно пояснити ключові архітектурні рішення.
-   [ ] CV та GitHub підготовлені.
-   [ ] Проведено mock interviews.

**Кінцева мета:** не просто знати Python, LangChain або OpenAI API, а
вміти самостійно спроєктувати, реалізувати, протестувати, оцінити,
захистити та розгорнути production-oriented AI application.
