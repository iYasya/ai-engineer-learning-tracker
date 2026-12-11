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

- uk: Підключити OpenTelemetry SDK до FastAPI-сервісу з OTLP-експортом в OTel Collector і Jaeger (або Langfuse) через docker compose і побачити span HTTP-запиту з дочірнім span LLM-виклику.
  en: Wire the OpenTelemetry SDK into a FastAPI service with OTLP export to an OTel Collector and Jaeger (or Langfuse) via docker compose, and see the HTTP request span with a child span for the LLM call.
- uk: Вручну інструментувати LLM-виклик за GenAI semantic conventions: назва span `chat {model}`, kind `CLIENT`, `gen_ai.operation.name`, `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.usage.input_tokens` і `gen_ai.usage.output_tokens`. Для streaming закривати span після останнього чанка і записувати час до першого чанка.
  en: Instrument an LLM call by hand following the GenAI semantic conventions: span name `chat {model}`, kind `CLIENT`, `gen_ai.operation.name`, `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.response.model`, `gen_ai.usage.input_tokens` and `gen_ai.usage.output_tokens`. For streaming, end the span after the last chunk and record the time to the first chunk.
- uk: Передати trace context через чергу задач: додати `traceparent` у повідомлення під час постановки задачі, витягнути його у воркері й показати один trace від HTTP-запиту до фонового LLM-виклику.
  en: Propagate trace context through a job queue: add `traceparent` to the message when enqueuing, extract it in the worker, and show one trace from the HTTP request to the background LLM call.
- uk: Експортувати histograms latency і токенів з атрибутами низької cardinality (model, feature, status), порахувати в Grafana вартість за фічею на день за конфігом цін і показати, чому `user_id` має бути атрибутом span, а не label метрики.
  en: Export latency and token histograms with low-cardinality attributes (model, feature, status), compute cost per feature per day in Grafana from a price config, and show why `user_id` belongs on span attributes, not metric labels.
- uk: Увімкнути запис вмісту prompts і відповідей лише в staging, а для production додати маскування email і телефонів у Collector (`redaction` або `transform` processor) і перевірити тестовим trace, що в backend нічого не потрапляє у відкритому вигляді.
  en: Enable capture of prompt and response content only in staging; for production add masking of emails and phone numbers in the Collector (`redaction` or `transform` processor) and confirm with a test trace that nothing reaches the backend in clear text.
- uk: Налаштувати tail sampling у Collector: зберігати всі traces з помилками і з тривалістю понад 10 секунд та 5% решти. Під навантаженням перевірити, що жоден trace з помилкою не загубився.
  en: Configure tail sampling in the Collector: keep every trace with an error or a duration above 10 seconds, plus 5% of the rest. Under load, confirm that no trace with an error was lost.
- uk: Налаштувати структуровані JSON-логи з `trace_id` і `span_id` у кожному записі, щоб із запису логу можна було перейти до trace у backend.
  en: Set up structured JSON logs with `trace_id` and `span_id` on every record, so a log line leads straight to its trace in the backend.
- uk: Надіслати traces LangGraph-агента в LangSmith і ті самі traces через OpenTelemetry в Langfuse; порівняти, що видно в кожному (кроки графа, tool calls, токени, вартість), і вартість та lock-in кожного варіанта.
  en: Send a LangGraph agent's traces to LangSmith and the same traces through OpenTelemetry to Langfuse; compare what each shows (graph steps, tool calls, tokens, cost) and the cost and lock-in of each option.

### Project

uk: Observability stack для LLM-сервісу: (1) docker compose з застосунком, OTel Collector, trace backend (Jaeger, Tempo або Langfuse), Prometheus і Grafana піднімається однією командою; (2) кожен LLM-виклик — span за GenAI semantic conventions, повʼязаний з HTTP-запитом і фоновими задачами в одному trace; (3) дашборд Grafana з p50/p95 latency, TTFT, токенами і вартістю за фічею та моделлю і часткою помилок за провайдером; (4) tail sampling зберігає всі traces з помилками й повільні, вміст prompts маскується, а алерт спрацьовує, коли частка помилок або погодинна вартість перевищує поріг.
en: An observability stack for an LLM service: (1) docker compose with the app, an OTel Collector, a trace backend (Jaeger, Tempo or Langfuse), Prometheus and Grafana starts with one command; (2) every LLM call is a span following the GenAI semantic conventions, linked to the HTTP request and background jobs in one trace; (3) a Grafana dashboard with p50/p95 latency, TTFT, tokens and cost per feature and model, and error rate per provider; (4) tail sampling keeps every error and slow trace, prompt content is masked, and an alert fires when the error rate or the hourly cost crosses a threshold.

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
- uk: Реалізувати власний token bucket для TPM на tenant у Redis (Lua-скрипт для атомарності): резервувати оцінку токенів (input + `max_tokens`) до виклику і коригувати за фактичним usage після. Перевірити конкурентним навантаженням через кілька реплік gateway.
  en: Implement your own TPM token bucket per tenant in Redis (a Lua script for atomicity): reserve an estimate (input + `max_tokens`) before the call and reconcile with actual usage afterwards. Test it with concurrent load through several gateway replicas.
- uk: Налаштувати routing між двома deployments однієї моделі (різні регіони або акаунти) зі стратегією `simple-shuffle` і `latency-based-routing`, з `allowed_fails` і `cooldown_time`. Вимкнути один deployment і показати, як трафік переходить на інший і повертається після cooldown.
  en: Configure routing across two deployments of the same model (different regions or accounts) with the `simple-shuffle` and `latency-based-routing` strategies, `allowed_fails` and `cooldown_time`. Take one deployment down and show traffic moving to the other and returning after the cooldown.
- uk: Додати політику доступу до моделей: команда може викликати лише дозволений список моделей, інші запити отримують 403 зі зрозумілою помилкою, а в audit log пишеться key id, команда, модель, токени, вартість і статус без вмісту prompt.
  en: Add a model access policy: a team may call only an allowed list of models, other requests get 403 with a clear error, and the audit log records key id, team, model, tokens, cost and status without prompt content.
- uk: Провести навантажувальний тест gateway зі streaming-запитами (k6 або Locust): виміряти додатковий p50/p95 TTFT через gateway порівняно з прямим викликом і максимальну кількість одночасних стрімів на репліку.
  en: Load test the gateway with streaming requests (k6 or Locust): measure the added p50/p95 TTFT through the gateway versus a direct call, and the maximum number of concurrent streams per replica.

### Project

uk: Внутрішній LLM gateway для кількох команд: (1) один OpenAI-compatible endpoint, ключі провайдерів є лише в gateway, а застосунки використовують virtual keys; (2) бюджети і RPM/TPM ліміти команд узгоджено діють на 2+ репліках, що підтверджено тестами; (3) routing з fallback і cooldown між двома deployments продемонстровано тестом з інʼєкцією збоїв; (4) є звіт usage і вартості за ключем, audit log і задокументований p95 overhead gateway.
en: An internal LLM gateway for several teams: (1) one OpenAI-compatible endpoint, provider keys live only in the gateway, and applications use virtual keys; (2) team budgets and RPM/TPM limits hold consistently across 2+ replicas, confirmed by tests; (3) routing with fallback and cooldown between two deployments is shown by a fault-injection test; (4) there is a usage and cost report per key, an audit log and a documented p95 gateway overhead.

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
- uk: Реалізувати shadow mode: копія N% production-запитів асинхронно йде на кандидата, відповідь не показується користувачу, обидва результати зберігаються для офлайн-порівняння. Перевірити, що shadow-виклики не додають latency і мають окремий бюджет.
  en: Implement shadow mode: a copy of N% of production requests goes asynchronously to the candidate, the reply is not shown to the user, and both outputs are stored for offline comparison. Confirm that shadow calls add no latency and have their own budget.
- uk: Зробити canary 5% → 25% → 100% зі sticky-розподілом за хешем `user_id` через feature flag (OpenFeature SDK з локальним provider) і id bundle в кожному trace.
  en: Build a 5% → 25% → 100% canary with sticky assignment by a hash of `user_id` through a feature flag (the OpenFeature SDK with a local provider), with the bundle id in every trace.
- uk: Написати автоматичний аналіз canary: порівняння з baseline за вікно за часткою помилок, p95 latency, вартістю запиту і online eval сигналами (pass rate online judge), з автоматичним rollback (повернення flag або label) при перевищенні порогу. Продемонструвати на навмисно зіпсованому prompt.
  en: Write an automated canary analysis: compare against the baseline over a window on error rate, p95 latency, cost per request and online eval signals (online judge pass rate), with automatic rollback (reverting the flag or label) when a threshold is crossed. Demonstrate it with a deliberately broken prompt.
- uk: Підготувати міграцію з моделі, яку провайдер оголосив deprecated: знайти всі використання (конфіги, traces за `gen_ai.request.model`), прогнати eval на заміні, викатити через canary і записати план з датами.
  en: Prepare a migration away from a model the provider has announced as deprecated: find every use (configs, traces by `gen_ai.request.model`), run evals on the replacement, roll it out through a canary, and record a plan with dates.

### Project

uk: Процес релізу для LLM-фічі: (1) prompts і конфіги моделей — версійовані release bundles у registry, а зміни проходять через PR з eval gate; (2) одна команда або flag викатує новий bundle через shadow і canary 5/25/100 зі sticky-розподілом; (3) автоматичний аналіз порівнює canary з baseline за якістю, latency, вартістю і помилками та відкочує без деплою коду; (4) rollback на попередній bundle займає менше хвилини, що показано на навчанні з зіпсованим prompt, а журнал релізів фіксує, хто, що і коли змінив.
en: A release process for an LLM feature: (1) prompts and model configs are versioned release bundles in a registry, and changes go through a PR with an eval gate; (2) one command or flag rolls out a new bundle through shadow and a 5/25/100 canary with sticky assignment; (3) automated analysis compares the canary with the baseline on quality, latency, cost and errors and rolls back without a code deploy; (4) rolling back to the previous bundle takes under a minute, shown in a drill with a broken prompt, and a release log records who changed what and when.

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
- uk: Задати requests і limits та HPA (`autoscaling/v2`): спершу за CPU, потім за custom metric кількості запитів у обробці через Prometheus Adapter або KEDA. Під навантажувальним тестом порівняти, який варіант правильно масштабує I/O-bound сервіс.
  en: Set requests and limits and an HPA (`autoscaling/v2`): first on CPU, then on a custom metric of in-flight requests through Prometheus Adapter or KEDA. Under a load test, compare which variant scales an I/O-bound service correctly.
- uk: Описати маніфести для GPU node pool: NVIDIA device plugin, taint на GPU-нодах, под з `nvidia.com/gpu: 1` у limits, toleration і nodeSelector. У kind без GPU переконатися, що под лишається Pending з `Insufficient nvidia.com/gpu` в events, а CPU-поди на GPU-ноди не потрапляють.
  en: Write manifests for a GPU node pool: the NVIDIA device plugin, a taint on GPU nodes, a pod with `nvidia.com/gpu: 1` in limits, a toleration and a nodeSelector. In kind without a GPU, confirm the pod stays Pending with `Insufficient nvidia.com/gpu` in its events, and that CPU pods do not land on GPU nodes.
- uk: Запакувати сервіс у Helm chart з values для dev і prod (репліки, ресурси, HPA), додати PodDisruptionBudget і запускати `helm lint` та `helm template` у CI, а Secrets брати із зовнішнього сховища (External Secrets Operator), а не з git.
  en: Package the service as a Helm chart with dev and prod values (replicas, resources, HPA), add a PodDisruptionBudget and run `helm lint` and `helm template` in CI, taking Secrets from an external store (External Secrets Operator) rather than git.

### Project

uk: Деплой LLM-сервісу та gateway у Kubernetes: (1) Helm chart розгортає застосунок з ConfigMap, Secret із зовнішнього сховища (не з git), probes і requests/limits; (2) HPA за кількістю запитів у обробці масштабує з 2 до N реплік під навантажувальним тестом і назад без помилок; (3) rolling update під навантаженням з довгими стрімами завершується без жодного обірваного стріму, що підтверджено вимірюванням; (4) маніфести GPU node pool з taint, toleration і device plugin для self-hosted моделі з README, що пояснює планування подів.
en: Deploying an LLM service and gateway to Kubernetes: (1) a Helm chart deploys the app with a ConfigMap, a Secret from an external store (not git), probes and requests/limits; (2) an HPA on in-flight requests scales from 2 to N replicas under a load test and back without errors; (3) a rolling update under load with long streams finishes with zero broken streams, confirmed by measurement; (4) manifests for a GPU node pool with a taint, a toleration and the device plugin for a self-hosted model, with a README explaining pod scheduling.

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
