# LLMOps / AI Platform Engineer

uk: LLMOps / AI Platform Engineer
en: LLMOps / AI Platform Engineer
order: 6

## Summary

uk: Будує платформу, через яку продуктові команди працюють з LLM: tracing і метрики, LLM gateway з ключами, квотами та routing, процес релізу prompts і моделей, деплой у Kubernetes. Відповідає за те, щоб LLM-фічі в production були спостережуваними, керованими за вартістю і безпечно оновлювалися та відкочувалися.
en: Builds the platform product teams use to work with LLMs: tracing and metrics, an LLM gateway with keys, quotas and routing, a release process for prompts and models, and deployment to Kubernetes. Owns making LLM features in production observable, cost-controlled, and safe to update and roll back.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| async-python | 2 | 3 |
| backend-api | 3 | 4 |
| api-design | 3 | 4 |
| sql-postgres | 2 | 3 |
| docker-ci | 3 | 4 |
| messaging-event-driven | 2 | 3 |
| llm-apis | 2 | 3 |
| llm-reliability | 3 | 4 |
| llm-cost-latency | 3 | 4 |
| eval-pipelines | 2 | 3 |
| online-eval | 2 | 3 |
| model-serving | 1 | 3 |
| llm-data-privacy | 1 | 2 |
| llm-observability | 3 | 4 |
| llm-gateway | 3 | 4 |
| llm-release-management | 3 | 4 |
| kubernetes | 3 | 4 |
| ai-system-design | 2 | 4 |
| testing | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: llm-observability

uk: LLM observability
en: LLM observability
requires: llm-apis, docker-ci

### Description

uk: Traces, spans і метрики для LLM-сервісів на OpenTelemetry: SDK, OTel Collector, OTLP, GenAI semantic conventions (`gen_ai.*` атрибути, статус Development) і передача trace context між сервісами та чергами. Структуровані логи, повʼязані з traces, метрики latency, токенів і вартості з низькою cardinality, head і tail sampling, opt-in запис вмісту prompts з маскуванням, LLM-орієнтовані backends (Langfuse, Phoenix) і алерти. LangSmith як типовий вибір для стеку LangChain і LangGraph.
en: Traces, spans and metrics for LLM services with OpenTelemetry: the SDK, the OTel Collector, OTLP, the GenAI semantic conventions (`gen_ai.*` attributes, Development status) and trace context propagation across services and queues. Structured logs correlated with traces, low-cardinality latency, token and cost metrics, head and tail sampling, opt-in capture of prompt content with redaction, LLM-focused backends (Langfuse, Phoenix) and alerting. LangSmith as the usual choice for a LangChain and LangGraph stack.

### Sources

- [OpenTelemetry GenAI semantic conventions: client inference spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md)
- [OpenTelemetry: Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/)
- [OpenTelemetry: Sampling](https://opentelemetry.io/docs/concepts/sampling/)
- [OpenTelemetry Collector: tail sampling processor](https://github.com/open-telemetry/opentelemetry-collector-contrib/tree/main/processor/tailsamplingprocessor)
- [Langfuse: Observability overview](https://langfuse.com/docs/observability/overview)
- [Arize Phoenix](https://github.com/Arize-ai/phoenix)
- [OpenTelemetry: Python](https://opentelemetry.io/docs/languages/python/)
- [LangSmith: Observability](https://docs.langchain.com/langsmith/observability)

### Tasks

- uk: Підключити OpenTelemetry SDK до FastAPI-сервісу з OTLP-експортом в OTel Collector і Jaeger (або Langfuse) через docker compose і побачити span HTTP-запиту з дочірнім span LLM-виклику. (Платний API, < $0.01.)
  en: Wire the OpenTelemetry SDK into a FastAPI service with OTLP export to an OTel Collector and Jaeger (or Langfuse) via docker compose, and see the HTTP request span with a child span for the LLM call. (Paid API, < $0.01.)
- uk: Вручну інструментувати LLM-виклик за GenAI semantic conventions: назва span `chat {model}`, kind `CLIENT`, `gen_ai.operation.name`, `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.usage.input_tokens` і `gen_ai.usage.output_tokens`. Для streaming закривати span після останнього чанка і записувати час до першого чанка як span event `first_chunk` (або атрибут у мс); перевірити в Jaeger, що всі атрибути є у streaming і non-streaming span. (Платний API, < $0.01.)
  en: Instrument an LLM call by hand following the GenAI semantic conventions: span name `chat {model}`, kind `CLIENT`, `gen_ai.operation.name`, `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.usage.input_tokens` and `gen_ai.usage.output_tokens`. For streaming, end the span after the last chunk and record the time to the first chunk as a `first_chunk` span event (or an attribute in ms); confirm in Jaeger that all attributes are present on both the streaming and the non-streaming span. (Paid API, < $0.01.)
- uk: Передати trace context через Celery (або `arq`) з Redis: `opentelemetry.propagate.inject` у повідомлення при постановці задачі, `extract` у воркері; у Jaeger показати один trace_id зі span HTTP-запиту і span фонового LLM-виклику. (Платний API, < $0.01.)
  en: Propagate trace context through Celery (or `arq`) on Redis: `opentelemetry.propagate.inject` into the message when enqueuing, `extract` in the worker; show one trace_id in Jaeger with the HTTP span and the background LLM-call span. (Paid API, < $0.01.)
- uk: Експортувати histograms latency і токенів з атрибутами model, feature, status через Collector у Prometheus, а лічильник `llm.cost.usd` рахувати в коді з YAML-таблиці цін; у Grafana зробити панель вартості за feature за день.
  en: Export latency and token histograms with model, feature and status attributes through the Collector to Prometheus, compute a `llm.cost.usd` counter in code from a YAML price table, and build a Grafana panel of cost per feature per day.
- uk: Додати `user_id` як label метрики, згенерувати запити від 1000 users і записати кількість time series у Prometheus до і після; потім перенести `user_id` в атрибути span.
  en: Add `user_id` as a metric label, send requests from 1,000 users, and record the Prometheus time-series count before and after; then move `user_id` to span attributes.
- uk: Увімкнути запис вмісту prompts і відповідей лише в staging, а для production додати маскування email і телефонів у Collector (`redaction` або `transform` processor) і перевірити тестовим trace, що в backend нічого не потрапляє у відкритому вигляді.
  en: Enable capture of prompt and response content only in staging; for production add masking of emails and phone numbers in the Collector (`redaction` or `transform` processor) and confirm with a test trace that nothing reaches the backend in clear text.
- uk: Налаштувати tail sampling у Collector: зберігати всі traces з помилками і з тривалістю понад 10 секунд та 5% решти. Згенерувати скриптом 1000 traces, з яких 50 з помилкою і 20 довші за 10 с, і записати кількість кожного типу в backend: очікується 50, 20 і ~47 з решти.
  en: Configure tail sampling in the Collector: keep every trace with an error or a duration above 10 seconds, plus 5% of the rest. Generate 1,000 traces with a script, 50 with errors and 20 longer than 10 s, and record how many of each type reach the backend: expected 50, 20 and ~47 of the rest.
- uk: Налаштувати структуровані JSON-логи з `trace_id` і `span_id` у кожному записі, щоб із запису логу можна було перейти до trace у backend.
  en: Set up structured JSON logs with `trace_id` and `span_id` on every record, so a log line leads straight to its trace in the backend.
- uk: Агента з `create_agent` (`langchain.agents`) з 2 tools відправити в LangSmith (безкоштовний Developer tier) і через OpenTelemetry у self-hosted Langfuse. Заповнити таблицю: рядки — кроки графа, tool calls, токени, вартість, ціна для команди з 5 осіб, self-hosting, експорт даних; колонки — LangSmith, Langfuse. (Безкоштовний тариф LangSmith; виклики моделі агента коштують кілька центів на платному API.)
  en: Send traces of a `create_agent` (`langchain.agents`) agent with 2 tools to LangSmith (free Developer tier) and through OpenTelemetry to self-hosted Langfuse. Fill in a table with rows for graph steps, tool calls, tokens, cost, price for a 5-person team, self-hosting and data export, and columns for LangSmith and Langfuse. (Free LangSmith tier; the agent's model calls cost a few cents on a paid API.)

### Project

uk: Observability stack для FastAPI LLM-сервісу з Task 1–3 з `/chat`, `/chat/stream` і фоновими задачами через `/jobs`: (1) docker compose з застосунком, OTel Collector, trace backend (Jaeger, Tempo або Langfuse), Prometheus і Grafana піднімається однією командою; (2) кожен LLM-виклик — span за GenAI semantic conventions, повʼязаний з HTTP-запитом і фоновою задачею в одному trace; (3) дашборд Grafana з p50/p95 latency, TTFT, вхідними й вихідними токенами і вартістю за фічею та моделлю і часткою помилок за провайдером, без label `user_id`; (4) tail sampling зберігає всі traces з помилками і довші за 10 с плюс 5% решти, emails і номери телефонів у вмісті prompts маскуються до потрапляння в backend, а алерти Prometheus спрацьовують, коли частка помилок перевищує 5% за 5 хвилин або погодинна вартість перевищує заданий ліміт (наприклад, $1). (Платний API, < $0.1.)
en: An observability stack for the FastAPI LLM service from Tasks 1–3 with `/chat`, `/chat/stream` and background jobs through `/jobs`: (1) docker compose with the app, an OTel Collector, a trace backend (Jaeger, Tempo or Langfuse), Prometheus and Grafana starts with one command; (2) every LLM call is a span following the GenAI semantic conventions, linked to the HTTP request and the background job in one trace; (3) a Grafana dashboard with p50/p95 latency, TTFT, input and output tokens and cost per feature and model, and error rate per provider, with no `user_id` label; (4) tail sampling keeps every error trace and every trace longer than 10 s plus 5% of the rest, emails and phone numbers in prompt content are masked before they reach the backend, and Prometheus alerts fire when the error rate exceeds 5% over 5 minutes or the hourly cost exceeds a set limit (for example, $1). (Paid API, < $0.1.)

### Quiz: basic

#### 1

uk: Як повʼязані trace і span в OpenTelemetry?
en: How are a trace and a span related in OpenTelemetry?

- [ ] uk: Trace — це один рядок логу, а span — група таких рядків одного сервісу
  en: A trace is one log line, and a span is a group of such lines from one service
- [x] uk: Trace — дерево spans одного запиту, span — одна операція з тривалістю
  en: A trace is a tree of spans for one request; a span is one timed operation
- [ ] uk: Span — це метрика, а trace — дашборд, зібраний з кількох таких метрик
  en: A span is a metric, and a trace is a dashboard built from several such metrics
- [ ] uk: Trace — це лише кореневий span, інші spans зберігаються окремо без звʼязку
  en: A trace is only the root span; other spans are stored separately with no link

why.uk: Усі spans одного запиту мають спільний trace id і посилання на батьківський span, тож утворюють дерево. Кожен span має початок, кінець, статус і атрибути.
why.en: All spans of one request share a trace id and point to their parent span, so they form a tree. Each span has a start, an end, a status and attributes.

#### 2

uk: Який span kind GenAI semantic conventions рекомендують для вихідного виклику LLM API?
en: Which span kind do the GenAI semantic conventions recommend for an outgoing LLM API call?

- [ ] `SERVER`
- [ ] `INTERNAL`
- [ ] `CONSUMER`
- [x] `CLIENT`

why.uk: Ваш сервіс виступає клієнтом віддаленого API, тому span має kind `CLIENT`. `SERVER` описує обробку вхідного запиту, `CONSUMER` — отримання повідомлення з черги.
why.en: Your service acts as a client of a remote API, so the span has kind `CLIENT`. `SERVER` describes handling an incoming request, and `CONSUMER` describes receiving a message from a queue.

#### 3

uk: Чим відрізняються `gen_ai.request.model` і `gen_ai.response.model`?
en: How do `gen_ai.request.model` and `gen_ai.response.model` differ?

- [x] uk: Перший — запитана модель, другий — та, що фактично відповіла
  en: The first is the requested model, the second is the one that answered
- [ ] uk: Перший стосується input tokens, а другий — лише output tokens
  en: The first applies to input tokens, and the second only to output tokens
- [ ] uk: Вони завжди однакові, другий лишився тільки для сумісності
  en: They are always equal; the second remains only for compatibility
- [ ] uk: Перший заповнює SDK клієнта, а другий додає OTel Collector
  en: The client SDK fills in the first, and the OTel Collector adds the second

why.uk: Запит може йти на alias, а провайдер у відповіді повертає конкретну версію (часто snapshot з датою). Саме `gen_ai.response.model` показує, яка модель реально обробила запит.
why.en: A request may name an alias, while the provider's response returns the concrete version (often a dated snapshot). `gen_ai.response.model` shows which model actually handled the request.

#### 4

uk: Чому head sampling не гарантує, що збережуться всі traces з помилками?
en: Why can head sampling not guarantee that every trace with an error is kept?

- [ ] uk: Head sampling за задумом відкидає spans зі статусом помилки
  en: Head sampling drops error-status spans by design to save storage
- [ ] uk: Head sampling працює лише для метрик, а не для traces
  en: Head sampling works only for metrics, not for traces
- [x] uk: Рішення ухвалюється на старті trace, коли ще невідомо про помилку
  en: The decision is made when the trace starts, before any error is known
- [ ] uk: Помилки записуються лише в логи і ніколи не потрапляють у spans
  en: Errors are written only to logs and never reach spans

why.uk: Head sampling вирішує долю trace за його id ще до виконання запиту. Щоб відбирати traces за результатом (помилка, тривалість), потрібен tail sampling, який бачить уже завершений trace.
why.en: Head sampling decides a trace's fate from its id before the request runs. Selecting traces by outcome (error, duration) needs tail sampling, which sees the completed trace.

#### 5

uk: Чому атрибути з вмістом prompts і відповідей у GenAI semantic conventions мають рівень Opt-In?
en: Why do the attributes holding prompt and response content have the Opt-In level in the GenAI semantic conventions?

- [ ] uk: Trace backends не зберігають рядки довші за 256 символів
  en: Trace backends cannot store strings longer than 256 characters
- [x] uk: Вони можуть містити PII і різко збільшують обсяг телеметрії
  en: They may contain PII and sharply increase telemetry volume
- [ ] uk: Провайдери забороняють передавати prompts у сторонні системи
  en: Providers forbid sending prompts to third-party systems
- [ ] uk: Цей вміст і так є в дашборді провайдера, тож це дублювання
  en: This content is already in the provider dashboard, so it is duplication

why.uk: Prompts і відповіді часто містять персональні дані і важать набагато більше за решту атрибутів. Тому за замовчуванням їх не записують, а вмикають свідомо, з маскуванням і обмеженим доступом.
why.en: Prompts and responses often contain personal data and weigh far more than other attributes. So they are not captured by default and are enabled deliberately, with masking and restricted access.

#### 6

uk: Який HTTP-заголовок передає trace context між сервісами за стандартом W3C Trace Context?
en: Which HTTP header carries trace context between services under the W3C Trace Context standard?

- [ ] `x-request-id`
- [ ] `X-B3-TraceId`
- [ ] `baggage`
- [x] `traceparent`

why.uk: `traceparent` містить trace id, id батьківського span і прапорці sampling. `baggage` передає довільні пари ключ-значення, а B3 — це окремий, старіший формат Zipkin.
why.en: `traceparent` carries the trace id, the parent span id and the sampling flags. `baggage` carries arbitrary key-value pairs, and B3 is a separate, older Zipkin format.

#### 7

uk: Serverless-функція (AWS Lambda) викликає LLM і повертає відповідь. Вона використовує `BatchSpanProcessor`, і spans багатьох викликів зʼявляються в backend із запізненням або губляться. Чому?
en: A serverless function (AWS Lambda) calls an LLM and returns its reply. It uses `BatchSpanProcessor`, and the spans of many invocations reach the backend late or get lost. Why?

- [ ] uk: `BatchSpanProcessor` відкидає spans, коротші за одну секунду, щоб економити трафік
  en: `BatchSpanProcessor` drops spans shorter than one second to save traffic
- [ ] uk: Backend приймає spans лише від довгоживучих сервісів з health check
  en: The backend accepts spans only from long-running services with a health check
- [x] uk: Середовище заморожується до експорту буфера; бракує `force_flush()`
  en: The runtime is frozen before the buffer is exported; it needs `force_flush()`
- [ ] uk: OTLP потребує, щоб кожен span підтвердив окремий запит до Collector
  en: OTLP requires every span to be confirmed by a separate request to the Collector

why.uk: `BatchSpanProcessor` накопичує spans у памʼяті й надсилає їх пакетами з фонового потоку за таймером. Після повернення з handler Lambda заморожує середовище, і фоновий експорт не встигає, тож у кінці handler викликають `force_flush()`.
why.en: `BatchSpanProcessor` buffers spans in memory and sends them in batches from a background thread on a timer. Once the handler returns, Lambda freezes the environment and the background export does not get to run, so the handler calls `force_flush()` at the end.

#### 8

uk: FastAPI-сервіс запускає LLM-виклики в `ThreadPoolExecutor`. У backend їхні spans зʼявляються як окремі кореневі traces, а не як дочірні до HTTP-запиту. Найімовірніша причина?
en: A FastAPI service runs LLM calls in a `ThreadPoolExecutor`. In the backend their spans show up as separate root traces, not as children of the HTTP request. What is the most likely cause?

- [x] uk: Активний OTel context не переходить у потоки пулу автоматично
  en: The active OTel context does not carry into pool threads automatically
- [ ] uk: Spans з різних потоків завжди отримують різні trace id за специфікацією
  en: By the spec, spans from different threads always get different trace ids
- [ ] uk: Collector обʼєднує spans у trace лише в межах одного процесу ОС
  en: The Collector joins spans into a trace only within one OS process
- [ ] uk: LLM SDK скидає trace context при кожному новому HTTP-зʼєднанні
  en: The LLM SDK resets trace context on every new HTTP connection

why.uk: OTel context у Python зберігається в `contextvars`, які не копіюються в потоки пулу самі. Context треба передати явно (наприклад, `contextvars.copy_context()`) або увімкнути instrumentation для threading.
why.en: In Python the OTel context lives in `contextvars`, which are not copied into pool threads on their own. Pass the context explicitly (for example, `contextvars.copy_context()`) or enable the threading instrumentation.

#### 9

uk: Навіщо надсилати телеметрію через OTel Collector, а не експортувати її із застосунку прямо в backend?
en: Why send telemetry through an OTel Collector instead of exporting it from the application straight to the backend?

- [ ] uk: Без Collector SDK не вміє формувати spans за GenAI semantic conventions
  en: Without a Collector the SDK cannot build spans following the GenAI semantic conventions
- [ ] uk: Backends приймають OTLP лише від Collector, а не від SDK застосунку
  en: Backends accept OTLP only from a Collector, not from an application SDK
- [ ] uk: Collector сам рахує токени й вартість, яких немає в даних SDK
  en: The Collector counts tokens and cost on its own, since the SDK data lacks them
- [x] uk: Маскування, sampling, retries і зміна backend без змін у коді сервісів
  en: Redaction, sampling, retries and switching backends with no service code changes

why.uk: Collector відокремлює застосунки від backend: там налаштовують batching, retries, маскування, tail sampling і відправку в кілька backends. SDK може експортувати OTLP і напряму, але тоді ці політики доведеться дублювати в кожному сервісі.
why.en: The Collector decouples applications from the backend: batching, retries, redaction, tail sampling and fan-out to several backends are configured there. The SDK can export OTLP directly, but then these policies must be repeated in every service.

#### 10

uk: Агент на один запит робить три LLM-виклики і два tool calls, і незрозуміло, де губиться час. Яка структура trace це показує?
en: An agent makes three LLM calls and two tool calls per request, and it is unclear where the time goes. Which trace structure shows it?

- [ ] uk: Один span на весь запуск агента з сумою токенів і загальною тривалістю
  en: One span for the whole agent run with the token total and the overall duration
- [x] uk: Span агента з дочірнім span на кожен LLM-виклик і кожен tool call
  en: An agent span with a child span for each LLM call and each tool call
- [ ] uk: Окремий trace на кожен LLM-виклик, повʼязаний з іншими через `user_id`
  en: A separate trace per LLM call, linked to the others through `user_id`
- [ ] uk: Лише логи з часом кожного кроку, бо tool calls не мають span kind
  en: Only logs with the time of each step, since tool calls have no span kind

why.uk: GenAI semantic conventions описують span агента (`invoke_agent`) з дочірніми spans для викликів моделі та `execute_tool`. Тоді timeline одного trace показує тривалість і порядок кожного кроку.
why.en: The GenAI semantic conventions describe an agent span (`invoke_agent`) with child spans for model calls and `execute_tool`. The timeline of one trace then shows the duration and order of every step.

#### 11

uk: У Langfuse кожна репліка чату записується як окремий trace. Як побачити всю розмову разом?
en: In Langfuse every chat turn is recorded as a separate trace. How do you see the whole conversation together?

- [ ] uk: Тримати один trace відкритим до кінця розмови й додавати spans у нього
  en: Keep one trace open until the conversation ends and add spans to it
- [ ] uk: Давати всім реплікам однаковий `trace_id`, щоб backend склеїв їх
  en: Give every turn the same `trace_id` so the backend stitches them together
- [x] uk: Ставити однаковий `session_id` на всі traces цієї розмови
  en: Set the same `session_id` on every trace of this conversation
- [ ] uk: Фільтрувати traces за `user_id`, бо він однаковий для всієї розмови
  en: Filter traces by `user_id`, since it is the same for the whole conversation

why.uk: Session у Langfuse групує traces однієї взаємодії, наприклад чату, і кожна репліка лишається окремим trace. Фільтр за `user_id` змішає всі розмови користувача, а спільний `trace_id` ламає модель «один запит — один trace».
why.en: A Langfuse session groups the traces of one interaction, such as a chat, while each turn stays its own trace. Filtering by `user_id` mixes all of the user's conversations, and a shared `trace_id` breaks the "one request, one trace" model.

#### 12

uk: На дашборді p95 latency LLM-фічі різко зріс. Як найшвидше перейти від графіка до конкретного повільного запиту?
en: On the dashboard the p95 latency of an LLM feature jumped. What is the fastest way to get from the chart to a specific slow request?

- [ ] uk: Додати label `trace_id` до histogram latency і фільтрувати за ним
  en: Add a `trace_id` label to the latency histogram and filter by it
- [ ] uk: Шукати в логах записи з найбільшою тривалістю за той самий проміжок
  en: Search the logs for the records with the longest duration in that window
- [ ] uk: Увімкнути head sampling 100% і переглянути всі traces за той час
  en: Turn on 100% head sampling and look through every trace for that window
- [x] uk: Exemplars: точки histogram містять `trace_id` окремих запитів
  en: Exemplars: histogram points carry the `trace_id` of sample requests

why.uk: Exemplars привʼязують до точок метрики кілька `trace_id` реальних запитів, і з графіка можна відкрити trace одним кліком. Label `trace_id` створив би окрему time series на кожен запит.
why.en: Exemplars attach a few `trace_id` values of real requests to metric points, so a trace opens from the chart in one click. A `trace_id` label would create a separate time series for every request.

#### 13

uk: Traces показують latency, токени і помилки, але не те, чи відповідь була корисною. Як додати сигнал якості?
en: Traces show latency, tokens and errors, but not whether the reply was useful. How do you add a quality signal?

- [x] uk: Записувати scores (feedback користувача, online evals) з привʼязкою до trace id
  en: Record scores (user feedback, online evals) linked to the trace id
- [ ] uk: Ставити span статус `ERROR` кожній відповіді, якою користувач незадоволений
  en: Set span status `ERROR` on every reply the user is unhappy with
- [ ] uk: Рахувати якість за кількістю output tokens: довші відповіді повніші
  en: Measure quality by output token count, since longer replies are more complete
- [ ] uk: Додати label `quality` з текстом оцінки до метрики latency в Prometheus
  en: Add a `quality` label with the rating text to the latency metric in Prometheus

why.uk: Langfuse, Phoenix і LangSmith зберігають оцінки як scores або feedback, привʼязані до trace, тож якість можна фільтрувати разом з latency і вартістю. Статус `ERROR` означає технічний збій, а не погану відповідь.
why.en: Langfuse, Phoenix and LangSmith store ratings as scores or feedback linked to a trace, so quality can be filtered together with latency and cost. Status `ERROR` means a technical failure, not a bad reply.

#### 14

uk: Навіщо записувати `trace_id` і `span_id` у кожен структурований JSON-лог LLM-сервісу?
en: Why write `trace_id` and `span_id` into every structured JSON log record of an LLM service?

- [ ] uk: Без них Collector не прийме логи через OTLP
  en: Without them the Collector will not accept logs over OTLP
- [x] uk: Щоб перейти від запису логу до його trace і назад
  en: To go from a log record to its trace and back again
- [ ] uk: Вони замінюють `request_id`, який тоді не потрібен
  en: They replace `request_id`, which is then not needed
- [ ] uk: Так логи займають менше місця завдяки стисненню
  en: This makes logs take less space thanks to compression

why.uk: Спільні ідентифікатори дають перейти від помилки в лозі до повного trace запиту і показати всі логи конкретного span. Логи без них доводиться зіставляти за часом, що ненадійно під навантаженням.
why.en: Shared ids let you jump from an error in the log to the full request trace and show every log line of a specific span. Without them logs must be matched by time, which is unreliable under load.

#### 15

uk: Ви поклали `tenant_id` в OTel baggage на вході, щоб він був доступний у downstream-сервісах. Що з цього правда?
en: You put `tenant_id` into OTel baggage at the entry point so it is available in downstream services. Which statement is true?

- [ ] uk: Baggage автоматично стає атрибутом кожного span у всіх сервісах
  en: Baggage automatically becomes an attribute of every span in every service
- [ ] uk: Baggage живе лише в межах процесу і не передається іншим сервісам
  en: Baggage lives only within the process and is not passed to other services
- [ ] uk: Baggage шифрується, тож у ньому можна передавати токени доступу
  en: Baggage is encrypted, so it can safely carry access tokens
- [x] uk: Baggage йде в заголовках далі, але в spans його копіюють окремо
  en: Baggage travels on in headers, but you copy it into spans yourself

why.uk: Baggage передається в заголовку `baggage` усім downstream-викликам, зокрема зовнішнім, тож секретам там не місце. В атрибути spans він потрапляє лише через код або процесор на кшталт `BaggageSpanProcessor`.
why.en: Baggage is passed in the `baggage` header to every downstream call, including external ones, so secrets do not belong there. It reaches span attributes only through code or a processor such as `BaggageSpanProcessor`.

### Quiz: advanced

#### 1

uk: Після додавання labels `user_id` і `prompt_hash` до метрик latency памʼять Prometheus виросла в десятки разів. Що виправити?
en: After adding `user_id` and `prompt_hash` labels to latency metrics, Prometheus memory grew tens of times. What do you fix?

- [ ] uk: Збільшити scrape interval, щоб зберігалося менше точок
  en: Raise the scrape interval so fewer samples are stored
- [ ] uk: Замінити histograms на summaries, бо вони мають менше серій
  en: Replace histograms with summaries, since they have fewer series
- [x] uk: Перенести необмежені labels з метрик в атрибути spans
  en: Move unbounded labels from metrics to span attributes
- [ ] uk: Хешувати `user_id` у коротший рядок, щоб серії займали менше
  en: Hash `user_id` into a shorter string so series take less space

why.uk: Кожна унікальна комбінація labels — окрема time series, тож `user_id` множить їх кількість на число користувачів. Довжина значення чи scrape interval цього не змінюють; деталізація на рівні запиту належить traces.
why.en: Every unique label combination is a separate time series, so `user_id` multiplies their number by the number of users. Value length or scrape interval does not change that; request-level detail belongs in traces.

#### 2

uk: Tail sampling увімкнено в Collector з трьома репліками за round-robin балансувальником. Traces неповні, а рішення sampling непослідовні. Чому?
en: Tail sampling is enabled in a Collector with three replicas behind a round-robin load balancer. Traces are incomplete and sampling decisions are inconsistent. Why?

- [x] uk: Spans одного trace потрапляють на різні репліки; маршрутизувати за trace id
  en: Spans of one trace hit different replicas; route them by trace id
- [ ] uk: Tail sampling потребує бази даних для spans, а її не підключено
  en: Tail sampling needs a database for spans, and none is connected
- [ ] uk: SDK теж має ввімкнути tail sampling, інакше Collector нічого не бачить
  en: The SDK must also enable tail sampling, or the Collector sees nothing
- [ ] uk: Round-robin балансування ламає OTLP-протокол для gRPC-потоків
  en: Round-robin balancing breaks the OTLP protocol for gRPC streams

why.uk: Tail sampling ухвалює рішення, маючи весь trace в одній репліці. Перед ним ставлять шар Collector з `loadbalancing` exporter, який розподіляє spans за trace id.
why.en: Tail sampling decides while holding the whole trace in one replica. It is preceded by a Collector tier with the `loadbalancing` exporter, which routes spans by trace id.

#### 3

uk: Streaming endpoint: span LLM-виклику показує 200 мс, хоча користувачі чекають на повну відповідь 20 секунд. Найімовірніша причина?
en: A streaming endpoint: the LLM call span shows 200 ms, although users wait 20 seconds for the full reply. What is the most likely cause?

- [ ] uk: Провайдер повертає latency в інших одиницях виміру
  en: The provider reports latency in different units
- [ ] uk: Collector обрізає spans, довші за кілька секунд
  en: The Collector truncates spans longer than a few seconds
- [ ] uk: За специфікацією span стрімінгу вимірює тільки time to first token
  en: By the spec a streaming span covers only the time to first token
- [x] uk: Span закривається, коли повертається стрім, а не після останнього чанка
  en: The span ends when the stream is returned, not after the last chunk

why.uk: SDK повертає ітератор стріму майже одразу, а генерація триває під час читання чанків. Span треба завершувати після останнього чанка або обриву стріму, а TTFT записувати окремо.
why.en: The SDK returns the stream iterator almost immediately, while generation continues as chunks are read. The span must end after the last chunk or a broken stream, with TTFT recorded separately.

#### 4

uk: Вартість рахують, сумуючи `gen_ai.usage.*` з traces у backend; head sampling 10%, тому суму множать на 10. Для дорогої, але рідкісної фічі цифра помітно розходиться з рахунком провайдера. Чому?
en: Cost is computed by summing `gen_ai.usage.*` from traces in the backend; head sampling is 10%, so the sum is multiplied by 10. For an expensive but rare feature the figure differs noticeably from the provider invoice. Why?

- [ ] uk: При head sampling 10% суму треба множити на 100, а не на 10, як зараз
  en: With 10% head sampling the sum must be multiplied by 100, not by 10 as now
- [x] uk: Для рідкісних запитів вибірка шумна; вартість рахують без sampling
  en: Sampling is noisy for rare requests; cost must be counted unsampled
- [ ] uk: Провайдер рахує лише output tokens, а traces містять ще й input tokens
  en: The provider bills only output tokens, while traces include input as well
- [ ] uk: OTLP стискає числові атрибути з втратами точності
  en: OTLP compresses numeric attributes lossily

why.uk: Кілька дорогих запитів можуть потрапити або не потрапити у 10% вибірку, і похибка для рідкісної фічі велика. Вартість і облік токенів беруть з метрик або таблиці usage, які записуються для кожного запиту.
why.en: A few expensive requests may or may not fall into the 10% sample, so the error for a rare feature is large. Cost and token accounting come from metrics or a usage table written for every request.

#### 5

uk: Тривалість LLM-викликів записують у секундах у histogram з bucket boundaries SDK за замовчуванням (0, 5, 10, 25, 50 … 10000). p95 майже завжди показує те саме значення, хоча latency помітно змінюється. Що виправити?
en: LLM call duration is recorded in seconds in a histogram with the SDK default bucket boundaries (0, 5, 10, 25, 50 … 10000). p95 almost always shows the same value, although latency changes noticeably. What do you fix?

- [ ] uk: Перейти на мілісекунди, щоб значення лягли в buckets за замовчуванням
  en: Switch to milliseconds so values fit the default buckets
- [ ] uk: Замінити histogram на gauge з останнім значенням latency
  en: Replace the histogram with a gauge holding the latest latency value
- [x] uk: Задати явні boundaries у секундах під реальний діапазон LLM latency
  en: Set explicit boundaries in seconds that match real LLM latency
- [ ] uk: Підняти частоту експорту метрик, щоб buckets оновлювалися частіше
  en: Raise the metric export rate so buckets update more often

why.uk: Майже всі виклики потрапляють у bucket 0–5 с, і квантиль інтерполюється всередині нього. GenAI semantic conventions радять явні boundaries у секундах (через View або advisory); мілісекунди з buckets за замовчуванням обрізали б усе понад 10 с.
why.en: Almost every call lands in the 0–5 s bucket, and the quantile is interpolated inside it. The GenAI semantic conventions advise explicit boundaries in seconds (through a View or advisory); milliseconds with the default buckets would cut off everything above 10 s.

#### 6

uk: Воркер забирає з черги пакет зі 100 повідомлень від різних HTTP-запитів і робить один batch-виклик LLM. Як відобразити це в traces?
en: A worker takes a batch of 100 messages from different HTTP requests off a queue and makes one batch LLM call. How do you represent this in traces?

- [ ] uk: Зробити span обробки дочірнім до trace першого повідомлення в пакеті
  en: Make the processing span a child of the trace of the first message in the batch
- [x] uk: Окремий span обробки з span links на context кожного повідомлення
  en: A separate processing span with span links to each message's context
- [ ] uk: Створити 100 копій span обробки, по одній у trace кожного запиту
  en: Create 100 copies of the processing span, one in each request's trace
- [ ] uk: Передати всі 100 `traceparent` у baggage span обробки пакета
  en: Put all 100 `traceparent` values into the baggage of the batch span

why.uk: Span має лише одного батька, тому для звʼязку «один до багатьох» OTel пропонує span links. Привʼязка до trace першого повідомлення спотворює решту traces, а 100 копій множать обсяг і рахують токени одного виклику сто разів.
why.en: A span has only one parent, so OTel offers span links for one-to-many relations. Parenting on the first message distorts the other traces, and 100 copies multiply volume and count one call's tokens a hundred times.

#### 7

uk: Вміст prompts пишеться в traces, а Collector маскує email і телефони regex-правилами. Аудит знайшов у backend імена, адреси й діагнози користувачів. Що змінити?
en: Prompt content is written to traces, and the Collector masks emails and phone numbers with regex rules. An audit found user names, addresses and diagnoses in the backend. What do you change?

- [ ] uk: Додати більше regex-правил для імен і адрес, доки аудит не перестане знаходити PII
  en: Add more regex rules for names and addresses until the audit stops finding PII
- [ ] uk: Перенести маскування з Collector у backend, де є повнотекстовий пошук
  en: Move masking from the Collector to the backend, which has full-text search
- [ ] uk: Шифрувати OTLP-трафік TLS, щоб PII не була видна дорогою
  en: Encrypt OTLP traffic with TLS so PII is not visible in transit
- [x] uk: Не писати вміст за замовчуванням; вибірково, з доступом і коротким retention
  en: No content by default; selective capture, access control, short retention

why.uk: Regex ловить лише PII з передбачуваним форматом, а імена й діагнози у вільному тексті ним не знайти. Надійніше не писати вміст взагалі, а там, де він потрібен, обмежувати доступ і термін зберігання; TLS захищає лише передачу, а не дані в backend.
why.en: Regex only catches PII with a predictable format, and names or diagnoses in free text slip past it. It is safer not to capture content at all, and where it is needed, to restrict access and retention; TLS protects only transport, not the data in the backend.

#### 8

uk: Tail sampling у Collector має `decision_wait: 30s`. Запуски агента тривають до 5 хвилин, і traces запусків, що впали на останніх кроках, часто відсутні в backend або неповні, хоча policy зберігає всі traces з помилками. Чому?
en: Tail sampling in the Collector has `decision_wait: 30s`. Agent runs last up to 5 minutes, and traces of runs that failed in their final steps are often missing or incomplete in the backend, although a policy keeps every trace with an error. Why?

- [x] uk: Рішення ухвалюється до кінця trace, і пізні spans його не враховують
  en: The decision is made before the trace ends, and late spans miss it
- [ ] uk: Tail sampling не підтримує traces з більше ніж сотнею spans
  en: Tail sampling does not support traces with more than a hundred spans
- [ ] uk: Агентні spans мають kind `INTERNAL`, і policies їх пропускають
  en: Agent spans have kind `INTERNAL`, and policies skip them
- [ ] uk: SDK скидає довгі spans до експорту, якщо їх не закрили за 30 секунд
  en: The SDK drops long spans before export if they are not ended within 30 seconds

why.uk: Collector чекає `decision_wait` від першого span і вирішує за тим, що встиг побачити; помилка на 4-й хвилині вже не впливає на рішення. Більший `decision_wait` коштує памʼяті Collector, тому для довгих агентних запусків ставлять окремий pipeline з довшим `decision_wait` або розбивають їх на кілька traces.
why.en: The Collector waits `decision_wait` from the first span and decides on what it has seen so far; an error in minute 4 no longer affects the decision. A longer `decision_wait` costs Collector memory, so long agent runs get a separate pipeline with a longer `decision_wait` or are split into several traces.

#### 9

uk: Алерт «частка помилок > 5% за 5 хвилин» будить чергового вночі, коли з 10 запитів падає один, але пропускає повільну деградацію вдень. Що краще?
en: The alert "error rate > 5% over 5 minutes" wakes the on-call at night when 1 of 10 requests fails, yet misses slow degradation during the day. What is better?

- [ ] uk: Підняти поріг до 20%, щоб нічні сплески не спрацьовували
  en: Raise the threshold to 20% so night-time spikes do not fire
- [ ] uk: Алертити на кожну помилку LLM-провайдера окремим повідомленням
  en: Alert on every LLM provider error with a separate message
- [x] uk: SLO burn-rate алерти у двох вікнах з мінімальною кількістю запитів
  en: SLO burn-rate alerts over two windows with a minimum request count
- [ ] uk: Вимикати алерти вночі й переглядати помилки зранку в дашборді
  en: Mute alerts at night and review errors in the dashboard each morning

why.uk: Burn rate показує, як швидко витрачається error budget: коротке вікно ловить різкі збої, довге — повільну деградацію, а мінімум запитів прибирає шум на малому трафіку. Вищий поріг лише сховає справжні проблеми.
why.en: Burn rate shows how fast the error budget is being spent: a short window catches sharp failures, a long one catches slow degradation, and a minimum request count removes noise at low traffic. A higher threshold only hides real problems.

#### 10

uk: Кожен span містить лише `cost_usd`, обчислений у коді за захардкодженими цінами. Провайдер змінив ціни, а частина запитів ішла з prompt cache. Історичні звіти вартості неточні. Як було б правильно?
en: Every span holds only `cost_usd`, computed in code from hard-coded prices. The provider changed prices, and part of the requests used the prompt cache. Historical cost reports are inaccurate. What would have been right?

- [ ] uk: Оновлювати ціни в коді частіше і перераховувати лише нові spans
  en: Update the prices in code more often and recompute only new spans
- [ ] uk: Брати вартість з рахунку провайдера й ділити її порівну між усіма фічами
  en: Take cost from the provider invoice and split it evenly across all features
- [ ] uk: Записувати вартість лише в логи, бо spans не для фінансових даних
  en: Write cost only to logs, since spans are not meant for financial data
- [x] uk: Зберігати токени за типами й модель; вартість рахувати з версійованих цін
  en: Store tokens by type and the model; compute cost from versioned prices

why.uk: Токени (input, cached, output) і `gen_ai.response.model` — первинні факти, а вартість з них можна перерахувати за таблицею цін з датами дії. Готова сума з неправильною ціною чи без урахування cache не відновлюється.
why.en: Tokens (input, cached, output) and `gen_ai.response.model` are primary facts, and cost can be recomputed from them with a price table that has effective dates. A precomputed sum with a wrong price or without cache handling cannot be recovered.

## Skill: llm-gateway

uk: LLM gateway
en: LLM gateway
requires: llm-reliability, backend-api

### Description

uk: Центральний proxy між застосунками та провайдерами LLM: OpenAI-compatible API, virtual keys для команд і сервісів, зберігання ключів провайдерів, бюджети й квоти, rate limits за RPM і TPM (token bucket, розподілені лічильники в Redis). Routing і load balancing між deployments, fallbacks і cooldowns на рівні платформи, політики доступу до моделей, audit log, а також вибір між готовими рішеннями (LiteLLM Proxy, Agent Router, раніше Envoy AI Gateway) і власною реалізацією.
en: A central proxy between applications and LLM providers: an OpenAI-compatible API, virtual keys for teams and services, storage of provider keys, budgets and quotas, RPM and TPM rate limits (token bucket, distributed counters in Redis). Routing and load balancing across deployments, platform-level fallbacks and cooldowns, model access policies, an audit log, and the choice between off-the-shelf options (LiteLLM Proxy, Agent Router, formerly Envoy AI Gateway) and building your own.

### Sources

- [LiteLLM: Proxy server (LLM Gateway)](https://docs.litellm.ai/docs/simple_proxy)
- [LiteLLM: Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys)
- [LiteLLM: Router, load balancing and fallbacks](https://docs.litellm.ai/docs/routing)
- [Agent Router (formerly Envoy AI Gateway): Documentation](https://theagentrouter.ai/docs/)
- [Agent Router: Usage-based rate limiting](https://theagentrouter.ai/docs/capabilities/traffic/usage-based-ratelimiting/)
- [Stripe: Scaling your API with rate limiters](https://stripe.com/blog/rate-limiters)

### Tasks

- uk: Запустити LiteLLM Proxy в docker compose з PostgreSQL і `config.yaml`, де дві моделі різних провайдерів доступні під вашими власними іменами, і викликати їх офіційним клієнтом `openai`, змінивши лише `base_url` і ключ.
  en: Run LiteLLM Proxy in docker compose with PostgreSQL and a `config.yaml` that exposes two models from different providers under your own names, and call them with the official `openai` client by changing only `base_url` and the key.
- uk: Видати virtual keys двом командам з різними `max_budget`, `budget_duration`, `tpm_limit` і `rpm_limit`; показати, що запит понад ліміт отримує 429, а витрати видно окремо для кожного ключа.
  en: Issue virtual keys to two teams with different `max_budget`, `budget_duration`, `tpm_limit` and `rpm_limit`; show that an over-limit request gets 429 and that spend is visible per key.
- uk: Написати мінімальний FastAPI-proxy з mock upstream (фіксований usage у відповіді) і TPM token bucket на tenant у Redis через Lua-скрипт (резерв input + `max_tokens`, корекція за фактичним usage). Запустити 3 репліки в docker compose, дати 50 конкурентних клієнтів при ліміті 10k TPM і перевірити тестом, що за хвилину пропущено ≤10k токенів, а решта отримала 429.
  en: Write a minimal FastAPI proxy with a mock upstream (fixed usage in the reply) and a per-tenant TPM token bucket in Redis via a Lua script (reserve input + `max_tokens`, reconcile with actual usage). Run 3 replicas in docker compose, send 50 concurrent clients at a 10k TPM limit, and assert in a test that ≤10k tokens pass per minute and the rest get 429.
- uk: Налаштувати в LiteLLM дві deployments під одним `model_name`, де друга вказує на локальний OpenAI-compatible mock, який можна зупинити, спершу з `simple-shuffle`, потім з `latency-based-routing`, з `allowed_fails` і `cooldown_time: 30`. Зупинити mock і записати розподіл 100 запитів за заголовком `x-litellm-model-api-base` до, під час і після cooldown.
  en: In LiteLLM configure two deployments under one `model_name`, the second pointing to a local OpenAI-compatible mock you can stop, first with `simple-shuffle`, then with `latency-based-routing`, plus `allowed_fails` and `cooldown_time: 30`. Stop the mock and record how 100 requests split by the `x-litellm-model-api-base` header before, during and after the cooldown.
- uk: У LiteLLM обмежити команду списком `models`, записати статус і текст помилки для недозволеної моделі, вимкнути збереження prompts у spend logs і SQL-запитом до `LiteLLM_SpendLogs` показати key id, team, model, токени, вартість і статус без вмісту prompt.
  en: In LiteLLM restrict a team to a `models` list, record the status code and error text for a disallowed model, turn off storing prompts in spend logs, and with an SQL query on `LiteLLM_SpendLogs` show key id, team, model, tokens, cost and status without prompt content.
- uk: k6-тестом зі streaming на mock upstream (чанк кожні 20 мс) піднімати VUs від 10 до 500 і записати таблицю p50/p95 TTFT напряму і через gateway; максимум стрімів на репліку — найбільше VUs з помилками <1% і доданим p95 TTFT <100 мс.
  en: With a k6 streaming test against a mock upstream (one chunk every 20 ms), ramp VUs from 10 to 500 and record a table of p50/p95 TTFT direct vs through the gateway. Max streams per replica is the highest VU level with <1% errors and <100 ms added p95 TTFT.

### Project

uk: Внутрішній LLM gateway для кількох команд — власний FastAPI-сервіс, що розширює proxy з Task 3: (1) один OpenAI-compatible endpoint (`/v1/chat/completions` зі streaming і `/v1/models`), ключі провайдерів є лише в gateway, а застосунки використовують virtual keys, секрети яких зберігаються як hash; (2) бюджети ключів і команд та RPM/TPM ліміти узгоджено діють на 2+ репліках через Redis, що підтверджено тестами, а команда може викликати лише моделі зі свого списку (інакше 403); (3) routing з fallback і cooldown між двома deployments однієї моделі (реальний провайдер і локальний mock, який можна зупинити) продемонстровано тестом з інʼєкцією збоїв; (4) звіт usage і вартості за ключем з audit log у PostgreSQL (key, team, model, tokens, cost, status, без тексту prompts) і таблиця k6 з p50/p95 latency напряму і через gateway з p95 overhead. (Платний API, < $0.1.)
en: An internal LLM gateway for several teams, your own FastAPI service extending the Task 3 proxy: (1) one OpenAI-compatible endpoint (`/v1/chat/completions` with streaming, and `/v1/models`), provider keys live only in the gateway, and applications use virtual keys whose secrets are stored hashed; (2) key and team budgets and RPM/TPM limits hold consistently across 2+ replicas through Redis, confirmed by tests, and a team may call only the models on its list (403 otherwise); (3) routing with fallback and cooldown between two deployments of one model (a real provider and a local mock you can stop) is shown by a fault-injection test; (4) a usage and cost report per key from an audit log in PostgreSQL (key, team, model, tokens, cost, status, no prompt text) and a k6 table of p50/p95 latency direct vs through the gateway with the p95 overhead. (Paid API, < $0.1.)

### Quiz: basic

#### 1

uk: Яка головна причина мати центральний LLM gateway замість прямих викликів провайдерів з кожного сервісу?
en: What is the main reason to have a central LLM gateway instead of every service calling providers directly?

- [ ] uk: Gateway підвищує точність відповідей завдяки попередній обробці prompts
  en: The gateway makes answers more accurate by preprocessing every prompt
- [x] uk: Одне місце для ключів, лімітів, бюджетів, routing і обліку usage
  en: One place for keys, limits, budgets, routing and usage accounting
- [ ] uk: Провайдери вимагають proxy для доступу до API з Kubernetes
  en: Providers require a proxy to reach their API from Kubernetes
- [ ] uk: Gateway прибирає потребу в timeouts і обробці помилок у самих сервісах
  en: The gateway removes the need for timeouts and error handling in services

why.uk: Без gateway кожна команда сама зберігає ключі, рахує витрати і реалізує ліміти, і платформа не бачить загальної картини. На якість відповідей gateway не впливає, а клієнтам однаково потрібні timeouts.
why.en: Without a gateway every team stores keys, tracks spend and implements limits on its own, and the platform has no overall picture. The gateway does not affect answer quality, and clients still need timeouts.

#### 2

uk: Що таке virtual key в LLM gateway?
en: What is a virtual key in an LLM gateway?

- [ ] uk: Ключ провайдера, закодований у base64 для безпечнішого зберігання в конфігурації
  en: A provider key encoded in base64 so it can be stored safely in the config
- [ ] uk: Тимчасовий ключ провайдера, який gateway автоматично ротує кожну годину
  en: A temporary provider key that the gateway rotates automatically every hour
- [ ] uk: Ключ, що дозволяє довіреному клієнту обійти ліміти gateway для навантажувальних тестів
  en: A key that lets a trusted client bypass the gateway limits for load testing
- [x] uk: Ключ від gateway, привʼязаний до команди, лімітів і дозволених моделей
  en: A gateway-issued key tied to a team, limits and allowed models

why.uk: Клієнт отримує ключ, який знає лише gateway; справжні ключі провайдерів лишаються всередині. Такий ключ можна відкликати чи обмежити, не чіпаючи акаунт провайдера.
why.en: The client gets a key only the gateway knows; the real provider keys stay inside. Such a key can be revoked or limited without touching the provider account.

#### 3

uk: Навіщо gateway обмежувати TPM, а не лише RPM?
en: Why should a gateway limit TPM and not only RPM?

- [x] uk: Запити різняться розміром на порядки, а провайдери теж лімітують токени
  en: Requests differ in size by orders of magnitude; providers limit tokens too
- [ ] uk: RPM-ліміти неможливо реалізувати в розподіленому gateway
  en: RPM limits cannot be implemented in a distributed gateway
- [ ] uk: TPM-ліміти потрібні лише для streaming-запитів
  en: TPM limits are needed only for streaming requests
- [ ] uk: Провайдери тарифікують запити, а TPM захищає бюджет від їх кількості
  en: Providers bill per request, and TPM protects the budget from the request count

why.uk: Один запит на 100 токенів і один на 100000 однаково рахуються в RPM, але по-різному навантажують квоту і бюджет. Провайдери тарифікують токени і мають окремі TPM-ліміти.
why.en: A 100-token request and a 100,000-token request count the same toward RPM but load the quota and the budget very differently. Providers bill by tokens and have separate TPM limits.

#### 4

uk: Як працює алгоритм token bucket для rate limiting?
en: How does the token bucket algorithm for rate limiting work?

- [ ] uk: Рахує запити в межах календарної хвилини і обнуляється на її межі
  en: It counts requests within a calendar minute and resets at its boundary
- [ ] uk: Ставить усі запити в чергу і відправляє їх строго по одному за кожен інтервал
  en: It queues every request and sends them strictly one per interval
- [x] uk: Відро поповнюється з фіксованою швидкістю, запит забирає з нього токени
  en: The bucket refills at a fixed rate, and a request takes tokens from it
- [ ] uk: Ділить ліміт порівну між репліками gateway без спільного стану між ними
  en: It splits the limit evenly across gateway replicas, with no shared state between them

why.uk: Відро має місткість і поповнюється рівномірно; якщо токенів не вистачає, запит відхиляють. Це дозволяє короткі сплески в межах місткості. Лічильник за календарною хвилиною — це fixed window, а черга з рівномірною відправкою — leaky bucket.
why.en: The bucket has a capacity and refills evenly; if there are not enough tokens, the request is rejected. This allows short bursts up to the capacity. A counter per calendar minute is a fixed window, and a queue with even sending is a leaky bucket.

#### 5

uk: Чому TPM-ліміт не можна точно перевірити до відправки запиту?
en: Why can a TPM limit not be checked exactly before sending a request?

- [ ] uk: Gateway не бачить тіло запиту, бо воно зашифроване TLS
  en: The gateway cannot see the request body because TLS encrypts it
- [x] uk: Кількість output tokens невідома до кінця генерації
  en: The number of output tokens is unknown until generation ends
- [ ] uk: Токенізатори різні, тож input tokens порахувати неможливо
  en: Tokenizers differ, so input tokens cannot be counted at all
- [ ] uk: Провайдери повідомляють usage лише в місячному рахунку
  en: Providers report usage only in the monthly invoice

why.uk: Input можна оцінити заздалегідь, а output — ні. Тому gateway резервує оцінку (input плюс `max_tokens`) і коригує лічильник за фактичним usage з відповіді.
why.en: Input can be estimated in advance, but output cannot. So the gateway reserves an estimate (input plus `max_tokens`) and reconciles the counter with the actual usage from the response.

#### 6

uk: Gateway має 4 репліки і тримає лічильники rate limit у памʼяті процесу; ліміт команди — 1000 RPM. Що відбувається?
en: A gateway has 4 replicas and keeps rate-limit counters in process memory; a team's limit is 1000 RPM. What happens?

- [ ] uk: Ліміт працює точно, бо балансувальник синхронізує репліки
  en: The limit works exactly, because the load balancer syncs the replicas
- [ ] uk: Команда отримує лише 250 RPM, бо репліки ділять ліміт
  en: The team gets only 250 RPM, because the replicas share the limit
- [ ] uk: Запити відхиляються випадково через конфлікти лічильників
  en: Requests are rejected at random because the counters conflict
- [x] uk: Команда фактично може отримати до 4000 RPM
  en: The team can actually get up to 4000 RPM

why.uk: Кожна репліка рахує лише свої запити і пропускає до 1000 RPM, тож сумарно виходить до 4000. Для точного ліміту лічильники тримають у спільному сховищі, наприклад Redis.
why.en: Each replica counts only its own requests and lets up to 1000 RPM through, so the total reaches 4000. An exact limit needs counters in shared storage such as Redis.

#### 7

uk: Застосунки викликають через gateway модель `chat-default`, а не конкретну модель провайдера. Що це дає?
en: Applications call the model `chat-default` through the gateway rather than a specific provider model. What does this give?

- [ ] uk: Gateway сам обирає найкращу модель для кожного prompt без налаштувань
  en: The gateway picks the best model for each prompt on its own, with no config
- [x] uk: Платформа змінює модель за alias у конфігу gateway, без релізу сервісів
  en: The platform swaps the model behind the alias in gateway config, no releases
- [ ] uk: Провайдер дає нижчу ціну для запитів з власними іменами моделей
  en: The provider gives a lower price for requests with custom model names
- [ ] uk: Відповіді стають детермінованими, бо alias фіксує один конкретний snapshot моделі
  en: Replies become deterministic, because the alias pins one exact model snapshot

why.uk: Власні імена відокремлюють застосунки від конкретних моделей: міграцію чи fallback роблять в одному конфігу. Перед зміною моделі за alias однаково потрібні evals, бо поведінка відповідей зміниться.
why.en: Custom names decouple applications from specific models: a migration or fallback happens in one config. Changing the model behind an alias still needs evals, because reply behaviour will change.

#### 8

uk: Одна модель доступна у двох deployments з TPM-квотами 1M і 200k. Gateway ділить трафік порівну, і менший deployment постійно отримує 429. Що змінити?
en: One model is available in two deployments with TPM quotas of 1M and 200k. The gateway splits traffic evenly, and the smaller deployment keeps getting 429s. What do you change?

- [ ] uk: Підняти `allowed_fails`, щоб менший deployment не йшов у cooldown
  en: Raise `allowed_fails` so the smaller deployment does not go into cooldown
- [ ] uk: Додати retries з backoff на рівні клієнтів, щоб 429 повторювалися
  en: Add client-side retries with backoff so the 429s are retried
- [x] uk: Ваги пропорційно квотам або routing за залишком TPM
  en: Weights in proportion to quotas, or routing by remaining TPM
- [ ] uk: Прибрати менший deployment, бо два deployments не балансуються
  en: Remove the smaller deployment, since two deployments cannot be balanced

why.uk: Рівний розподіл ігнорує різну місткість, тож менший deployment перевантажується першим. Weighted або usage-based routing спрямовує трафік туди, де лишився запас квоти; retries лише додадуть навантаження.
why.en: An even split ignores the different capacity, so the smaller deployment overloads first. Weighted or usage-based routing sends traffic where quota headroom remains; retries only add load.

#### 9

uk: Deployment моделі повернув 5xx більше разів, ніж дозволяє `allowed_fails`. Що робить gateway з `cooldown_time`, якщо є ще один deployment цієї моделі?
en: A model deployment returned 5xx more times than `allowed_fails` permits. What does a gateway with `cooldown_time` do if there is another deployment of this model?

- [x] uk: Виключає його з routing на `cooldown_time`, а трафік іде на інший
  en: Takes it out of routing for `cooldown_time` while traffic goes to the other
- [ ] uk: Видаляє deployment з конфігу, доки адміністратор не поверне його вручну
  en: Removes the deployment from config until an admin brings it back by hand
- [ ] uk: Повторює кожен запит на тому ж deployment, доки не мине `cooldown_time`
  en: Retries every request on the same deployment until `cooldown_time` passes
- [ ] uk: Повертає клієнтам 503 для цієї моделі на весь `cooldown_time`
  en: Returns 503 to clients for this model for the whole `cooldown_time`

why.uk: Cooldown тимчасово знімає збійний deployment з балансування, і після паузи gateway знову пробує його. Клієнти тим часом обслуговуються іншими deployments, без ручного втручання.
why.en: A cooldown temporarily takes the failing deployment out of balancing, and after the pause the gateway tries it again. Meanwhile clients are served by other deployments, with no manual action.

#### 10

uk: Частина запитів падає з помилкою перевищення context window, бо користувачі вставляють великі документи. Що найкраще може зробити gateway, не втрачаючи даних запиту?
en: Some requests fail with a context window error because users paste large documents. What is the best thing the gateway can do without losing request data?

- [ ] uk: Обрізати prompt до ліміту моделі, відкинувши його кінець
  en: Truncate the prompt to the model's limit by dropping its end
- [ ] uk: Повторювати запит з backoff, доки провайдер його не прийме
  en: Retry the request with backoff until the provider accepts it
- [ ] uk: Стиснути prompt gzip, щоб він займав менше токенів
  en: Compress the prompt with gzip so it takes fewer tokens
- [x] uk: Context window fallback на модель з більшим контекстом
  en: A context window fallback to a model with a larger context

why.uk: LiteLLM має `context_window_fallbacks`, а з pre-call checks може оцінити розмір ще до виклику. Мовчазне обрізання губить частину даних, а retry того самого запиту дасть ту саму помилку.
why.en: LiteLLM has `context_window_fallbacks`, and with pre-call checks it can estimate the size before the call. Silent truncation loses part of the data, and retrying the same request gives the same error.

#### 11

uk: Gateway рахує витрати за `usage` з відповіді. Для streaming-запитів через Chat Completions API OpenAI витрати виходять майже нульовими. Найімовірніша причина?
en: The gateway counts spend from `usage` in the reply. For streaming requests through the OpenAI Chat Completions API, spend comes out near zero. What is the most likely cause?

- [ ] uk: Streaming-відповіді провайдер не тарифікує, тож нуль коректний
  en: The provider does not bill streamed replies, so zero is correct
- [x] uk: Без `stream_options.include_usage` стрім не містить `usage`
  en: Without `stream_options.include_usage` the stream carries no `usage`
- [ ] uk: Токени рахуються лише для першого чанка кожного стріму
  en: Tokens are counted only for the first chunk of every stream
- [ ] uk: Стрім віддає usage лише в HTTP-заголовках, які gateway не читає
  en: A stream reports usage only in HTTP headers the gateway does not read

why.uk: У Chat Completions usage для стріму приходить в останньому чанку лише при `stream_options: {"include_usage": true}`. Gateway має додавати цю опцію сам або рахувати токени власноруч.
why.en: In Chat Completions, usage for a stream arrives in the last chunk only with `stream_options: {"include_usage": true}`. The gateway must add this option itself or count tokens on its own.

#### 12

uk: Одна команда має один virtual key на три фічі, а бізнес хоче бачити витрати кожної фічі. Що зробити на рівні gateway?
en: One team has one virtual key for three features, and the business wants to see the spend of each feature. What do you do at the gateway level?

- [ ] uk: Визначати фічу за текстом prompt за допомогою навченого класифікатора
  en: Infer the feature from the prompt text with a trained classifier
- [ ] uk: Ділити витрати ключа порівну між усіма фічами в кінці місяця
  en: Split the key's spend evenly between the features at month end
- [x] uk: Передавати тег фічі в metadata запиту і рахувати spend за тегом
  en: Send a feature tag in request metadata and aggregate spend by tag
- [ ] uk: Додати label `prompt` до метрик gateway і групувати за ним
  en: Add a `prompt` label to gateway metrics and group by it

why.uk: Gateways на кшталт LiteLLM записують spend з тегами чи metadata запиту, тож облік ведеться за кожною фічею. Класифікація за текстом ненадійна, а label `prompt` створить необмежену cardinality.
why.en: Gateways such as LiteLLM record spend with request tags or metadata, so accounting is kept per feature. Classifying by text is unreliable, and a `prompt` label creates unbounded cardinality.

#### 13

uk: Команда має бюджет $500 на місяць і вже витратила $500 через інші ключі. Її virtual key має власний бюджет $200, з якого витрачено $50. Що станеться з новим запитом цим ключем?
en: A team has a $500 monthly budget and has already spent $500 through other keys. Its virtual key has its own $200 budget, with $50 spent. What happens to a new request with this key?

- [ ] uk: Пройде, бо бюджет ключа ще не вичерпано
  en: It goes through, since the key's budget is not used up
- [ ] uk: Пройде, але витрати запишуть на наступний місяць
  en: It goes through, but spend is charged to next month
- [ ] uk: Пройде з дешевшою моделлю, щоб вкластися в бюджет
  en: It goes through on a cheaper model to fit the budget
- [x] uk: Буде відхилений, бо бюджет команди вичерпано
  en: It is rejected, because the team budget is used up

why.uk: Бюджети ієрархічні: запит має вкластися в ліміти ключа, команди й організації одночасно. Вичерпаний бюджет на будь-якому рівні блокує запит.
why.en: Budgets are hierarchical: a request must fit the key, team and organisation limits at the same time. An exhausted budget at any level blocks the request.

#### 14

uk: Дані EU-клієнтів мають оброблятися лише в EU-регіоні. У gateway є deployments в EU і US з fallback між ними. Що налаштувати?
en: Data of EU customers must be processed only in an EU region. The gateway has EU and US deployments with fallback between them. What do you configure?

- [x] uk: Для EU-ключів дозволити лише EU-deployments, зокрема у fallbacks
  en: Allow only EU deployments for EU keys, fallbacks included
- [ ] uk: Routing за найменшою latency, бо EU-клієнтам ближчий EU-регіон
  en: Lowest-latency routing, since the EU region is closer to EU customers
- [ ] uk: Шифрувати prompts EU-клієнтів перед відправкою в US-deployment
  en: Encrypt EU customers' prompts before sending them to the US deployment
- [ ] uk: Залишити fallback в US, бо збої трапляються рідко
  en: Keep the US fallback, since outages are rare

why.uk: Політика доступу має обмежувати набір deployments для ключа чи команди, і fallback не може її порушувати. Latency-based routing лише здебільшого обере EU, а модель не може обробити зашифрований prompt.
why.en: The access policy must restrict the set of deployments for a key or team, and fallback must not break it. Latency-based routing only usually picks the EU, and a model cannot process an encrypted prompt.

#### 15

uk: Gateway має semantic cache: відповідь повертається з кешу, якщо схожість embeddings запиту вища за поріг. Що буде, якщо поріг підняти?
en: A gateway has a semantic cache: a reply comes from the cache when the embedding similarity of a request is above a threshold. What happens if you raise the threshold?

- [ ] uk: Більше cache hits, але частіше повертаються невідповідні відповіді
  en: More cache hits, but unsuitable replies are returned more often
- [ ] uk: Частка hits не зміниться, бо поріг впливає лише на швидкість пошуку
  en: The hit rate stays the same, since the threshold only affects lookup speed
- [x] uk: Менше cache hits, але рідше повертаються відповіді на інше питання
  en: Fewer cache hits, but replies to a different question come back less often
- [ ] uk: Кеш почне порівнювати запити дослівно, а не за embeddings
  en: The cache starts comparing requests verbatim instead of by embeddings

why.uk: Вищий поріг пропускає лише дуже близькі запити: точність росте, а економія падає. Поріг не змінює ні спосіб порівняння, ні швидкість пошуку, лише межу «досить схожий».
why.en: A higher threshold lets only very close requests through: precision rises and savings drop. The threshold changes neither the comparison method nor lookup speed, only the "similar enough" cut-off.

### Quiz: advanced

#### 1

uk: Redis з лічильниками rate limit став недоступним. Для внутрішнього gateway доступність важливіша за точність лімітів. Яка поведінка найкраща?
en: The Redis holding rate-limit counters became unavailable. For an internal gateway, availability matters more than exact limits. What behaviour is best?

- [ ] uk: Відхиляти всі запити, доки Redis не повернеться, щоб не перевищити ліміти
  en: Reject every request until Redis returns, so limits are never exceeded
- [ ] uk: Перезапускати репліки gateway, доки зʼєднання з Redis не відновиться
  en: Restart the gateway replicas until the Redis connection recovers
- [x] uk: Fail open з грубим локальним лімітом на репліку та алертом
  en: Fail open with a coarse local limit per replica and an alert
- [ ] uk: Перенести лічильники в PostgreSQL з блокуванням рядків у шляху запиту
  en: Move the counters to PostgreSQL with row locks in the request path

why.uk: Fail closed перетворює збій допоміжного сховища на повну відмову всіх LLM-фіч. Локальний ліміт обмежує шкоду від тимчасового перевищення, а алерт кличе людей. Блокування рядків у PostgreSQL на кожен запит створить нове вузьке місце.
why.en: Failing closed turns an outage of an auxiliary store into a full outage of every LLM feature. A local limit bounds the damage from a temporary overshoot, and the alert brings people in. Row locks in PostgreSQL on every request create a new bottleneck.

#### 2

uk: У gateway увімкнули спільний кеш відповідей для всіх команд. Який ризик найсерйозніший?
en: A shared response cache for all teams was enabled in the gateway. Which risk is the most serious?

- [x] uk: Витік даних між tenants, якщо ключ кешу не містить tenant scope
  en: Cross-tenant data leaks if the cache key lacks the tenant scope
- [ ] uk: Провайдер двічі тарифікує відповіді, взяті з кешу
  en: The provider bills twice for replies served from the cache
- [ ] uk: Кеш унеможливлює точний облік токенів для бюджетів окремих команд
  en: The cache makes token accounting for per-team budgets impossible
- [ ] uk: Відповіді з кешу обходять TLS між клієнтом і gateway
  en: Cached replies bypass TLS between the client and the gateway

why.uk: Однаковий запит від різних команд чи користувачів може залежати від їхніх даних, і без scope у ключі одна команда отримає відповідь, згенеровану для іншої. Ключ кешу має включати tenant або key id.
why.en: An identical request from different teams or users may depend on their data, and without scope in the key one team gets a reply generated for another. The cache key must include the tenant or key id.

#### 3

uk: Gateway розподіляє одну модель між двома deployments в різних акаунтах за найменшою latency. За тиждень частка prompt cache hits упала, а вартість зросла. Чому?
en: A gateway spreads one model across two deployments in different accounts by lowest latency. Within a week the prompt cache hit rate fell and cost grew. Why?

- [ ] uk: Latency-based routing видаляє з запитів заголовки prompt caching провайдера
  en: Latency-based routing strips the provider's prompt caching headers from requests
- [ ] uk: Провайдери вимикають prompt caching для трафіку, що проходить через сторонній proxy
  en: Providers disable prompt caching for traffic that comes through a proxy
- [ ] uk: Власний кеш відповідей gateway витіснив і зробив недійсним кеш провайдера
  en: The gateway's own response cache displaced and invalidated the provider's cache
- [x] uk: Запити зі спільним префіксом потрапляють на deployments з окремими кешами
  en: Requests with a shared prefix land on deployments with separate caches

why.uk: Prompt cache живе в межах конкретного deployment, тож чергування запитів однієї сесії між ними постійно дає cache miss. Допомагає sticky routing за сесією чи префіксом з переходом на інший deployment лише при збої.
why.en: The prompt cache lives within a specific deployment, so alternating one session's requests between them keeps producing cache misses. Sticky routing by session or prefix, switching deployments only on failure, helps.

#### 4

uk: Gateway перевіряє бюджет ключа, читаючи і оновлюючи витрати в PostgreSQL на кожен запит. При 2000 RPS PostgreSQL став вузьким місцем. Що робити?
en: The gateway checks a key's budget by reading and updating spend in PostgreSQL on every request. At 2000 RPS PostgreSQL became the bottleneck. What do you do?

- [ ] uk: Додати індекс за `key_id`, щоб кожне читання було швидшим
  en: Add an index on `key_id` so every read is faster
- [x] uk: Тримати лічильники витрат у Redis і писати в PostgreSQL пакетами
  en: Keep spend counters in Redis and write to PostgreSQL in batches
- [ ] uk: Перевіряти бюджети лише нічним job і вимикати ключі з перевищенням
  en: Check budgets only in a nightly job and disable over-limit keys
- [ ] uk: Прибрати бюджети і покластися на ліміти організації в провайдера
  en: Drop budgets and rely on the organisation limits at the provider

why.uk: Проблема в записах і конкуренції за ті самі рядки, а не в пошуку, тож індекс не допоможе. Атомарні лічильники в Redis з пакетним скиданням у PostgreSQL дають невелике перевищення бюджету, тоді як нічна перевірка дозволяє перевищити його на добу трафіку.
why.en: The problem is writes and contention on the same rows, not lookups, so an index will not help. Atomic counters in Redis flushed to PostgreSQL in batches allow a small budget overshoot, while a nightly check allows overshooting by a whole day of traffic.

#### 5

uk: Gateway надає лише OpenAI-compatible API. Команді потрібні специфічні для Anthropic можливості (`cache_control`, extended thinking), і вони то губляться, то транслюються неточно. Яке рішення найрозумніше?
en: The gateway exposes only an OpenAI-compatible API. A team needs Anthropic-specific features (`cache_control`, extended thinking), and they are either lost or translated inexactly. Which solution is most sensible?

- [ ] uk: Відмовитися від цих можливостей, бо єдиний API важливіший
  en: Give up these features, since a single API matters more
- [x] uk: Passthrough на нативний API з тими ж virtual keys, лімітами й обліком
  en: A native-API passthrough with the same virtual keys, limits and accounting
- [ ] uk: Дати команді прямий ключ провайдера, щоб вона працювала в обхід gateway
  en: Give the team a direct provider key so it can work around the gateway
- [ ] uk: Дописати в gateway власні поля OpenAI-формату для кожної такої фічі провайдера
  en: Add custom OpenAI-format fields to the gateway for every such provider feature

why.uk: Спільний OpenAI-формат — це найменший спільний знаменник, і нативні можливості в нього не завжди вкладаються. Passthrough endpoints (є, наприклад, у LiteLLM) зберігають нативний API, а virtual keys, ліміти й облік лишаються в gateway; прямий ключ ламає всю модель контролю.
why.en: A common OpenAI format is a lowest common denominator, and native features do not always fit into it. Passthrough endpoints (LiteLLM has them, for example) keep the native API while virtual keys, limits and accounting stay in the gateway; a direct key breaks the whole control model.

#### 6

uk: Сума TPM-лімітів усіх команд утричі більша за квоту провайдера. У пік команди, які не виходять за свої ліміти, отримують 429 від провайдера. Що виправити?
en: The sum of all teams' TPM limits is three times the provider quota. At peak, teams that stay within their limits get 429s from the provider. What do you fix?

- [ ] uk: Зменшити ліміт кожної команди втричі, щоб сума збіглася з квотою
  en: Cut every team's limit by three so the sum matches the quota
- [ ] uk: Додати retries у gateway, щоб 429 провайдера не доходили до команд
  en: Add retries in the gateway so provider 429s do not reach the teams
- [x] uk: Додати глобальний ліміт на deployment з пріоритетами і резервом
  en: Add a global per-deployment limit with priorities and reserved capacity
- [ ] uk: Перейти з TPM на RPM-ліміти, бо їх провайдер рахує мʼякше
  en: Switch from TPM to RPM limits, since the provider counts those more softly

why.uk: Overcommit нормальний, бо команди рідко досягають піку одночасно, але gateway має знати реальну квоту deployment і вирішувати, кого обмежити першим. Жорсткий поділ квоти марнує ресурс більшу частину часу, а retries лише посилять перевантаження.
why.en: Overcommit is normal, since teams rarely peak at once, but the gateway must know the real deployment quota and decide who is throttled first. A hard split of the quota wastes capacity most of the time, and retries only worsen the overload.

#### 7

uk: Звіт gateway показує $20k на місяць, а рахунок провайдера — $35k. Зʼясувалося, що одна команда викликає провайдера напряму власним ключем. Яке системне виправлення?
en: The gateway report shows $20k a month, while the provider invoice is $35k. It turns out one team calls the provider directly with its own key. What is the systematic fix?

- [ ] uk: Щомісяця звіряти рахунок і просити команди переходити на gateway
  en: Reconcile the invoice monthly and ask teams to move to the gateway
- [ ] uk: Додати команді більший бюджет у gateway, щоб їй не було потреби в обході
  en: Give the team a larger gateway budget so it has no reason to bypass it
- [ ] uk: Ротувати ключі провайдера щотижня, щоб старі ключі переставали діяти
  en: Rotate provider keys weekly so that old keys stop working
- [x] uk: Ключі провайдера лише в gateway, egress до провайдерів лише з gateway
  en: Provider keys live only in the gateway; egress to providers only from it

why.uk: Контроль працює, лише якщо обійти gateway технічно неможливо: ключі видає й зберігає тільки платформа, а мережева політика блокує прямі звернення до API провайдерів. Ротація не допоможе, якщо команда може створити новий ключ сама.
why.en: Control works only when bypassing the gateway is technically impossible: only the platform issues and holds keys, and a network policy blocks direct calls to provider APIs. Rotation does not help if the team can create a new key itself.

#### 8

uk: Gateway перевіряє кожен virtual key запитом у PostgreSQL. Під час 60-секундного failover бази всі LLM-фічі компанії лежать. Що змінити?
en: The gateway checks every virtual key with a query to PostgreSQL. During a 60-second database failover, every LLM feature in the company is down. What do you change?

- [x] uk: Кешувати ключі в памʼяті чи Redis з TTL і прийняти затримку відкликання
  en: Cache key data in memory or Redis with a TTL; accept a revocation delay
- [ ] uk: Перевіряти ключі лише при першому запиті після старту репліки gateway
  en: Check keys only on the first request after a gateway replica starts
- [ ] uk: Пропускати запити без перевірки ключа, доки база недоступна
  en: Let requests through with no key check while the database is down
- [ ] uk: Додати репліки gateway, щоб кожна мала власне окреме зʼєднання з базою даних
  en: Add gateway replicas so each one has its own separate database connection

why.uk: Кеш з коротким TTL переживає недовгі збої бази, а ціна — відкликаний ключ діє ще до кінця TTL. Перевірка лише при старті робить відкликання неможливим, а пропуск без перевірки відкриває gateway будь-кому.
why.en: A cache with a short TTL survives brief database outages, at the price that a revoked key works until the TTL ends. Checking only at startup makes revocation impossible, and skipping the check opens the gateway to anyone.

#### 9

uk: Репліки gateway масштабуються за CPU. У пік CPU тримається на 20%, але TTFT росте, а нові стріми чекають на зʼєднання. Чому і що змінити?
en: Gateway replicas autoscale on CPU. At peak CPU stays at 20%, yet TTFT rises and new streams wait for a connection. Why, and what do you change?

- [ ] uk: Провайдер уповільнює стріми через proxy, тому треба викликати його напряму
  en: The provider slows streams through a proxy; call it directly
- [x] uk: Стріми довгі й мало вантажать CPU; масштабувати за кількістю стрімів
  en: Streams are long and barely use CPU; scale on concurrent streams
- [ ] uk: CPU-метрика неточна в контейнерах; знизити поріг autoscaling до 5%
  en: The CPU metric is inaccurate in containers; lower the autoscaling target to 5%
- [ ] uk: Gateway буферизує відповіді; збільшити розмір буфера на репліку
  en: The gateway buffers replies; increase the buffer size per replica

why.uk: Streaming-зʼєднання живуть десятки секунд і здебільшого чекають на провайдера, тож вичерпуються зʼєднання, памʼять чи воркери, а не CPU. Масштабування за in-flight запитами або стрімами відповідає реальному обмеженню.
why.en: Streaming connections live for tens of seconds and mostly wait on the provider, so connections, memory or workers run out, not CPU. Scaling on in-flight requests or streams matches the real limit.

#### 10

uk: Фіча команди обслуговує тисячі кінцевих користувачів через один virtual key. Один користувач скриптом вичерпав увесь TPM команди, і решта отримує 429. Що робити?
en: A team's feature serves thousands of end users through one virtual key. One user with a script used up the team's entire TPM, and everyone else gets 429s. What do you do?

- [ ] uk: Видати кожному кінцевому користувачеві власний virtual key від gateway
  en: Issue every end user their own gateway virtual key
- [ ] uk: Підняти TPM-ліміт команди, щоб вистачало і на такі сплески
  en: Raise the team's TPM limit so it covers such spikes too
- [ ] uk: Блокувати IP-адреси, з яких іде найбільше запитів до gateway
  en: Block the IP addresses that send the most requests to the gateway
- [x] uk: Передавати id кінцевого користувача і ставити ліміти ще й на нього
  en: Pass the end-user id and enforce limits on it as well

why.uk: Ліміт на ключ захищає платформу від команди, але не команду від власного користувача. Id кінцевого користувача в запиті (наприклад, поле `user`) дозволяє gateway чи застосунку тримати окремі ліміти; ключі для тисяч людей і блок за IP погано керовані й ненадійні.
why.en: A per-key limit protects the platform from a team, but not the team from its own user. An end-user id in the request (for example, the `user` field) lets the gateway or app enforce separate limits; keys for thousands of people and IP blocking are hard to manage and unreliable.

## Skill: llm-release-management

uk: Релізи prompts і моделей
en: LLM release management
requires: eval-pipelines, llm-observability, online-eval

### Description

uk: Prompts, моделі та параметри як артефакти релізу: prompt registry з незмінними версіями і labels, pinned snapshots моделей, release bundle (prompt, модель, параметри, схема tools) з id, що потрапляє в кожен trace. Викатка через shadow traffic, canary зі sticky-розподілом і feature flags, автоматичний аналіз canary за online eval сигналами (online judge, відгуки користувачів) з rollback без деплою коду, а також міграції з моделей, які провайдер виводить з експлуатації.
en: Prompts, models and parameters as release artifacts: a prompt registry with immutable versions and labels, pinned model snapshots, a release bundle (prompt, model, parameters, tool schema) with an id that lands in every trace. Rollout through shadow traffic, canaries with sticky assignment and feature flags, automated canary analysis on online eval signals (an online judge, user feedback) with rollback without a code deploy, and migrations away from models the provider is retiring.

### Sources

- [Langfuse: Prompt management](https://langfuse.com/docs/prompt-management/overview)
- [Langfuse: Prompt version control](https://langfuse.com/docs/prompt-management/features/prompt-version-control)
- [Google SRE Workbook: Canarying releases](https://sre.google/workbook/canarying-releases/)
- [Argo Rollouts: Canary deployment strategy](https://argo-rollouts.readthedocs.io/en/stable/features/canary/)
- [OpenFeature: Introduction](https://openfeature.dev/docs/reference/intro)
- [Anthropic: Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)

### Tasks

- uk: Перенести prompts у registry (Langfuse або таблицю PostgreSQL) з незмінними версіями і labels `production` та `staging`. Сервіс отримує prompt за label з локальним кешем, а при недоступності registry використовує останню відому версію.
  en: Move prompts into a registry (Langfuse or a PostgreSQL table) with immutable versions and `production` and `staging` labels. The service fetches a prompt by label through a local cache and falls back to the last known version when the registry is unavailable.
- uk: Описати release bundle як один версійований обʼєкт (версія prompt, pinned snapshot моделі, параметри, версія схеми tools) і записувати його id у кожен trace та лог відповіді.
  en: Define a release bundle as one versioned object (prompt version, pinned model snapshot, parameters, tool schema version) and write its id into every trace and response log.
- uk: Реалізувати shadow mode: копія N% production-запитів асинхронно йде на кандидата, відповідь не показується користувачу, обидва результати зберігаються для офлайн-порівняння. Записати p50/p95 latency основної відповіді при shadow 0% і 100% (різниця в межах шуму) і показати, що shadow-виклики йдуть з окремим virtual key/бюджетом, вичерпання якого не впливає на основні запити.
  en: Implement shadow mode: a copy of N% of production requests goes asynchronously to the candidate, the reply is not shown to the user, and both outputs are stored for offline comparison. Record the primary reply's p50/p95 latency with shadow at 0% and 100% (difference within noise), and show that shadow calls use a separate virtual key/budget whose exhaustion does not affect primary requests.
- uk: Зробити canary 5% → 25% → 100% зі sticky-розподілом за хешем `user_id` через feature flag (OpenFeature SDK з локальним provider) і id bundle в кожному trace.
  en: Build a 5% → 25% → 100% canary with sticky assignment by a hash of `user_id` through a feature flag (the OpenFeature SDK with a local provider), with the bundle id in every trace.
- uk: Написати скрипт аналізу canary: по 200 запитів синтетичного трафіку на baseline і canary, пороги — помилки +2 п.п., p95 latency +20%, вартість +10%, pass rate online judge −5 п.п.; при перевищенні скрипт відкочує flag/label. Демо: зіпсований prompt викликає rollback, лог показує, який поріг спрацював. (Платний API, < $0.5.)
  en: Write a canary analysis script: 200 synthetic-traffic requests each on baseline and canary, thresholds of error rate +2 pp, p95 latency +20%, cost +10%, online-judge pass rate −5 pp; on a breach it reverts the flag/label. Demo: a broken prompt triggers a rollback, and the log shows which threshold fired. (Paid API, < $0.5.)
- uk: Обрати модель зі сторінки deprecations свого провайдера, яку використовує ваш сервіс, і написати `MIGRATION.md`: список використань (grep конфігів + запит до traces за `gen_ai.request.model`), таблиця eval старої і нової моделі, кроки canary з датами до дати retirement. (Платний API, < $0.5.)
  en: Pick a model from your provider's deprecations page that your service uses and write `MIGRATION.md`: the list of usages (config grep + a trace query by `gen_ai.request.model`), an eval table for the old vs the new model, and canary steps with dates before the retirement date. (Paid API, < $0.5.)

### Project

uk: Процес релізу для генератора відповідей на тікети з Bitext customer-support: (1) prompts і конфіги моделей — версійовані release bundles (`bundles/*.yaml`: версія prompt, зафіксована модель, параметри, версія tool schema) у registry, а PR зі зміною bundle проходить у CI eval gate на 50+ розмічених тікетах; (2) одна команда (`releasectl`) викатує новий bundle через shadow і canary 5/25/100 зі sticky-розподілом за hash `user_id`; (3) автоматичний аналіз на 200+ запитах з кожного боку відкочує без деплою коду, якщо canary гірший за baseline більше ніж на +2 п.п. помилок, +20% p95 latency, +10% вартості або −5 п.п. pass rate онлайн-судді; (4) rollback на попередній bundle займає менше хвилини, що показано на навчанні з зіпсованим prompt, а журнал релізів фіксує, хто, що і коли змінив. (Платний API, ~$5 з Opus 5.5.)
en: A release process for a reply drafter on Bitext customer-support tickets: (1) prompts and model configs are versioned release bundles (`bundles/*.yaml`: prompt version, pinned model, parameters, tool schema version) in a registry, and a PR that changes a bundle passes an eval gate in CI on 50+ labelled tickets; (2) one command (`releasectl`) rolls out a new bundle through shadow and a 5/25/100 canary with sticky assignment by a hash of `user_id`; (3) automated analysis on 200+ requests per side rolls back without a code deploy when the canary is worse than the baseline by more than +2 pp errors, +20% p95 latency, +10% cost or −5 pp online-judge pass rate; (4) rolling back to the previous bundle takes under a minute, shown in a drill with a broken prompt, and a release log records who changed what and when. (Paid API, ~$5 with Opus 5.5.)

### Quiz: basic

#### 1

uk: Навіщо в prompt registry потрібні labels на кшталт `production`?
en: Why does a prompt registry need labels such as `production`?

- [ ] uk: Щоб версії стали змінними і правки вносилися прямо на місці
  en: So versions turn mutable and fixes are applied in place
- [ ] uk: Щоб модель знала, в якому середовищі вона працює
  en: So the model knows which environment it runs in
- [x] uk: Щоб перемикати активну версію і відкочувати її без деплою коду
  en: To switch the active version and roll it back without a code deploy
- [ ] uk: Щоб prompt шифрувався під час зберігання в production
  en: So the prompt is encrypted at rest while stored in production

why.uk: Версії лишаються незмінними, а label лише вказує, яка з них активна. Перенесення label на іншу версію — це і реліз, і rollback без нової збірки сервісу.
why.en: Versions stay immutable, and a label only points to the active one. Moving the label to another version is both a release and a rollback, without a new service build.

#### 2

uk: Що означає canary-реліз?
en: What does a canary release mean?

- [x] uk: Давати новій версії малу частку реального трафіку і порівнювати метрики
  en: Giving the new version a small share of real traffic and comparing metrics
- [ ] uk: Викатити нову версію лише для внутрішніх співробітників, без production-трафіку
  en: Rolling the new version out only to internal employees, with no production traffic
- [ ] uk: Прогнати нову версію на фіксованому наборі тестових prompts у CI
  en: Running the new version on a fixed set of test prompts in CI
- [ ] uk: Викатити нову версію одразу на всіх користувачів уночі, коли трафіку найменше
  en: Rolling the new version out to all users at once at night, when traffic is lowest

why.uk: Canary обмежує шкоду: якщо нова версія гірша, це помітять на малій частці користувачів і відкотять. Прогін у CI — це офлайн eval, він не замінює перевірку на реальному трафіку.
why.en: A canary limits the damage: if the new version is worse, it shows up on a small share of users and is rolled back. A CI run is an offline eval and does not replace checking on real traffic.

#### 3

uk: Чому розподіл у canary для чат-асистента має бути sticky за користувачем?
en: Why should canary assignment for a chat assistant be sticky per user?

- [ ] uk: Щоб провайдер кешував запити користувача на одному сервері
  en: So the provider caches the user's requests on one server
- [ ] uk: Бо випадковий розподіл заборонено стандартами feature flags
  en: Because feature flag standards forbid random assignment
- [ ] uk: Щоб rollback виконувався для кожного користувача окремо
  en: So rollback is done for each user separately
- [x] uk: Щоб користувач не перескакував між версіями посеред розмови
  en: So a user does not jump between versions mid-conversation

why.uk: Якщо кожен запит розподіляти випадково, одна розмова поєднає відповіді двох версій, що погіршує досвід і змішує метрики. Хеш від `user_id` дає стабільне призначення.
why.en: If each request is assigned at random, one conversation mixes replies from two versions, which hurts the experience and blends the metrics. A hash of `user_id` gives a stable assignment.

#### 4

uk: Сервіс бере prompt з registry, і registry став недоступним. Який дизайн зберігає роботу фічі?
en: A service fetches its prompt from a registry, and the registry goes down. Which design keeps the feature working?

- [ ] uk: Повертати 503, доки registry не відновиться, щоб не віддавати застарілий prompt
  en: Return 503 until the registry recovers, to avoid serving a stale prompt
- [x] uk: Локальний кеш з TTL і остання відома версія як fallback
  en: A local cache with a TTL and the last known version as a fallback
- [ ] uk: Підставити порожній prompt і дати моделі відповідати самостійно
  en: Substitute an empty prompt and let the model answer entirely on its own
- [ ] uk: Нескінченно повторювати запит до registry в шляху обробки
  en: Retry the registry call indefinitely inside the request-handling path

why.uk: Registry не має бути single point of failure для кожного запиту. Кеш з останньою відомою версією робить його збій непомітним для користувачів, а алерт повідомляє команду.
why.en: The registry must not be a single point of failure for every request. A cache with the last known version makes its outage invisible to users, while an alert notifies the team.

#### 5

uk: Провайдер оголосив дату виведення snapshot моделі, яку ви використовуєте. Який правильний перший крок?
en: A provider announced the retirement date of the model snapshot you use. What is the right first step?

- [ ] uk: Нічого не робити до дати: провайдер сам перенаправить запити на нову модель
  en: Wait for the date; the provider will redirect requests to a new model itself
- [ ] uk: Того ж дня перевести весь трафік на найновішу модель цього провайдера
  en: Move all traffic to the provider's newest model on that same day
- [ ] uk: Попросити провайдера продовжити термін для вашого акаунту
  en: Ask the provider to extend the date for your account
- [x] uk: Знайти всі використання, оцінити заміни на evals і спланувати canary
  en: Find every use, evaluate replacements on evals and plan a canary

why.uk: Після дати виведення запити до моделі завершуються помилкою, тож чекати не можна. Різкий перехід без eval ризикує якістю; потрібна інвентаризація, порівняння кандидатів і поступова викатка до дедлайну.
why.en: After the retirement date requests to the model fail, so waiting is not an option. A sudden switch without evals risks quality; you need an inventory, a comparison of candidates and a gradual rollout before the deadline.

#### 6

uk: Які сигнали має порівнювати аналіз canary для LLM-фічі?
en: Which signals should canary analysis for an LLM feature compare?

- [x] uk: Помилки, latency, вартість запиту і сигнал якості
  en: Errors, latency, cost per request and a quality signal
- [ ] uk: Лише частку HTTP-помилок, бо якість онлайн виміряти неможливо
  en: Only the HTTP error rate, because quality cannot be measured online
- [ ] uk: Лише використання CPU і памʼяті подів нової версії
  en: Only the CPU and memory usage of the new version's pods
- [ ] uk: Лише кількість токенів, бо вона відображає якість відповіді
  en: Only the token count, because it reflects answer quality

why.uk: Новий prompt може не давати жодної HTTP-помилки, але відповідати гірше, довше або дорожче. Потрібні і технічні метрики, і хоча б один сигнал якості.
why.en: A new prompt may produce no HTTP errors yet answer worse, longer or more expensively. You need both technical metrics and at least one quality signal.

#### 7

uk: Після релізу якість відповідей упала, але в traces записано лише версію prompt. Що дає id release bundle у кожному trace?
en: After a release answer quality dropped, but traces record only the prompt version. What does a release bundle id in every trace give you?

- [ ] uk: Він замінює потребу в окремому логуванні помилок і latency
  en: It removes the need to log errors and latency separately
- [ ] uk: Він дозволяє провайдеру повторити відповідь з тим самим seed
  en: It lets the provider replay the reply with the same seed
- [x] uk: Видно точну комбінацію prompt, моделі, параметрів і tools
  en: You see the exact mix of prompt, model, parameters and tools
- [ ] uk: Він автоматично блокує релізи, якщо метрики гірші за baseline
  en: It automatically blocks releases whose metrics are worse than the baseline

why.uk: Регресію може спричинити не prompt, а зміна моделі, параметрів генерації чи схеми tools. Один id для всієї комбінації дозволяє групувати метрики за релізом і відкотити його цілком.
why.en: A regression may come not from the prompt but from a change of model, generation parameters or tool schema. One id for the whole combination lets you group metrics by release and roll it back as a unit.

#### 8

uk: У version 7 prompt знайшли друкарську помилку. Чому краще створити version 8, ніж виправити version 7 на місці?
en: A typo was found in version 7 of a prompt. Why create version 8 rather than fix version 7 in place?

- [x] uk: На version 7 посилаються traces і evals, тож вона має бути сталою
  en: Traces and evals refer to version 7, so it must stay fixed
- [ ] uk: Registry фізично не дозволяє змінювати текст, тож інших варіантів немає
  en: The registry physically forbids text edits, so there is no other option
- [ ] uk: Нова версія автоматично проходить повний набір evals і canary
  en: A new version automatically goes through the full eval set and a canary
- [ ] uk: Провайдер моделі кешує prompt за номером версії і не побачить правки
  en: The model provider caches the prompt by version number and would miss the fix

why.uk: Незмінна версія — це гарантія, що «version 7» завжди означає той самий текст. Правка на місці робить старі traces, evals і rollback на цю версію оманливими.
why.en: An immutable version guarantees that "version 7" always means the same text. An in-place edit makes old traces, evals and a rollback to that version misleading.

#### 9

uk: Чим shadow mode відрізняється від canary?
en: How does shadow mode differ from a canary?

- [ ] uk: Shadow обслуговує малу частку користувачів, а canary — внутрішніх співробітників
  en: Shadow serves a small share of users, while a canary serves internal staff
- [ ] uk: Shadow запускається лише в CI на фіксованому наборі, а canary — у production
  en: Shadow runs only in CI on a fixed set, while a canary runs in production
- [ ] uk: Shadow замінює стару версію одразу, а canary — поступово
  en: Shadow replaces the old version at once, while a canary does it gradually
- [x] uk: Кандидат отримує копію запитів, але його відповіді користувачі не бачать
  en: The candidate gets copies of requests, but users never see its replies

why.uk: У shadow кандидат працює на реальних запитах без впливу на користувачів, тож можна порівняти виводи без ризику. Canary вже віддає відповіді нової версії частині користувачів.
why.en: In shadow the candidate runs on real requests with no effect on users, so outputs can be compared without risk. A canary already serves the new version's replies to a share of users.

#### 10

uk: Команда перенесла label `production` назад на попередню версію prompt, але частина подів ще 10 хвилин віддає зламаний prompt. Яка найімовірніша причина?
en: The team moved the `production` label back to the previous prompt version, but some pods keep serving the broken prompt for 10 more minutes. What is the most likely cause?

- [ ] uk: Registry застосовує зміни labels лише після нового деплою сервісу
  en: The registry applies label changes only after a new service deploy
- [x] uk: Сервіс кешує prompt локально, і TTL кешу ще не минув
  en: The service caches the prompt locally, and its TTL has not expired
- [ ] uk: Провайдер моделі тримає старий prompt у своєму prompt cache
  en: The model provider keeps the old prompt in its own prompt cache
- [ ] uk: Rollback через label діє лише для нових користувачів
  en: A label rollback applies only to new users

why.uk: Локальний кеш захищає від збоїв registry, але його TTL задає, як швидко rollback доходить до всіх подів. TTL обирають з огляду на цільовий час rollback або додають примусову інвалідацію.
why.en: A local cache protects against registry outages, but its TTL sets how fast a rollback reaches every pod. The TTL is chosen with the target rollback time in mind, or a forced invalidation is added.

#### 11

uk: Що означає статус deprecated для моделі в провайдера на кшталт Anthropic?
en: What does the deprecated status mean for a model at a provider such as Anthropic?

- [ ] uk: Модель уже недоступна, і запити до неї повертають помилку
  en: The model is already gone, and requests to it return an error
- [ ] uk: Модель доступна лише в batch API за вищою ціною
  en: The model is available only in the batch API at a higher price
- [x] uk: Модель ще працює, але не рекомендована і має дату виведення
  en: It still works, is no longer recommended and has a retirement date
- [ ] uk: Модель автоматично перенаправляє запити на наступника
  en: The model automatically redirects requests to its successor

why.uk: Deprecated — це попередження з дедлайном: модель відповідає, але після дати retirement запити до неї завершуються помилкою. Це час на eval і міграцію, а не вже настала аварія.
why.en: Deprecated is a warning with a deadline: the model still answers, but after the retirement date requests to it fail. It is the time for evals and migration, not an outage that has already happened.

#### 12

uk: Чому canary порівнюють з baseline-групою, що працює в той самий час, а не з метриками старої версії за вчора?
en: Why is a canary compared with a baseline group running at the same time rather than with the old version's metrics from yesterday?

- [x] uk: Умови змінюються з часом, а одночасна група бачить ті самі
  en: Conditions shift over time; a concurrent group sees the same ones
- [ ] uk: Метрики за вчора видаляються після кожного деплою нової версії сервісу
  en: Yesterday's metrics are deleted after every deploy of a new service version
- [ ] uk: Online judge не може оцінювати відповіді, старші за одну годину
  en: An online judge cannot grade replies older than one hour
- [ ] uk: Так вимагає специфікація OpenFeature для будь-яких feature flags
  en: The OpenFeature specification requires it for any feature flag

why.uk: Година доби, тематика запитів і стан провайдера впливають на помилки, latency і якість. Одночасна baseline-група бачить ті самі умови, тож різниця належить саме новій версії.
why.en: Time of day, request topics and the provider's state affect errors, latency and quality. A concurrent baseline group sees the same conditions, so the difference belongs to the new version itself.

#### 13

uk: Що дає OpenFeature у системі feature flags?
en: What does OpenFeature give a feature flag system?

- [ ] uk: Готовий хмарний сервіс для зберігання flags з вбудованим UI
  en: A hosted cloud service for storing flags with a built-in UI
- [ ] uk: Статистичний аналіз canary з автоматичним rollback
  en: Statistical canary analysis with automatic rollback
- [ ] uk: Формат зберігання prompts і їхніх версій у registry
  en: A storage format for prompts and their versions in a registry
- [x] uk: Вендор-нейтральний API для flags із підключуваними providers
  en: A vendor-neutral flag API with pluggable providers

why.uk: OpenFeature — відкритий стандарт і SDK: код викликає один API, а конкретний бекенд flags (локальний файл, LaunchDarkly, flagd тощо) підключається як provider. Зміна вендора не потребує переписування коду.
why.en: OpenFeature is an open standard and SDK: code calls one API, while the actual flag backend (a local file, LaunchDarkly, flagd and so on) plugs in as a provider. Switching vendors does not require rewriting code.

#### 14

uk: Новий bundle уже місяць на 100% трафіку, а flag для перемикання між старою і новою версією досі в коді. Що робити?
en: A new bundle has been at 100% of traffic for a month, and the flag that switches between the old and new versions is still in the code. What do you do?

- [ ] uk: Залишити назавжди, бо flag безкоштовний і завжди допоможе з rollback
  en: Keep it forever, since a flag is free and always helps with a rollback
- [x] uk: Прибрати flag і стару гілку коду, а rollback робити через registry
  en: Remove the flag and the old code path, and roll back through the registry
- [ ] uk: Перевести flag у випадковий режим 50/50, щоб він не застарів
  en: Switch the flag to a random 50/50 mode so that it does not go stale
- [ ] uk: Перейменувати flag на `legacy_` і лишити в коді без змін
  en: Rename the flag with a `legacy_` prefix and leave the code as it is

why.uk: Застарілий flag тримає мертву гілку коду, ускладнює тестування і може випадково повернути стару версію. Release flags мають короткий життєвий цикл, а історію версій зберігає registry.
why.en: A stale flag keeps a dead code path, complicates testing and can accidentally bring the old version back. Release flags have a short life cycle, while the registry keeps the version history.

#### 15

uk: Що таке kill switch для LLM-фічі?
en: What is a kill switch for an LLM feature?

- [ ] uk: Ліміт токенів, після якого провайдер обриває генерацію відповіді
  en: A token limit after which the provider cuts the reply generation short
- [ ] uk: Скрипт, що видаляє всі версії prompt з registry при інциденті
  en: A script that deletes every prompt version from the registry in an incident
- [x] uk: Flag, що миттєво вимикає фічу або вмикає fallback без деплою
  en: A flag that instantly disables the feature or turns on a fallback, no deploy
- [ ] uk: Probe, що перезапускає под, коли модель відповідає занадто довго
  en: A probe that restarts the pod when the model replies too slowly

why.uk: Якщо модель почала шкодити (витік даних, токсичні чи дорогі відповіді), найшвидша реакція — вимкнути фічу або перейти на безпечний fallback одним перемиканням. Деплой коду для цього занадто повільний.
why.en: If the model starts doing harm (data leaks, toxic or costly replies), the fastest response is to disable the feature or switch to a safe fallback with one toggle. A code deploy is too slow for this.

### Quiz: advanced

#### 1

uk: Canary 5% за годину: pass rate online judge 91% проти 93% у baseline, в canary 200 оцінених відповідей, помилок і зростання latency немає. Яке рішення?
en: A 5% canary after one hour: online judge pass rate is 91% versus 93% for the baseline, the canary has 200 graded replies, and there are no errors or latency increases. What is the decision?

- [ ] uk: Негайно відкотити, бо будь-яке падіння якості є регресією
  en: Roll back immediately, because any quality drop is a regression
- [ ] uk: Перейти на 100%, бо в canary немає помилок
  en: Go to 100%, because the canary has no errors
- [x] uk: Різниця в межах шуму для n=200; подовжити canary з жорсткими порогами
  en: The gap is within noise at n=200; extend the canary with hard thresholds
- [ ] uk: Підняти canary до 50% на годину без порогів, щоб швидше набрати дані
  en: Raise the canary to 50% for an hour, skipping thresholds, to go faster

why.uk: При n=200 стандартна похибка pass rate близько 2 процентних пунктів, тож 2 пункти різниці не є доказом регресії. Треба набрати більше даних на тій самій частці трафіку, зберігаючи автоматичний rollback на явні пороги.
why.en: At n=200 the standard error of the pass rate is about 2 percentage points, so a 2-point gap is no proof of regression. Gather more data at the same traffic share while keeping automatic rollback on clear thresholds.

#### 2

uk: Prompts лежать у registry, і їх редагують в UI, оминаючи PR і evals. Правка зламала JSON-вивід, і це стало інцидентом. Яке виправлення процесу найкраще?
en: Prompts live in a registry and are edited in its UI, bypassing PRs and evals. An edit broke JSON output and caused an incident. Which process fix fits best?

- [x] uk: Eval gate перед переносом label `production` і audit log змін
  en: An eval gate before the `production` label moves, plus an audit log
- [ ] uk: Повернути prompts у константи в коді, щоб їх не можна було змінити
  en: Move the prompts back into code constants so that they cannot be changed
- [ ] uk: Дозволяти зміни prompts лише після письмового погодження з провайдером моделі
  en: Allow prompt changes only after written approval from the model provider
- [ ] uk: Додати retries на помилки парсингу JSON, щоб правки prompts стали безпечними
  en: Add retries on JSON parse errors so that prompt edits become harmless

why.uk: Registry цінний саме швидкими змінами без деплою, тож повертати prompts у код — крок назад. Проблема в тому, що зміна не проходила перевірку: label `production` має переноситись лише після eval, а кожна зміна — фіксуватися.
why.en: A registry is valuable precisely for fast changes without a deploy, so moving prompts back into code is a step backwards. The problem is that the change skipped checks: the `production` label should move only after evals, and every change should be recorded.

#### 3

uk: Новий prompt змінив формат витягнутих даних, які зберігаються і читаються іншими сервісами. Через два дні prompt відкотили, і в базі тепер мішанина форматів. Що треба було зробити?
en: A new prompt changed the format of extracted data that is stored and read by other services. Two days later the prompt was rolled back, and the database now holds a mix of formats. What should have been done?

- [ ] uk: Ніколи не відкочувати prompt, а лише виправляти вперед новою версією
  en: Never roll back a prompt; only fix forward with a newer prompt version
- [ ] uk: Під час rollback видаляти всі записи, створені за період canary
  en: Delete every record written during the canary period as part of rollback
- [ ] uk: Проводити canary лише вночі, щоб зачепити менше даних
  en: Run the canary only at night so less data is affected
- [x] uk: Версіонувати схему виводу і позначати кожен запис id релізу
  en: Version the output schema and tag each record with the release id

why.uk: Rollback prompt не відкочує вже записані дані. Якщо зміна торкається контракту, потрібна явна версія схеми, сумісні споживачі і позначка релізу на кожному записі, щоб дані можна було знайти й мігрувати.
why.en: Rolling back a prompt does not roll back data already written. If a change touches a contract, you need an explicit schema version, compatible consumers and a release tag on every record so the data can be found and migrated.

#### 4

uk: Команда хоче проганяти shadow traffic для агента з tools, які надсилають email і створюють тікети. Який головний ризик?
en: A team wants to run shadow traffic for an agent with tools that send emails and create tickets. What is the main risk?

- [ ] uk: Shadow подвоює вартість токенів, тому для агентів він завжди неприйнятний
  en: Shadow doubles the token cost, so it is always unacceptable for agents
- [x] uk: Shadow-виклики виконають реальні дії, якщо tools не замінено заглушками
  en: Shadow calls would trigger real side effects unless tools are stubbed
- [ ] uk: Відповіді shadow за замовчуванням потрапляють до користувачів
  en: Shadow replies reach users by default
- [ ] uk: Shadow traffic ламає sticky-розподіл canary
  en: Shadow traffic breaks the canary's sticky assignment

why.uk: Shadow безпечний лише тоді, коли кандидат нічого не змінює у зовнішньому світі. Для агентів tools з побічними діями переводять у dry-run або заглушки, а порівнюють заплановані дії.
why.en: Shadow is safe only when the candidate changes nothing in the outside world. For agents, tools with side effects are switched to dry-run or stubs, and the planned actions are compared instead.

#### 5

uk: Canary розподіляє користувачів за `hash(user_id) % 100`. Під час переходу 5% → 25% хтось пропонує брати хеш з новою сіллю для кожного етапу. Що не так?
en: A canary assigns users by `hash(user_id) % 100`. When moving from 5% to 25%, someone suggests hashing with a new salt at each stage. What is wrong?

- [ ] uk: Нічого: нова сіль на кожному етапі зменшує упередженість вибірки
  en: Nothing: a new salt at each stage reduces sampling bias
- [ ] uk: Нова сіль збільшить вартість, бо провайдер не кешуватиме prompts
  en: A new salt raises cost because the provider stops caching prompts
- [x] uk: Частина перших 5% повернеться на стару версію посеред розмов
  en: Some of the first 5% would fall back to the old version mid-chat
- [ ] uk: Хеш з сіллю порушує вимоги OpenFeature до детермінованих flags
  en: A salted hash breaks OpenFeature requirements for deterministic flags

why.uk: З тією самою сіллю поріг просто зростає з 5 до 25, тож усі, хто був у canary, там і лишаються. Нова сіль перемішує групи, і користувачі перескакують між версіями, а метрики canary змішуються.
why.en: With the same salt the threshold just grows from 5 to 25, so everyone already in the canary stays there. A new salt reshuffles the groups, so users jump between versions and the canary metrics get mixed.

#### 6

uk: Автоматичний rollback за pass rate online judge дивиться на 15-хвилинні вікна. Canary кілька разів за день сам відкочується і знову вмикається. Як виправити дизайн?
en: Automatic rollback on the online judge pass rate looks at 15-minute windows. The canary rolls itself back and on again several times a day. How do you fix the design?

- [ ] uk: Скоротити вікно до 1 хвилини, щоб реагувати на регресії швидше
  en: Shrink the window to 1 minute to react to regressions faster
- [x] uk: Мінімальна вибірка на рішення; знову вмикає лише людина
  en: A minimum sample per decision; only a human re-enables it
- [ ] uk: Прибрати шумний сигнал якості й лишити тільки помилки та latency
  en: Drop the noisy quality signal and keep only errors and latency
- [ ] uk: Перейти з canary одразу на 100%, бо rollback тепер працює
  en: Go straight from canary to 100%, since rollback works now

why.uk: На малих вікнах pass rate шумить, і пороги перетинаються випадково. Рішення приймають, лише коли набрано достатньо оцінок, а rollback роблять односпрямованим: повторну викатку погоджує людина після розбору.
why.en: In small windows the pass rate is noisy, and thresholds get crossed by chance. Decide only once enough grades are collected, and make rollback one-way: a human approves the next rollout after a review.

#### 7

uk: Shadow порівнює відповіді кандидата і production-версії. Порівняння рядків показує, що 85% відповідей відрізняються. Як правильно оцінити shadow?
en: Shadow compares the replies of the candidate and the production version. A string comparison shows 85% of replies differ. How should shadow be evaluated?

- [x] uk: Порівнювати за задачею і мірити шум, прогнавши baseline двічі
  en: Compare at task level and measure noise by running the baseline twice
- [ ] uk: Поставити `temperature=0` обом версіям і вимагати повного збігу рядків
  en: Set `temperature=0` for both versions and require exact string matches
- [ ] uk: Відкинути кандидата, бо 85% розбіжностей означає 85% регресій
  en: Reject the candidate, because 85% differences means 85% regressions
- [ ] uk: Рахувати лише середню довжину відповіді та вартість кожного з двох варіантів
  en: Count only the average reply length and the cost of each of the two variants

why.uk: Відповіді LLM різняться навіть між двома прогонами однієї версії, тож різниця рядків нічого не каже про якість. Потрібні порівняння на рівні задачі і рівень шуму baseline проти самої себе.
why.en: LLM replies differ even between two runs of the same version, so string differences say nothing about quality. You need task-level comparisons and the noise level of the baseline against itself.

#### 8

uk: Місяць тому команда мігрувала з snapshot X, який уже виведено, на snapshot Y. Тепер bundle на Y дав регресію, і інструмент релізу автоматично відкочується на попередній bundle. Що станеться і що мало бути зроблено?
en: A month ago the team migrated from snapshot X, now retired, to snapshot Y. Now the bundle on Y has regressed, and the release tool automatically rolls back to the previous bundle. What happens, and what should have been in place?

- [ ] uk: Провайдер обслужить X ще 30 днів для rollback; нічого не потрібно
  en: The provider serves X for 30 more days for rollbacks; nothing is needed
- [ ] uk: Rollback спрацює, бо провайдер сам підставить наступника для X
  en: The rollback works, because the provider substitutes X with its successor
- [ ] uk: Запити підуть на Y, бо rollback змінює лише prompt, а не модель
  en: Requests go to Y, because a rollback changes only the prompt, not the model
- [x] uk: Виклики X впадуть; ціль rollback треба перевіряти на доступність
  en: Calls to X fail; rollback targets must be checked for availability

why.uk: Після retirement виклики виведеної моделі повертають помилку, тож «попередній bundle» уже не є безпечним станом. Інструмент має перевіряти доступність цілі rollback, а план міграції — містити запасний bundle на доступній моделі.
why.en: After retirement calls to the retired model return errors, so the "previous bundle" is no longer a safe state. The tool must check that the rollback target is available, and the migration plan must include a fallback bundle on an available model.

#### 9

uk: Нова версія prompt використовує змінну `{customer_tier}`, яку передає лише новий код сервісу. Label `production` перенесли до деплою коду, і запити почали падати. Яке рішення найкраще?
en: A new prompt version uses a `{customer_tier}` variable that only the new service code passes in. The `production` label was moved before the code deploy, and requests started failing. Which fix is best?

- [ ] uk: Заборонити змінні в prompts і зберігати лише статичний, готовий текст
  en: Ban variables in prompts and store only static, fully written text
- [x] uk: Prompt оголошує свої змінні, і сервіс не бере несумісну версію
  en: Prompts declare variables; the service skips incompatible versions
- [ ] uk: Підставляти порожній рядок замість змінної, яку код не передає
  en: Substitute an empty string for any variable the code does not pass
- [ ] uk: Завжди деплоїти код і переносити label однією командою
  en: Always deploy the code and move the label in one command

why.uk: Prompt і код — окремі артефакти з власними циклами релізу, тож між ними потрібен явний контракт. Перевірка сумісності не дасть активувати prompt, який поточний код не може заповнити, а порожні змінні тихо зіпсують відповіді. Спільна команда не рятує: під час rolling deploy старі поди ще читають новий label.
why.en: The prompt and the code are separate artifacts with their own release cycles, so they need an explicit contract. A compatibility check prevents activating a prompt the current code cannot fill, while empty variables would silently spoil replies. A joint command does not help: during a rolling deploy old pods still read the new label.

#### 10

uk: Модель виводять з експлуатації через 6 тижнів. Заміна проходить evals у середньому, але на документах українською якість помітно нижча. Що робити?
en: A model retires in 6 weeks. Its replacement passes evals on average, but quality on Ukrainian documents is clearly lower. What do you do?

- [ ] uk: Викатити заміну на всіх, бо середня метрика пройшла поріг
  en: Roll out the replacement to everyone, since the average metric passed
- [ ] uk: Залишити стару модель після дати виведення лише для цього сегмента
  en: Keep the old model past its retirement date for that segment alone
- [ ] uk: Відкласти міграцію, доки провайдер не випустить кращу модель
  en: Postpone the migration until the provider releases a better model
- [x] uk: Gate за сегментами і свій prompt чи модель для сегмента до дедлайну
  en: Gate per segment, with its own prompt or model by the deadline

why.uk: Середня метрика ховає регресії в окремих сегментах. Дедлайн не дозволяє ні чекати, ні лишити стару модель, тож слабкий сегмент закривають власним prompt чи моделлю, перевіреними на сегментному eval.
why.en: An average metric hides regressions in individual segments. The deadline allows neither waiting nor keeping the old model, so the weak segment gets its own prompt or model, checked on a segment-level eval.

## Skill: kubernetes

uk: Kubernetes для AI-сервісів
en: Kubernetes for AI services
requires: docker-ci

### Description

uk: Pods, Deployments, Services, ConfigMaps і Secrets, resource requests і limits, startup, readiness і liveness probes, rolling updates і graceful shutdown для довгих streaming-зʼєднань. HorizontalPodAutoscaler за CPU і custom metrics (Prometheus Adapter, KEDA), PodDisruptionBudget, GPU node pools через NVIDIA device plugin (`nvidia.com/gpu`), taints і tolerations, пакування в Helm і локальний кластер kind.
en: Pods, Deployments, Services, ConfigMaps and Secrets, resource requests and limits, startup, readiness and liveness probes, rolling updates and graceful shutdown for long streaming connections. HorizontalPodAutoscaler on CPU and custom metrics (Prometheus Adapter, KEDA), PodDisruptionBudget, GPU node pools through the NVIDIA device plugin (`nvidia.com/gpu`), taints and tolerations, Helm packaging and a local kind cluster.

### Sources

- [Kubernetes: Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [Kubernetes: Liveness, readiness and startup probes](https://kubernetes.io/docs/concepts/workloads/pods/probes/)
- [Kubernetes: Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/)
- [Kubernetes: Secrets](https://kubernetes.io/docs/concepts/configuration/secret/)
- [Kubernetes: Schedule GPUs](https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/)
- [NVIDIA device plugin for Kubernetes](https://github.com/NVIDIA/k8s-device-plugin)

### Tasks

- uk: Розгорнути FastAPI-сервіс з LLM-викликами в локальному кластері kind: Deployment з 2 репліками, Service, ConfigMap з налаштуваннями і ключ провайдера з Secret через змінну середовища; перевірити доступ через `kubectl port-forward`.
  en: Deploy a FastAPI service with LLM calls to a local kind cluster: a Deployment with 2 replicas, a Service, a ConfigMap with settings and the provider key from a Secret as an environment variable; check access through `kubectl port-forward`.
- uk: Додати startupProbe, readinessProbe і livenessProbe на окремі endpoints: readiness перевіряє власні залежності (база, завантажений конфіг), liveness — лише сам процес. Показати, що недоступність LLM-провайдера не перезапускає поди.
  en: Add a startupProbe, a readinessProbe and a livenessProbe on separate endpoints: readiness checks the service's own dependencies (database, loaded config), liveness checks only the process itself. Show that an LLM provider outage does not restart the pods.
- uk: Зробити rolling update безпечним для SSE-стрімів: обробити SIGTERM (не приймати нові запити, дочекатися активних стрімів), виставити `terminationGracePeriodSeconds` більше за максимальну тривалість стріму і додати затримку в `preStop`. Перевірити під час `kubectl rollout restart` з довгим стрімом, що жоден стрім не обірвався.
  en: Make rolling updates safe for SSE streams: handle SIGTERM (stop accepting new requests, wait for active streams), set `terminationGracePeriodSeconds` above the longest stream duration and add a delay in `preStop`. Verify during `kubectl rollout restart` with a long stream that no stream was cut.
- uk: Додати endpoint, що "чекає LLM" 2 с (`asyncio.sleep`), задати requests/limits і HPA спершу за CPU, потім KEDA `prometheus` scaler за in-flight requests; k6 з 50 VUs на 5 хв, записати таблицю: варіант, макс. репліки, p95 latency.
  en: Add an endpoint that "waits on the LLM" for 2 s (`asyncio.sleep`), set requests/limits and an HPA first on CPU, then a KEDA `prometheus` scaler on in-flight requests; run k6 with 50 VUs for 5 min and record a table: variant, max replicas, p95 latency.
- uk: Описати маніфести для GPU node pool: NVIDIA device plugin, taint на GPU-нодах, под з `nvidia.com/gpu: 1` у limits, toleration і nodeSelector. У kind без GPU переконатися, що под лишається Pending з `Insufficient nvidia.com/gpu` в events, а CPU-поди на GPU-ноди не потрапляють.
  en: Write manifests for a GPU node pool: the NVIDIA device plugin, a taint on GPU nodes, a pod with `nvidia.com/gpu: 1` in limits, a toleration and a nodeSelector. In kind without a GPU, confirm the pod stays Pending with `Insufficient nvidia.com/gpu` in its events, and that CPU pods do not land on GPU nodes.
- uk: Запакувати сервіс у Helm chart з `values-dev.yaml` і `values-prod.yaml` (репліки, ресурси, HPA) і PodDisruptionBudget; `helm lint` і `helm template` у GitHub Actions проходять.
  en: Package the service as a Helm chart with `values-dev.yaml` and `values-prod.yaml` (replicas, resources, HPA) and a PodDisruptionBudget; `helm lint` and `helm template` pass in GitHub Actions.
- uk: Встановити External Secrets Operator у kind з Vault у dev mode як сховищем і отримати ключ провайдера через `ExternalSecret`, а не з git.
  en: Install External Secrets Operator in kind with Vault in dev mode as the store and get the provider key through an `ExternalSecret`, not from git.

### Project

uk: Деплой FastAPI LLM-gateway із завдання 1 (SSE-стрімінг) у локальний kind-кластер: (1) Helm chart з `values-dev.yaml` і `values-prod.yaml` розгортає gateway з ConfigMap, ключем провайдера з Vault через External Secrets Operator (жодного Secret у git чи у відрендереному chart), startup/readiness/liveness probes і requests/limits; (2) HPA або KEDA scaler за метрикою запитів у обробці масштабує з 2 до щонайменше 4 реплік під k6 (50 VUs, 5 хв) і назад до 2 після нього з 0 помилкових запитів, що записано таблицею: хвилина | репліки | запити в обробці | p95 latency | помилки; (3) `kubectl rollout restart` під час 20+ одночасних стрімів по 60 с і довше завершується з 0 обірваних стрімів за звітом rollout probe (started, completed, broken, refused); (4) маніфести GPU node pool (NVIDIA device plugin, taint, под model server з `nvidia.com/gpu: 1`, toleration і nodeSelector) і `gpu/README.md`, що пояснює, чому под потрапляє лише на GPU-вузли і чому в kind він лишається Pending з `Insufficient nvidia.com/gpu`. Навантажувальні тести й rollout використовують fake-провайдер, що стрімить токени із затримкою; реальний API викликає лише smoke-тест (Платний API, ~$0.1; GPU не потрібен).
en: Deploying the FastAPI LLM gateway from task 1 (SSE streaming) to a local kind cluster: (1) a Helm chart with `values-dev.yaml` and `values-prod.yaml` deploys the gateway with a ConfigMap, the provider key from Vault through External Secrets Operator (no Secret in git or in the rendered chart), startup/readiness/liveness probes and requests/limits; (2) an HPA or KEDA scaler on the in-flight-requests metric scales from 2 to at least 4 replicas under k6 (50 VUs, 5 min) and back to 2 afterwards with 0 failed requests, recorded as a table: minute | replicas | in-flight requests | p95 latency | errors; (3) `kubectl rollout restart` during 20+ concurrent streams of 60 s or longer ends with 0 broken streams, as reported by the rollout probe (started, completed, broken, refused); (4) manifests for a GPU node pool (the NVIDIA device plugin, a taint, a model-server pod with `nvidia.com/gpu: 1`, a toleration and a nodeSelector) and a `gpu/README.md` explaining why the pod lands only on GPU nodes and why in kind it stays Pending with `Insufficient nvidia.com/gpu`. Load tests and rollouts use a fake provider that streams tokens with a delay; only a smoke test calls the real API (Paid API, ~$0.1; no GPU needed).

### Quiz: basic

#### 1

uk: Що відбувається, коли readiness probe не проходить?
en: What happens when a readiness probe fails?

- [ ] uk: Kubelet перезапускає контейнер
  en: The kubelet restarts the container
- [x] uk: Под виключається з endpoints Service, але не перезапускається
  en: The pod leaves the Service endpoints but is not restarted
- [ ] uk: Под видаляється і переплановується на іншу справну ноду кластера
  en: The pod is deleted and rescheduled onto another healthy node in the cluster
- [ ] uk: Deployment відкочується на попередній ReplicaSet
  en: The Deployment rolls back to the previous ReplicaSet

why.uk: Readiness вирішує, чи слати поду трафік; при невдачі под тимчасово виключається з балансування. Перезапуск контейнера — реакція на невдалий liveness probe.
why.en: Readiness decides whether to send the pod traffic; on failure the pod is temporarily taken out of load balancing. Restarting the container is the response to a failed liveness probe.

#### 2

uk: Як за замовчуванням зберігаються значення Kubernetes Secret?
en: How are Kubernetes Secret values stored by default?

- [ ] uk: Шифруються ключем кластера, який може прочитати лише под, що монтує Secret
  en: Encrypted with a cluster key that only the pod mounting the Secret can read
- [ ] uk: Лише в памʼяті нод і ніколи не потрапляють в etcd
  en: Only in node memory, never reaching etcd
- [ ] uk: Як хеші з сіллю, тож застосунок замість самого значення отримує лише хеш
  en: As salted hashes, so the application receives a hash instead of the value
- [x] uk: У base64, без шифрування в etcd, якщо не ввімкнено encryption at rest
  en: Base64-encoded, unencrypted in etcd unless encryption at rest is on

why.uk: Base64 — це кодування, а не шифрування. Для захисту вмикають encryption at rest, обмежують доступ через RBAC і часто беруть секрети із зовнішнього сховища.
why.en: Base64 is an encoding, not encryption. Protection comes from enabling encryption at rest, restricting access with RBAC and often pulling secrets from an external store.

#### 3

uk: Як контейнер запитує один GPU, коли в кластері встановлено NVIDIA device plugin?
en: How does a container request one GPU when the NVIDIA device plugin is installed in the cluster?

- [x] `resources.limits: {nvidia.com/gpu: 1}`
- [ ] `resources.requests: {gpu: 1}`
- [ ] `nodeSelector: {nvidia.com/gpu.present: "true"}`
- [ ] `runtimeClassName: gpu`

why.uk: Device plugin реєструє розширений ресурс `nvidia.com/gpu`, який задають у limits (requests, якщо вказані, мають дорівнювати limits). nodeSelector лише обирає ноду, але не резервує GPU.
why.en: The device plugin registers the extended resource `nvidia.com/gpu`, which is set in limits (requests, if given, must equal limits). A nodeSelector only picks a node and does not reserve a GPU.

#### 4

uk: Для чого потрібен startupProbe?
en: What is a startupProbe for?

- [ ] uk: Він запускається після кожного rolling update, щоб прогріти всі кеші
  en: It runs once after every rolling update to warm caches before traffic
- [ ] uk: Він перевіряє готовність ноди перед плануванням пода
  en: It checks node readiness before the pod is scheduled
- [x] uk: Він відкладає liveness і readiness, доки повільний застосунок не стартує
  en: It holds off liveness and readiness checks until a slow app has started
- [ ] uk: Він замінює readiness probe для stateless-застосунків
  en: It replaces the readiness probe for stateless apps

why.uk: Поки startupProbe не пройшов, інші probes не виконуються, тож liveness не вбʼє под, який ще завантажує модель чи прогріває залежності. Після успіху працюють звичайні probes.
why.en: Until the startupProbe succeeds, the other probes do not run, so liveness will not kill a pod still loading a model or warming dependencies. After success the regular probes take over.

#### 5

uk: HPA масштабує Deployment за утилізацією CPU. Що обовʼязково має бути задано?
en: An HPA scales a Deployment on CPU utilization. What must be set?

- [ ] uk: CPU limits, рівні місткості ноди
  en: CPU limits equal to the node capacity
- [ ] uk: PodDisruptionBudget для Deployment
  en: A PodDisruptionBudget for the Deployment
- [ ] uk: Service типу LoadBalancer
  en: A Service of type LoadBalancer
- [x] uk: CPU requests у контейнерів
  en: CPU requests on the containers

why.uk: Утилізація рахується як відсоток від requests; без них HPA не може обчислити ціль. Limits, PDB і тип Service на цей розрахунок не впливають.
why.en: Utilization is computed as a percentage of requests; without them the HPA cannot compute the target. Limits, a PDB and the Service type do not affect this calculation.

#### 6

uk: Що означає `maxSurge: 1` і `maxUnavailable: 0` у стратегії RollingUpdate?
en: What do `maxSurge: 1` and `maxUnavailable: 0` mean in a RollingUpdate strategy?

- [ ] uk: За добу можна оновити лише один под
  en: Only one pod may be updated per day
- [x] uk: Спершу додається новий под, а старий прибирається після його готовності
  en: A new pod is added first; an old one goes only once it is ready
- [ ] uk: Оновлення призупиняється, якщо будь-який под недоступний довше хвилини
  en: The update pauses if any pod stays unavailable for more than a minute
- [ ] uk: Усі старі поди видаляються одразу, а потім стартує один новий
  en: All old pods are removed at once, then one new pod starts

why.uk: `maxSurge: 1` дозволяє один под понад бажану кількість, а `maxUnavailable: 0` забороняє зменшувати кількість готових подів. Тож оновлення йде по одному поду без втрати місткості.
why.en: `maxSurge: 1` allows one pod above the desired count, and `maxUnavailable: 0` forbids reducing the number of ready pods. So the update proceeds one pod at a time without losing capacity.

#### 7

uk: Контейнер має `requests: {cpu: 500m, memory: 1Gi}` і `limits: {cpu: 1, memory: 1Gi}`. Який QoS class отримає под?
en: A container has `requests: {cpu: 500m, memory: 1Gi}` and `limits: {cpu: 1, memory: 1Gi}`. Which QoS class does the pod get?

- [ ] `Guaranteed`
- [x] `Burstable`
- [ ] `BestEffort`
- [ ] `Critical`

why.uk: `Guaranteed` вимагає, щоб requests дорівнювали limits і для CPU, і для памʼяті в кожному контейнері; тут CPU requests менші за limits. `BestEffort` — коли requests і limits не задано зовсім.
why.en: `Guaranteed` requires requests to equal limits for both CPU and memory in every container; here the CPU request is below the limit. `BestEffort` is when no requests or limits are set at all.

#### 8

uk: Що відбувається, коли контейнер перевищує свій memory limit, і що — коли CPU limit?
en: What happens when a container exceeds its memory limit, and what when it exceeds its CPU limit?

- [ ] uk: В обох випадках контейнер негайно перезапускається
  en: In both cases the container restarts at once
- [ ] uk: В обох випадках под переводиться на іншу ноду
  en: In both cases the pod moves to another node
- [ ] uk: Памʼять стискається у swap, а CPU-перевищення вбиває процес
  en: Memory is pushed to swap, and a CPU overrun kills the process
- [x] uk: Памʼять — OOMKilled, а CPU лише throttling
  en: Memory means OOMKilled; CPU just means throttling

why.uk: Памʼять не можна забрати назад, тож процес, що перевищив limit, вбиває OOM killer. CPU — стисливий ресурс, і контейнер просто отримує менше процесорного часу, що проявляється як зростання latency.
why.en: Memory cannot be taken back, so a process over its limit is killed by the OOM killer. CPU is a compressible resource, and the container simply gets less CPU time, which shows up as higher latency.

#### 9

uk: Новий под лишається Pending з `Insufficient memory`, хоча метрики показують, що ноди використовують лише 30% памʼяті. Чому?
en: A new pod stays Pending with `Insufficient memory`, although metrics show the nodes use only 30% of their memory. Why?

- [x] uk: Scheduler рахує суму requests на ноді, а не фактичне споживання
  en: The scheduler sums requests on a node, not actual usage
- [ ] uk: Scheduler бронює для кожного пода памʼять, рівну його limits
  en: The scheduler reserves memory equal to its limits for every pod
- [ ] uk: Метрики памʼяті оновлюються лише раз на добу
  en: Memory metrics refresh only once a day
- [ ] uk: Kubernetes залишає вільними 70% памʼяті кожної ноди для системи
  en: Kubernetes keeps 70% of each node's memory free for the system

why.uk: Планування спирається на requests: под потрапляє на ноду, лише якщо allocatable мінус requests уже розміщених подів вміщує його requests. Завищені requests блокують ноди, навіть коли реальне навантаження низьке.
why.en: Scheduling relies on requests: a pod lands on a node only if allocatable minus the requests of pods already there fits its requests. Inflated requests block nodes even when real load is low.

#### 10

uk: Від чого захищає PodDisruptionBudget з `minAvailable: 2` для Deployment з 3 репліками?
en: What does a PodDisruptionBudget with `minAvailable: 2` protect against for a Deployment with 3 replicas?

- [ ] uk: Від падіння ноди: Kubernetes не дасть їй вимкнутися, поки є поди
  en: From a node crash: Kubernetes will not let it go down while pods remain
- [ ] uk: Від перевищення памʼяті: под не отримає OOMKilled
  en: From memory overruns: the pod will not be OOMKilled
- [x] uk: Від виселень через drain, після яких лишилося б менше 2 подів
  en: From evictions via drain that would leave fewer than 2 pods
- [ ] uk: Від будь-якого видалення подів, включно з rolling update Deployment
  en: From any pod deletion, rolling updates included

why.uk: PDB діє на добровільні збої через Eviction API: drain ноди, оновлення кластера, autoscaler. Апаратний збій ноди він не зупинить, а rolling update Deployment регулюють `maxUnavailable` і `maxSurge`, а не PDB.
why.en: A PDB applies to voluntary disruptions through the Eviction API: node drains, cluster upgrades, the autoscaler. It cannot stop a node hardware failure, and a Deployment's rolling update is governed by `maxUnavailable` and `maxSurge`, not by the PDB.

#### 11

uk: Налаштування передано в под через `envFrom` з ConfigMap. Команда змінила ConfigMap. Що побачить запущений под?
en: Settings reach a pod through `envFrom` from a ConfigMap. The team changed the ConfigMap. What does the running pod see?

- [ ] uk: Нові значення за кілька секунд, бо kubelet оновлює змінні середовища
  en: The new values within seconds, because the kubelet updates env variables
- [x] uk: Старі значення до перезапуску пода, наприклад `kubectl rollout restart`
  en: Old values until the pod restarts, e.g. via `kubectl rollout restart`
- [ ] uk: Под автоматично перезапускається, щойно ConfigMap змінився
  en: The pod restarts automatically as soon as the ConfigMap changes
- [ ] uk: Под падає з помилкою, бо ConfigMap не можна змінювати під час роботи
  en: The pod crashes, because a ConfigMap cannot change while it is in use

why.uk: Змінні середовища читаються лише при старті контейнера. ConfigMap, змонтований як volume (без `subPath`), з часом оновлюється у файлах, але застосунок має сам перечитати їх.
why.en: Environment variables are read only when the container starts. A ConfigMap mounted as a volume (without `subPath`) is eventually updated in its files, but the application must reread them itself.

#### 12

uk: На ноду з робочими подами додали taint з ефектом `NoSchedule`. Що станеться з подами, які вже там працюють і не мають відповідної toleration?
en: A taint with the `NoSchedule` effect was added to a node with running pods. What happens to pods already running there without a matching toleration?

- [x] uk: Працюють далі; taint впливає лише на нове планування
  en: They keep running; the taint affects only new scheduling
- [ ] uk: Їх одразу виселяють і переплановують на інші ноди
  en: They are evicted at once and rescheduled onto other nodes
- [ ] uk: Їх виселяють після `tolerationSeconds`, заданого в taint
  en: They are evicted after the `tolerationSeconds` set in the taint
- [ ] uk: Вони переходять у стан Pending до зняття taint
  en: They go into the Pending state until the taint is removed

why.uk: `NoSchedule` лише забороняє розміщувати нові поди без toleration. Виселення вже запущених подів дає ефект `NoExecute`, і саме для нього в toleration задають `tolerationSeconds`.
why.en: `NoSchedule` only forbids placing new pods without a toleration. Evicting pods that are already running is what the `NoExecute` effect does, and that is where a toleration's `tolerationSeconds` applies.

#### 13

uk: Service створено, поди Running і Ready, але запити до Service не доходять, а `kubectl get endpointslices` не показує жодної адреси. Найімовірніша причина?
en: A Service exists and its pods are Running and Ready, but requests to the Service go nowhere, and `kubectl get endpointslices` shows no addresses. What is the most likely cause?

- [ ] uk: Service має тип ClusterIP, а для доступу потрібен LoadBalancer
  en: The Service is of type ClusterIP, and access needs a LoadBalancer
- [ ] uk: У Deployment занадто мало реплік для створення endpoints
  en: The Deployment has too few replicas for endpoints to be created
- [ ] uk: Поди мають readinessProbe, а Service працює лише без неї
  en: The pods have a readinessProbe, and a Service works only without one
- [x] uk: `selector` у Service не збігається з labels подів
  en: The Service `selector` does not match the pod labels

why.uk: Service знаходить поди лише за labels із `selector`; одна розбіжність у назві чи значенні label дає порожні endpoints. Тип Service і кількість реплік на це не впливають.
why.en: A Service finds pods only by the labels in its `selector`; a single mismatch in a label name or value leaves the endpoints empty. The Service type and the replica count do not affect this.

#### 14

uk: Воркер обробляє документи з черги, і вночі черга порожня годинами. Як масштабувати його до нуля реплік і назад за довжиною черги?
en: A worker processes documents from a queue, and at night the queue is empty for hours. How do you scale it to zero replicas and back on queue length?

- [ ] uk: Задати в звичайному HPA `minReplicas: 0` і ціль за CPU
  en: Set `minReplicas: 0` in a plain HPA with a CPU target
- [ ] uk: Видаляти Deployment cron-задачею вночі і створювати вранці
  en: Delete the Deployment with a cron job at night and recreate it in the morning
- [x] uk: KEDA `ScaledObject` зі scaler для черги, що активує поди з нуля
  en: A KEDA `ScaledObject` with a queue scaler that activates pods from zero
- [ ] uk: PodDisruptionBudget з `maxUnavailable: 100%`
  en: A PodDisruptionBudget with `maxUnavailable: 100%`

why.uk: KEDA сама переводить workload з 0 на 1 репліку за подією в черзі, а від 1 до N масштабує через HPA, який вона створює. Звичайний HPA за замовчуванням не опускається нижче 1 репліки, а CPU порожньої черги нічого не скаже.
why.en: KEDA itself moves the workload from 0 to 1 replica on a queue event and scales from 1 to N through an HPA it creates. By default a plain HPA does not go below 1 replica, and CPU says nothing about an empty queue.

#### 15

uk: Після оновлення image нові поди Deployment не проходять readinessProbe. Що Deployment робить за замовчуванням?
en: After an image update the Deployment's new pods fail their readinessProbe. What does the Deployment do by default?

- [ ] uk: Автоматично відкочується на попередній ReplicaSet після кількох невдач
  en: It automatically rolls back to the previous ReplicaSet after a few failures
- [x] uk: Rollout зупиняється і після `progressDeadlineSeconds` стає невдалим
  en: The rollout stalls and is marked as failed after `progressDeadlineSeconds`
- [ ] uk: Видаляє всі старі поди, щоб звільнити ресурси для нових
  en: It deletes all old pods to free resources for the new ones
- [ ] uk: Вимикає readinessProbe у нових подах і продовжує оновлення
  en: It disables the readinessProbe in new pods and continues the update

why.uk: Deployment не замінює старі поди, доки нові не готові (у межах `maxUnavailable`), тож старі продовжують обслуговувати трафік. Автоматичного rollback немає: умова `Progressing` стає `False`, а відкат роблять `kubectl rollout undo` або інструменти на кшталт Argo Rollouts.
why.en: A Deployment does not replace old pods until new ones are ready (within `maxUnavailable`), so the old ones keep serving traffic. There is no automatic rollback: the `Progressing` condition turns `False`, and the rollback is done with `kubectl rollout undo` or tools such as Argo Rollouts.

### Quiz: advanced

#### 1

uk: LivenessProbe сервісу робить тестовий запит до LLM-провайдера. Що станеться під час збою провайдера?
en: A service's livenessProbe sends a test request to the LLM provider. What happens during a provider outage?

- [x] uk: Усі поди циклічно перезапускаються, і частковий збій стає повним
  en: Every pod restarts in a loop, and a partial outage becomes a full one
- [ ] uk: Нічого: kubelet ігнорує зовнішні залежності в probes
  en: Nothing: the kubelet ignores external dependencies in its probes
- [ ] uk: Поди стануть unready, і трафік зупиниться — це бажана поведінка
  en: The pods become unready and traffic stops, which is desired
- [ ] uk: Kubernetes автоматично переключить трафік в інший регіон
  en: Kubernetes automatically switches traffic to another region

why.uk: Невдалий liveness перезапускає контейнер, але перезапуск не лагодить провайдера, тож поди потрапляють у CrashLoopBackOff і перестають обслуговувати навіть запити без LLM. Liveness має перевіряти лише сам процес, а збій провайдера обробляють fallback і circuit breaker.
why.en: A failed liveness check restarts the container, but a restart does not fix the provider, so the pods fall into CrashLoopBackOff and stop serving even requests that need no LLM. Liveness should check only the process itself, while a provider outage is handled by fallbacks and a circuit breaker.

#### 2

uk: Сервіс здебільшого чекає на відповіді LLM API. HPA налаштовано на 70% CPU. У пік latency росте, черга запитів збільшується, а HPA не масштабує. Чому і що змінити?
en: A service mostly waits on LLM API replies. Its HPA targets 70% CPU. At peak, latency rises and the request queue grows, but the HPA does not scale. Why, and what do you change?

- [ ] uk: HPA не бачить навантаження без VerticalPodAutoscaler; додати VPA поруч з ним
  en: The HPA cannot see load without a VerticalPodAutoscaler; add a VPA next to it
- [ ] uk: HPA рахує CPU від limits, а не від requests; підняти limits до розміру ноди
  en: The HPA measures CPU against limits, not requests; raise limits to the node size
- [ ] uk: Для Python-застосунків HPA читає лише памʼять; перейти на ціль за памʼяттю
  en: For Python apps the HPA reads only memory; switch to a memory target
- [x] uk: Поди чекають на мережу і CPU лишається низьким; масштабувати за запитами в обробці
  en: Pods wait on the network and CPU stays low; scale on in-flight requests

why.uk: I/O-bound сервіс вичерпує ліміт одночасних запитів чи зʼєднань задовго до CPU. Метрика, що відображає навантаження, — кількість запитів у обробці або довжина черги, через Prometheus Adapter чи KEDA.
why.en: An I/O-bound service runs out of concurrent requests or connections long before CPU. The metric that reflects load is in-flight requests or queue length, exposed through Prometheus Adapter or KEDA.

#### 3

uk: На дорогих GPU-нодах опиняються звичайні CPU-поди, і поди з моделями лишаються Pending. Що виправити?
en: Ordinary CPU pods end up on expensive GPU nodes, and model pods stay Pending. What do you fix?

- [ ] uk: Дати CPU-подам нижчий priority, щоб їх витісняли
  en: Give CPU pods a lower priority so they get evicted
- [x] uk: Taint на GPU-нодах, tolerations і affinity лише для GPU-навантажень
  en: Taint GPU nodes; give only GPU workloads tolerations and affinity
- [ ] uk: Додати nodeSelector лише GPU-подам, а решту подів не змінювати
  en: Add a nodeSelector to GPU pods only and leave other pods as is
- [ ] uk: Вказати в CPU-подах `nvidia.com/gpu: 0`
  en: Set `nvidia.com/gpu: 0` in CPU pods

why.uk: nodeSelector притягує GPU-поди, але не заважає іншим подам займати ці ноди. Taint відштовхує всі поди без відповідної toleration, а affinity гарантує, що GPU-навантаження потрапить саме туди.
why.en: A nodeSelector attracts GPU pods but does not stop other pods from taking those nodes. A taint repels every pod without a matching toleration, and affinity ensures the GPU workload lands there.

#### 4

uk: Під час rolling update деякі нові запити отримують connection reset одразу після початку видалення пода, хоча graceful shutdown реалізовано. Найімовірніша причина?
en: During a rolling update some new requests get a connection reset right after pod deletion starts, although graceful shutdown is implemented. What is the most likely cause?

- [ ] uk: Занадто малий `periodSeconds` у readinessProbe нових подів сервісу
  en: A `periodSeconds` in the readinessProbe that is too short
- [ ] uk: Завеликий `maxSurge` у стратегії оновлення
  en: A `maxSurge` in the update strategy that is too large
- [x] uk: Под перестає слухати раніше, ніж його прибрали з endpoints
  en: The pod stops listening before it leaves the endpoints
- [ ] uk: Увімкнений `sessionAffinity` у Service
  en: `sessionAffinity` enabled on the Service

why.uk: SIGTERM і видалення пода з endpoints відбуваються паралельно, і kube-proxy та балансувальники ще кілька секунд шлють трафік на старий под. Коротка затримка в `preStop` перед зупинкою слухача закриває це вікно.
why.en: SIGTERM and removing the pod from the endpoints happen in parallel, and kube-proxy and load balancers keep sending traffic to the old pod for a few seconds. A short `preStop` delay before the listener stops closes that window.

#### 5

uk: Python-сервіс має `limits.cpu: 1`, середнє використання CPU — 40%, але p99 latency має регулярні сплески по 100 мс. Що найімовірніше і що змінити?
en: A Python service has `limits.cpu: 1`, average CPU use is 40%, yet p99 latency shows regular 100 ms spikes. What is the most likely cause, and what do you change?

- [ ] uk: Бракує памʼяті; підняти memory limit удвічі, щоб прибрати GC-паузи
  en: Memory is short; double the memory limit to remove GC pauses
- [ ] uk: Kubelet перезапускає под; додати startupProbe
  en: The kubelet restarts the pod; add a startupProbe
- [ ] uk: Service балансує нерівномірно; ввімкнути `sessionAffinity`
  en: The Service balances unevenly; enable `sessionAffinity`
- [x] uk: CFS throttling; задати CPU requests і прибрати або підняти limit
  en: CFS throttling; set CPU requests and drop or raise the CPU limit

why.uk: CPU limit застосовується в межах коротких періодів CFS, тож короткий сплеск вичерпує квоту і потоки чекають до наступного періоду, хоча середнє низьке. Гарантію ресурсу дають requests, тому для чутливих до latency сервісів CPU limit часто прибирають або піднімають.
why.en: A CPU limit is enforced over short CFS periods, so a brief burst exhausts the quota and threads wait for the next period even though the average is low. Requests are what guarantee the resource, so for latency-sensitive services the CPU limit is often removed or raised.

#### 6

uk: HPA має дві метрики: CPU з ціллю 70% і запити в обробці з ціллю 20 на под. За CPU потрібно 3 репліки, а за запитами — 8. Скільки реплік встановить HPA?
en: An HPA has two metrics: CPU with a 70% target and in-flight requests with a target of 20 per pod. CPU calls for 3 replicas, and in-flight requests for 8. How many replicas does the HPA set?

- [ ] uk: 3, бо CPU — основна метрика HPA
  en: 3, because CPU is the primary HPA metric
- [ ] uk: 5, бо HPA бере середнє між метриками
  en: 5, because the HPA averages the metrics
- [x] uk: 8, бо HPA бере найбільшу з пропозицій
  en: 8, because the HPA takes the largest proposal
- [ ] uk: Жодної: HPA з кількома метриками стає невалідним
  en: None: an HPA with several metrics is invalid

why.uk: HPA рахує бажану кількість реплік для кожної метрики окремо і обирає максимум, щоб жодна з них не лишилася перевантаженою. Межі задають `minReplicas` і `maxReplicas`.
why.en: The HPA computes the desired replica count for each metric separately and picks the maximum, so that none of them stays overloaded. `minReplicas` and `maxReplicas` set the bounds.

#### 7

uk: Под self-hosted моделі на GPU стартує 10 хвилин через завантаження ваг. Під раптовим сплеском трафіку HPA додає поди, але вони готові, коли пік уже минув. Яке рішення найкраще?
en: A self-hosted model pod on a GPU takes 10 minutes to start because it loads weights. Under a sudden traffic spike the HPA adds pods, but they are ready only after the peak has passed. Which solution fits best?

- [x] uk: Запас у `minReplicas`, кеш ваг на ноді і довший startupProbe
  en: Spare `minReplicas`, a node weight cache and a longer startupProbe
- [ ] uk: Підняти `maxReplicas`, щоб HPA додавав більше подів за один крок
  en: Raise `maxReplicas` so that the HPA adds more pods in a single step
- [ ] uk: Прибрати readinessProbe, щоб нові поди отримували трафік одразу
  en: Remove the readinessProbe so that new pods get traffic at once
- [ ] uk: Замінити HPA на PodDisruptionBudget з `minAvailable: 100%`
  en: Replace the HPA with a PodDisruptionBudget with `minAvailable: 100%`

why.uk: HPA реагує на навантаження, але не прискорює старт, тож для повільних подів потрібен запас місткості і коротший шлях до ваг. Без readinessProbe трафік прийшов би на под, що ще не завантажив модель.
why.en: The HPA reacts to load but does not speed up startup, so slow pods need spare capacity and a shorter path to the weights. Without a readinessProbe, traffic would reach a pod that has not loaded the model yet.

#### 8

uk: Для Deployment з 2 репліками задали PodDisruptionBudget з `minAvailable: 2`. Що буде під час планового оновлення нод кластера?
en: A Deployment with 2 replicas has a PodDisruptionBudget with `minAvailable: 2`. What happens during a planned cluster node upgrade?

- [ ] uk: Оновлення пройде без простою, бо PDB гарантує 2 поди
  en: The upgrade runs with no downtime, because the PDB guarantees 2 pods
- [x] uk: Drain ноди зависне, бо жодне виселення не дозволено
  en: The node drain hangs, because no eviction is allowed
- [ ] uk: Kubernetes тимчасово створить третю репліку перед виселенням
  en: Kubernetes temporarily creates a third replica before evicting
- [ ] uk: PDB ігнорується, бо оновлення нод не є добровільним збоєм
  en: The PDB is ignored, because node upgrades are not voluntary disruptions

why.uk: Eviction API не дозволить виселити под, якщо після цього лишиться менше 2 готових, а Kubernetes не додає реплік заради PDB. Тож `minAvailable` має бути менше за кількість реплік (або `maxUnavailable: 1`), інакше оновлення кластера блокуються.
why.en: The Eviction API will not evict a pod if fewer than 2 ready ones would remain, and Kubernetes does not add replicas for the sake of a PDB. So `minAvailable` must be below the replica count (or `maxUnavailable: 1`), otherwise cluster upgrades get blocked.

#### 9

uk: На вузлі з 8 GPU працюють 8 невеликих моделей, кожна з `nvidia.com/gpu: 1`, і кожна завантажує GPU на 10%. Як підвищити утилізацію і яка ціна?
en: A node with 8 GPUs runs 8 small models, each with `nvidia.com/gpu: 1`, and each keeps its GPU 10% busy. How do you raise utilization, and at what cost?

- [ ] uk: Задати `nvidia.com/gpu: 0.1`, бо GPU ділиться дробовими requests
  en: Set `nvidia.com/gpu: 0.1`, since GPUs split by fractional requests
- [ ] uk: Прибрати GPU з limits, щоб усі поди бачили всі GPU ноди без обмежень
  en: Drop GPUs from limits so that every pod sees all the node's GPUs freely
- [x] uk: Time-slicing або MIG; time-slicing не ізолює памʼять
  en: Time-slicing or MIG; time-slicing gives no memory isolation
- [ ] uk: Додати HPA за утилізацією GPU, щоб він зменшив кількість GPU на под
  en: Add an HPA on GPU utilization so that it reduces the GPUs per pod

why.uk: `nvidia.com/gpu` — цілочисельний розширений ресурс, тож дробові значення невалідні. NVIDIA device plugin може оголосити один GPU як кілька ресурсів через time-slicing (без ізоляції памʼяті і збоїв) або розділити його апаратно через MIG на підтримуваних GPU.
why.en: `nvidia.com/gpu` is an integer extended resource, so fractional values are invalid. The NVIDIA device plugin can advertise one GPU as several resources through time-slicing (with no memory or fault isolation) or partition it in hardware with MIG on supported GPUs.

#### 10

uk: На ноді нестача памʼяті. Под gateway має memory request 256Mi, limit 4Gi і реально споживає 2Gi. Kubelet виселяє саме його, а сусідні поди лишаються. Чому і що змінити?
en: A node is under memory pressure. A gateway pod has a 256Mi memory request, a 4Gi limit and actually uses 2Gi. The kubelet evicts exactly this pod, while its neighbours stay. Why, and what do you change?

- [ ] uk: Kubelet виселяє под з найбільшим limit; знизити limit до 2Gi чи нижче
  en: The kubelet evicts the pod with the largest limit; lower the limit to 2Gi
- [ ] uk: Виселення випадкове; додати PodDisruptionBudget для gateway
  en: Eviction is random; add a PodDisruptionBudget for the gateway
- [ ] uk: Под без toleration до memory pressure; додати toleration
  en: The pod lacks a memory-pressure toleration; add one
- [x] uk: Под найбільше перевищує request; підняти request до споживання
  en: The pod exceeds its request the most; set the request near real usage

why.uk: При node-pressure eviction kubelet спершу обирає поди, чиє споживання перевищує requests, з урахуванням priority і розміру перевищення. Реалістичний memory request (або requests = limits для Guaranteed) захищає под і дає scheduler правдиву картину.
why.en: Under node-pressure eviction the kubelet first picks pods whose usage exceeds their requests, factoring in priority and the size of the overrun. A realistic memory request (or requests = limits for Guaranteed) protects the pod and gives the scheduler a true picture.
