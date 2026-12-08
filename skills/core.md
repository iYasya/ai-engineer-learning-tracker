# Core

uk: Спільний стовбур
en: Shared trunk
order: 0

## Skill: python

uk: Python та typing
en: Python and typing

### Description

uk: Мова Python на рівні продакшн-коду: dataclasses, type hints, generics і `Protocol`, decorators, generators, context managers та керування залежностями через uv. Це фундамент для всього іншого: майже весь AI-стек (SDK, ML-бібліотеки, фреймворки для агентів) написаний на Python і спирається на типи.
en: Python at production level: dataclasses, type hints, generics and `Protocol`, decorators, generators, context managers and dependency management with uv. It is the foundation for everything else: almost the whole AI stack (SDKs, ML libraries, agent frameworks) is Python and relies on types.

### Sources

- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python: typing](https://docs.python.org/3/library/typing.html)
- [Python typing documentation](https://typing.python.org/en/latest/)
- [Python: dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Python: contextlib](https://docs.python.org/3/library/contextlib.html)
- [uv documentation](https://docs.astral.sh/uv/)

### Tasks

- uk: Створити проєкт через `uv init`, додати залежності через `uv add` (а `ruff` і `mypy` як dev-залежності), закомітити `uv.lock` і запускати код через `uv run`.
  en: Create a project with `uv init`, add dependencies with `uv add` (`ruff` and `mypy` as dev dependencies), commit `uv.lock` and run the code with `uv run`.
- uk: Описати доменну модель через `@dataclass(frozen=True, slots=True)` з `field(default_factory=...)` і переконатися, що `mypy --strict` не знаходить помилок.
  en: Model a domain object with `@dataclass(frozen=True, slots=True)` and `field(default_factory=...)`, and make `mypy --strict` pass.
- uk: Написати generic `Repository[T]` і `Protocol` для сховища, підставити дві реалізації без спільного базового класу.
  en: Write a generic `Repository[T]` and a storage `Protocol`, and plug in two implementations that share no base class.
- uk: Написати decorator `retry` з `functools.wraps` і `ParamSpec`, щоб після обгортання зберігалися імʼя та сигнатура функції.
  en: Write a `retry` decorator with `functools.wraps` and `ParamSpec` so the wrapped function keeps its name and signature.
- uk: Прочитати великий файл через generator порціями і порівняти споживання памʼяті з варіантом, що читає все в `list`.
  en: Read a large file in chunks with a generator and compare memory use with a version that loads everything into a `list`.
- uk: Реалізувати один context manager двома способами: класом з `__enter__`/`__exit__` і через `@contextmanager`.
  en: Implement the same context manager twice: as a class with `__enter__`/`__exit__` and with `@contextmanager`.

### Project

uk: CLI-аналізатор логів: потоково читає файл на кілька ГБ через generators, видає статистику у форматах JSON і CSV через спільний `Protocol` форматера, запускається як команда через entry point у `pyproject.toml`, проходить `mypy --strict` і `ruff check`.
en: A log analyzer CLI: streams a multi-GB file through generators, outputs stats as JSON and CSV through a shared formatter `Protocol`, runs as a command via an entry point in `pyproject.toml`, and passes `mypy --strict` and `ruff check`.

### Quiz: basic

#### 1

uk: Функцію `def add(item, acc=[])` викликали двічі: `add(1)`, потім `add(2)`. Що поверне другий виклик, якщо функція робить `acc.append(item); return acc`?
en: The function `def add(item, acc=[])` is called twice: `add(1)`, then `add(2)`. What does the second call return if the body is `acc.append(item); return acc`?

- [ ] `[2]`
- [ ] uk: `TypeError`, бо список не можна бути значенням за замовчуванням
  en: `TypeError`, because a list cannot be a default value
- [x] `[1, 2]`
- [ ] uk: `[2]`, але лише якщо запускати без `-O`
  en: `[2]`, but only when running without `-O`

why.uk: Значення за замовчуванням обчислюється один раз під час визначення функції, тож усі виклики ділять той самий список. Тому пишуть `acc=None` і створюють список у тілі.
why.en: Default values are evaluated once, when the function is defined, so every call shares the same list. That is why the idiom is `acc=None` and creating the list inside the body.

#### 2

uk: Чим `typing.Protocol` відрізняється від абстрактного класу з `abc.ABC`?
en: How does `typing.Protocol` differ from an abstract base class built with `abc.ABC`?

- [ ] uk: `Protocol` перевіряє типи аргументів під час виконання, а `ABC` — ні
  en: `Protocol` checks argument types at runtime, while `ABC` does not
- [ ] uk: `Protocol` можна використовувати лише з dataclasses
  en: `Protocol` can only be used with dataclasses
- [ ] uk: `Protocol` швидший, бо не створює таблицю методів
  en: `Protocol` is faster because it builds no method table
- [x] uk: Клас відповідає `Protocol`, якщо має потрібні методи, навіть не успадковуючи його
  en: A class satisfies a `Protocol` by having the right methods, without inheriting from it

why.uk: `Protocol` — це structural subtyping («duck typing» для type checker): відповідність визначається формою класу, а не ієрархією. `ABC` вимагає явного успадкування або реєстрації.
why.en: `Protocol` is structural subtyping (duck typing for the type checker): conformance depends on the class's shape, not its hierarchy. An `ABC` needs explicit inheritance or registration.

#### 3

uk: Що станеться, якщо передати рядок у параметр з анотацією `count: int` у звичайній функції?
en: What happens if you pass a string to a parameter annotated `count: int` in a plain function?

- [x] uk: Нічого особливого: Python не перевіряє анотації під час виконання, помилку знайде лише type checker
  en: Nothing special: Python does not enforce annotations at runtime; only a type checker reports it
- [ ] uk: Python автоматично перетворить рядок на `int`, як це робить Pydantic
  en: Python converts the string to `int` automatically, the way Pydantic does
- [ ] uk: Виклик впаде з `TypeError` ще до виконання тіла функції
  en: The call fails with `TypeError` before the function body runs
- [ ] uk: Інтерпретатор видасть `SyntaxWarning` під час імпорту модуля
  en: The interpreter emits a `SyntaxWarning` when the module is imported

why.uk: Анотації — це метадані. Їх перевіряють mypy/pyright статично, а бібліотеки на кшталт Pydantic або FastAPI читають їх явно, щоб валідувати дані.
why.en: Annotations are metadata. mypy/pyright check them statically, and libraries like Pydantic or FastAPI read them explicitly to validate data.

#### 4

uk: Чому `sum(x * x for x in range(10**9))` не вичерпує памʼять, а `sum([x * x for x in range(10**9)])` може?
en: Why does `sum(x * x for x in range(10**9))` not exhaust memory while `sum([x * x for x in range(10**9)])` might?

- [ ] uk: Generator expression компілюється в C і тому не виділяє памʼять
  en: A generator expression is compiled to C and so allocates no memory
- [x] uk: Generator expression віддає значення по одному на запит, а list comprehension спершу будує весь список
  en: A generator expression yields values one at a time on demand, while a list comprehension builds the whole list first
- [ ] uk: `sum` кешує проміжні результати лише для списків
  en: `sum` caches intermediate results only for lists
- [ ] uk: Квадратні дужки змушують Python використовувати `float` замість `int`
  en: Square brackets make Python use `float` instead of `int`

why.uk: Generators ліниві: наступне значення обчислюється лише тоді, коли споживач його просить, тому памʼять стала незалежно від кількості елементів.
why.en: Generators are lazy: the next value is computed only when the consumer asks for it, so memory stays constant regardless of the number of items.

#### 5

uk: У блоці `with` виникає виняток. Що робить context manager?
en: An exception is raised inside a `with` block. What does the context manager do?

- [ ] uk: `__exit__` не викликається, ресурс треба закрити вручну в `except`
  en: `__exit__` is not called; the resource must be closed manually in `except`
- [ ] uk: Виняток завжди пригнічується, щоб ресурс встиг закритися
  en: The exception is always suppressed so the resource can close
- [ ] uk: `__exit__` викликається лише тоді, коли виняток є підкласом `OSError`
  en: `__exit__` is called only when the exception is a subclass of `OSError`
- [x] uk: `__exit__` викликається з даними про виняток; якщо він поверне `True`, виняток пригнічується
  en: `__exit__` is called with the exception details; if it returns `True`, the exception is suppressed

why.uk: Context manager гарантує очищення за будь-якого виходу з блоку. Виняток прокидається далі, якщо `__exit__` не повернув істинне значення.
why.en: A context manager guarantees cleanup however the block exits. The exception propagates unless `__exit__` returns a truthy value.

#### 6

uk: Навіщо в decorator обгортати внутрішню функцію в `@functools.wraps(func)`?
en: Why wrap the inner function of a decorator in `@functools.wraps(func)`?

- [ ] uk: Без нього decorator не можна застосувати до методів класу
  en: Without it the decorator cannot be applied to class methods
- [x] uk: Щоб обгортка зберегла `__name__`, `__doc__` і посилання на оригінал для introspection та логів
  en: So the wrapper keeps `__name__`, `__doc__` and a link to the original for introspection and logs
- [ ] uk: Щоб decorator виконувався лише один раз при імпорті модуля
  en: So the decorator runs only once, when the module is imported
- [ ] uk: Щоб Python не створював новий frame при кожному виклику
  en: So Python does not create a new frame on every call

why.uk: Без `wraps` обгортка виглядає як функція `wrapper`: ламаються логи, документація, а також інструменти, що читають сигнатуру (FastAPI, pytest).
why.en: Without `wraps` the wrapper looks like a function called `wrapper`: logs and docs break, and so do tools that read the signature (FastAPI, pytest).

### Quiz: advanced

#### 1

uk: Сервіс отримує JSON від клієнтів і передає дані глибше в бізнес-логіку. Який підхід до моделей найрозумніший?
en: A service receives JSON from clients and passes the data down into business logic. Which approach to models makes the most sense?

- [ ] uk: Скрізь Pydantic, бо валідація на кожному рівні робить код надійнішим
  en: Pydantic everywhere, because validation at every layer makes the code safer
- [ ] uk: Скрізь `dict`, бо так немає накладних витрат на створення обʼєктів
  en: Plain `dict` everywhere, because it has no object creation overhead
- [x] uk: Pydantic на межі системи для недовірених даних, усередині — dataclasses або прості класи
  en: Pydantic at the system boundary for untrusted data, dataclasses or plain classes inside
- [ ] uk: `TypedDict` на межі, бо він валідує дані під час виконання
  en: `TypedDict` at the boundary, because it validates data at runtime

why.uk: Валідувати варто там, де дані недовірені; усередині типи вже гарантовані, і повторна валідація лише коштує CPU. `TypedDict` нічого не перевіряє під час виконання.
why.en: Validate where data is untrusted; inside, the types are already guaranteed and re-validating only costs CPU. `TypedDict` checks nothing at runtime.

#### 2

uk: Код парсить відповідь зовнішнього API без схеми. Що краще для типізації сирих даних?
en: Code parses an external API response that has no schema. What is better for typing the raw data?

- [ ] uk: `Any`, бо він дозволяє будь-які операції і не заважає рефакторингу
  en: `Any`, because it allows any operation and does not get in the way of refactoring
- [x] uk: `object` або `TypedDict` з явним звуженням типів, бо `Any` вимикає перевірки скрізь, куди потрапляє значення
  en: `object` or a `TypedDict` with explicit narrowing, because `Any` disables checks everywhere the value flows
- [ ] uk: `# type: ignore` на кожному рядку, бо це найточніше документує проблему
  en: `# type: ignore` on every line, because that documents the problem most precisely
- [ ] uk: `str`, бо JSON — це текст, а типи можна відновити пізніше
  en: `str`, because JSON is text and the types can be restored later

why.uk: `Any` «заражає» код: усе, що з нього виходить, теж не перевіряється. `object` змушує явно перевірити тип перед використанням, тож помилки ловляться на межі.
why.en: `Any` spreads: everything derived from it is unchecked too. `object` forces an explicit type check before use, so errors are caught at the boundary.

#### 3

uk: Generator відкриває файл у `with` і віддає рядки. Споживач бере перші 10 рядків і зупиняється, але тримає посилання на generator. Що з файлом?
en: A generator opens a file in `with` and yields lines. The consumer takes the first 10 lines and stops but keeps a reference to the generator. What happens to the file?

- [ ] uk: Файл закривається одразу після останнього `next()`
  en: The file is closed right after the last `next()`
- [ ] uk: Файл закривається, щойно generator повертає керування через `yield`
  en: The file is closed every time the generator yields control
- [ ] uk: Python забороняє `with` усередині generator, тому код не запуститься
  en: Python forbids `with` inside a generator, so the code will not run
- [x] uk: Файл лишається відкритим, доки generator не закриють через `close()` або збирач сміття
  en: The file stays open until the generator is closed by `close()` or the garbage collector

why.uk: Блок `with` у generator завершується, лише коли generator вичерпано або закрито. Для довгоживучих сервісів краще явно закривати generator (`contextlib.closing`) або відкривати ресурс у споживача.
why.en: A `with` block inside a generator exits only when the generator is exhausted or closed. In long-running services close it explicitly (`contextlib.closing`) or open the resource in the consumer.

#### 4

uk: Для сервісу, що деплоїться в Docker, ви вирішуєте, чи комітити `uv.lock`. Яке рішення правильне і чому?
en: For a service deployed in Docker you decide whether to commit `uv.lock`. Which decision is right and why?

- [x] uk: Комітити: застосунку потрібні відтворювані збірки, однакові версії в CI, локально і в продакшені
  en: Commit it: an application needs reproducible builds with the same versions in CI, locally and in production
- [ ] uk: Не комітити: lock-файл потрібен лише бібліотекам, які публікуються в PyPI
  en: Do not commit it: lock files are only for libraries published to PyPI
- [ ] uk: Не комітити: діапазонів версій у `pyproject.toml` достатньо для відтворюваності
  en: Do not commit it: version ranges in `pyproject.toml` are enough for reproducibility
- [ ] uk: Комітити лише в гілку релізу, щоб не заважати оновленням залежностей
  en: Commit it only to the release branch so it does not block dependency updates

why.uk: Діапазони в `pyproject.toml` дозволяють різні транзитивні версії в різний час. Lock-файл фіксує точне дерево залежностей; оновлення роблять явно через `uv lock --upgrade`.
why.en: Ranges in `pyproject.toml` allow different transitive versions at different times. The lock file pins the exact dependency tree; upgrades happen explicitly with `uv lock --upgrade`.

## Skill: async-python

uk: asyncio та concurrency
en: asyncio and concurrency
requires: python

### Description

uk: Event loop, tasks, `gather` і `TaskGroup`, semaphores, timeouts, cancellation, різниця між sync та async I/O, а також коли брати threads чи processes з огляду на GIL. AI-сервіси здебільшого чекають на мережу (LLM API, vector DB), тому від правильної concurrency залежать latency і пропускна здатність.
en: The event loop, tasks, `gather` and `TaskGroup`, semaphores, timeouts, cancellation, sync vs async I/O, and when to reach for threads or processes given the GIL. AI services mostly wait on the network (LLM APIs, vector DBs), so latency and throughput depend on getting concurrency right.

### Sources

- [Python: asyncio](https://docs.python.org/3/library/asyncio.html)
- [Python: Coroutines and Tasks](https://docs.python.org/3/library/asyncio-task.html)
- [Python: asyncio synchronization primitives](https://docs.python.org/3/library/asyncio-sync.html)
- [Python: Developing with asyncio](https://docs.python.org/3/library/asyncio-dev.html)
- [Python: concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- [Python: Free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html)

### Tasks

- uk: Завантажити 50 URL через `httpx.AsyncClient` і `asyncio.gather` та порівняти час із послідовним варіантом.
  en: Fetch 50 URLs with `httpx.AsyncClient` and `asyncio.gather` and compare the time with a sequential version.
- uk: Обмежити кількість одночасних запитів через `asyncio.Semaphore` і показати в логах, що в польоті не більше N запитів.
  en: Limit concurrent requests with `asyncio.Semaphore` and show in the logs that no more than N are in flight.
- uk: Обгорнути кожен запит в `asyncio.timeout()` і додати retry з exponential backoff та jitter.
  en: Wrap each request in `asyncio.timeout()` and add retry with exponential backoff and jitter.
- uk: Переписати збір результатів на `asyncio.TaskGroup`, показати, що помилка однієї task скасовує решту, і обробити `ExceptionGroup` через `except*`.
  en: Rewrite result collection with `asyncio.TaskGroup`, show that one failing task cancels the rest, and handle the `ExceptionGroup` with `except*`.
- uk: Винести блокуючу функцію в `asyncio.to_thread`, а CPU-bound обчислення — в `ProcessPoolExecutor` через `loop.run_in_executor`, і заміряти ефект.
  en: Move a blocking function to `asyncio.to_thread` and a CPU-bound computation to a `ProcessPoolExecutor` via `loop.run_in_executor`, and measure the effect.
- uk: Увімкнути debug mode asyncio і зловити попередження про coroutine, яку не await-нули, та про повільний callback.
  en: Enable asyncio debug mode and catch the warnings for a never-awaited coroutine and a slow callback.

### Project

uk: Асинхронний HTTP-клієнт для списку URL: паралельні запити з лімітом concurrency, timeout і retry з backoff, коректна обробка помилок без падіння всього батчу, статистика часу (p50/p95, кількість помилок), щонайменше 15 unit tests з `pytest`.
en: An async HTTP client for a list of URLs: parallel requests with a concurrency limit, timeout and retry with backoff, error handling that does not fail the whole batch, timing stats (p50/p95, error count), and at least 15 unit tests with `pytest`.

### Quiz: basic

#### 1

uk: Що відбувається, коли викликати функцію `async def fetch()` як `fetch()` без `await`?
en: What happens when you call an `async def fetch()` function as `fetch()` without `await`?

- [ ] uk: Функція виконується синхронно і блокує потік до завершення
  en: The function runs synchronously and blocks the thread until done
- [ ] uk: Функція запускається у фоні як task на поточному event loop
  en: The function starts in the background as a task on the current event loop
- [x] uk: Повертається coroutine object, а тіло функції не виконується взагалі
  en: A coroutine object is returned and the function body does not run at all
- [ ] uk: Python одразу піднімає `RuntimeError` через відсутній `await`
  en: Python immediately raises `RuntimeError` because of the missing `await`

why.uk: Виклик coroutine function лише створює coroutine. Вона почне виконуватися, коли її await-нуть або загорнуть у task; інакше буде попередження «was never awaited».
why.en: Calling a coroutine function only creates a coroutine. It runs when awaited or wrapped in a task; otherwise you get a "was never awaited" warning.

#### 2

uk: У coroutine хтось написав `time.sleep(2)` замість `await asyncio.sleep(2)`. Який наслідок?
en: Someone wrote `time.sleep(2)` instead of `await asyncio.sleep(2)` inside a coroutine. What is the consequence?

- [x] uk: Увесь event loop стоїть 2 секунди: жодна інша task у цьому потоці не просувається
  en: The whole event loop stalls for 2 seconds: no other task on that thread makes progress
- [ ] uk: Зупиняється лише поточна task, інші продовжують працювати
  en: Only the current task pauses; the others keep running
- [ ] uk: asyncio автоматично переносить виклик у thread pool
  en: asyncio automatically moves the call to a thread pool
- [ ] uk: Затримка ігнорується, бо coroutine не може спати синхронно
  en: The delay is ignored because a coroutine cannot sleep synchronously

why.uk: asyncio — це кооперативна багатозадачність в одному потоці. Перемикання між tasks відбувається лише на `await`, тож будь-який блокуючий виклик зупиняє всіх.
why.en: asyncio is cooperative multitasking on a single thread. Tasks switch only at `await`, so any blocking call stops everyone.

#### 3

uk: `asyncio.gather(a(), b(), c())` викликано без `return_exceptions`. Coroutine `a` піднімає виняток. Що з `b` і `c`?
en: `asyncio.gather(a(), b(), c())` is called without `return_exceptions`. Coroutine `a` raises. What happens to `b` and `c`?

- [ ] uk: Вони автоматично скасовуються, як у `TaskGroup`
  en: They are cancelled automatically, as in a `TaskGroup`
- [ ] uk: `gather` чекає на всіх і повертає список з винятком на місці `a`
  en: `gather` waits for all of them and returns a list with the exception in place of `a`
- [ ] uk: Event loop зупиняється, і всі три tasks втрачаються
  en: The event loop stops and all three tasks are lost
- [x] uk: Виняток одразу йде до того, хто чекає на `gather`, а `b` і `c` продовжують виконуватися
  en: The exception propagates to the awaiter at once, while `b` and `c` keep running

why.uk: За замовчуванням `gather` не скасовує решту awaitables — вони працюють далі без нагляду. `TaskGroup` натомість скасовує інші tasks і збирає помилки в `ExceptionGroup`.
why.en: By default `gather` does not cancel the other awaitables; they keep running unsupervised. A `TaskGroup` cancels the remaining tasks and collects errors into an `ExceptionGroup`.

#### 4

uk: Сервіс рахує embeddings чистим Python-кодом у циклі й робить це в 10 coroutines через `gather`. Чому швидше не стало?
en: A service computes embeddings in a pure-Python loop and runs it in 10 coroutines via `gather`. Why is it not faster?

- [ ] uk: `gather` за замовчуванням виконує coroutines послідовно за алфавітом
  en: `gather` runs coroutines sequentially in alphabetical order by default
- [x] uk: asyncio дає concurrency для очікування I/O в одному потоці, а CPU-bound робота так не паралелиться
  en: asyncio gives concurrency for I/O waits on one thread; CPU-bound work does not parallelize this way
- [ ] uk: Coroutines за замовчуванням обмежені однією task на ядро процесора
  en: Coroutines are limited to one task per CPU core by default
- [ ] uk: Треба було додати `asyncio.Semaphore`, щоб coroutines почали працювати паралельно
  en: An `asyncio.Semaphore` was needed to make the coroutines run in parallel

why.uk: Concurrency — це перекриття очікувань, parallelism — одночасне виконання на кількох ядрах. CPU-bound коду потрібні processes (або native-код, що відпускає GIL).
why.en: Concurrency overlaps waiting; parallelism executes on several cores at once. CPU-bound code needs processes (or native code that releases the GIL).

#### 5

uk: Що гарантує `async with sem:` для `sem = asyncio.Semaphore(10)`?
en: What does `async with sem:` guarantee for `sem = asyncio.Semaphore(10)`?

- [ ] uk: Блок виконається не більше 10 разів за весь час роботи програми
  en: The block runs at most 10 times over the program's lifetime
- [ ] uk: Блок отримає 10 окремих потоків для виконання
  en: The block gets 10 separate threads to run on
- [x] uk: Усередині блоку одночасно перебуває не більше 10 coroutines, решта чекають
  en: At most 10 coroutines are inside the block at once; the rest wait
- [ ] uk: Кожна coroutine у блоці матиме timeout 10 секунд
  en: Each coroutine inside the block gets a 10-second timeout

why.uk: Semaphore тримає лічильник дозволів: `acquire` зменшує його і чекає, якщо він нульовий. Так обмежують навантаження на зовнішній API чи БД.
why.en: A semaphore keeps a permit counter: `acquire` decrements it and waits when it is zero. It is how you cap load on an external API or database.

#### 6

uk: У стандартній збірці CPython (з GIL) коли threads реально пришвидшують програму?
en: In the standard CPython build (with the GIL), when do threads actually speed a program up?

- [ ] uk: Для CPU-bound коду на чистому Python, якщо ядер більше, ніж потоків
  en: For CPU-bound pure-Python code, when there are more cores than threads
- [ ] uk: Ніколи, бо GIL дозволяє існувати лише одному потоку
  en: Never, because the GIL allows only one thread to exist
- [ ] uk: Лише тоді, коли кожен потік має власний event loop
  en: Only when every thread has its own event loop
- [x] uk: Для I/O-bound роботи, бо під час блокуючого I/O потік відпускає GIL
  en: For I/O-bound work, because a thread releases the GIL during blocking I/O

why.uk: GIL дозволяє виконувати Python bytecode лише одному потоку за раз, але відпускається на I/O і в багатьох C-розширеннях. Для CPU-bound коду на чистому Python потрібні processes.
why.en: The GIL lets only one thread execute Python bytecode at a time but is released during I/O and in many C extensions. CPU-bound pure-Python code needs processes.

### Quiz: advanced

#### 1

uk: У FastAPI-обробнику запускають `asyncio.create_task(send_webhook())` і ніде не зберігають результат. Який ризик?
en: A FastAPI handler runs `asyncio.create_task(send_webhook())` and never stores the result. What is the risk?

- [ ] uk: Ризику немає: event loop тримає сильне посилання на кожну task до її завершення
  en: No risk: the event loop holds a strong reference to every task until it finishes
- [x] uk: Task може зібрати збирач сміття посеред роботи, а її виняток ніхто не побачить
  en: The task may be garbage collected mid-run, and nobody will see its exception
- [ ] uk: Task виконається синхронно до відправки відповіді клієнту
  en: The task runs synchronously before the response is sent to the client
- [ ] uk: Task буде скасовано, щойно обробник поверне відповідь
  en: The task is cancelled as soon as the handler returns a response

why.uk: Event loop тримає лише слабкі посилання на tasks, тому документація радить зберігати їх (наприклад, у `set`) або використовувати `TaskGroup`. Для важливої роботи краще черга з retry.
why.en: The event loop keeps only weak references to tasks, so the docs advise storing them (for example in a `set`) or using a `TaskGroup`. Important work belongs in a queue with retries.

#### 2

uk: Coroutine обгорнута в `try: ... except BaseException: log(); return None`. Що зламається?
en: A coroutine is wrapped in `try: ... except BaseException: log(); return None`. What breaks?

- [ ] uk: Нічого: так можна безпечно залогувати будь-яку помилку
  en: Nothing: this is a safe way to log any error
- [ ] uk: Лише форматування traceback у логах
  en: Only the traceback formatting in the logs
- [x] uk: Cancellation: `CancelledError` проковтується, тож `asyncio.timeout`, `TaskGroup` і shutdown перестають працювати
  en: Cancellation: `CancelledError` is swallowed, so `asyncio.timeout`, `TaskGroup` and shutdown stop working
- [ ] uk: Event loop перейде в debug mode і сповільниться
  en: The event loop switches to debug mode and slows down

why.uk: Скасування в asyncio — це виняток `CancelledError`, що прокидається в task. Після очищення його треба піднімати далі, інакше timeouts і структурована concurrency не працюють.
why.en: Cancellation in asyncio is a `CancelledError` thrown into the task. After cleanup it must be re-raised, otherwise timeouts and structured concurrency fail.

#### 3

uk: Async-сервіс має рахувати embeddings локальною моделлю, і це займає ~200 мс CPU на запит. Що обрати?
en: An async service must compute embeddings with a local model at ~200 ms of CPU per request. What do you choose?

- [x] uk: Окремий worker або process pool; `to_thread` допоможе, лише якщо native-код моделі відпускає GIL
  en: A separate worker or process pool; `to_thread` only helps if the model's native code releases the GIL
- [ ] uk: Викликати модель прямо в `async def`, бо event loop сам розподілить роботу
  en: Call the model directly in `async def`, since the event loop spreads the work itself
- [ ] uk: Обгорнути виклик у `asyncio.timeout`, щоб він не блокував інші запити
  en: Wrap the call in `asyncio.timeout` so it does not block other requests
- [ ] uk: Збільшити ліміт semaphore, щоб більше запитів рахувалося одночасно
  en: Raise the semaphore limit so more requests compute at the same time

why.uk: CPU-робота в event loop блокує всі запити. Багато бібліотек (NumPy, PyTorch) відпускають GIL у native-операціях, тоді threads допомагають; інакше потрібні processes або окремий сервіс.
why.en: CPU work on the event loop blocks every request. Many libraries (NumPy, PyTorch) release the GIL in native ops, and then threads help; otherwise you need processes or a separate service.

#### 4

uk: Producer читає документи з диска швидко, consumers повільно надсилають їх у LLM API, і памʼять процесу росте. Що виправить проблему?
en: A producer reads documents from disk quickly, consumers slowly send them to an LLM API, and process memory keeps growing. What fixes it?

- [ ] uk: Замінити `asyncio.Queue` на звичайний `list`, бо він швидший
  en: Replace `asyncio.Queue` with a plain `list`, because it is faster
- [ ] uk: Запускати `gc.collect()` після кожного документа
  en: Call `gc.collect()` after every document
- [ ] uk: Створювати окрему task на кожен документ одразу після читання
  en: Create a separate task for every document right after reading it
- [x] uk: `asyncio.Queue(maxsize=N)`, щоб `await queue.put()` чекав, доки consumers звільнять місце
  en: `asyncio.Queue(maxsize=N)`, so `await queue.put()` waits until consumers free up space

why.uk: Обмежена черга створює backpressure: швидкий producer автоматично сповільнюється до темпу consumers, і памʼять лишається обмеженою.
why.en: A bounded queue creates backpressure: the fast producer is slowed down to the consumers' pace, and memory stays bounded.

## Skill: testing

uk: Тестування з pytest
en: Testing with pytest
requires: python

### Description

uk: pytest, fixtures, parametrize, mocking, async-тести, integration tests зі справжньою БД і coverage. AI-системи недетерміновані й залежать від зовнішніх API, тому без хорошої ізоляції та тестів на детерміновані частини рефакторинг стає лотереєю.
en: pytest, fixtures, parametrize, mocking, async tests, integration tests with a real database, and coverage. AI systems are non-deterministic and depend on external APIs, so without good isolation and tests for the deterministic parts, refactoring becomes a gamble.

### Sources

- [pytest: Get Started](https://docs.pytest.org/en/stable/getting-started.html)
- [pytest: How to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [pytest: How to parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [Python: unittest.mock](https://docs.python.org/3/library/unittest.mock.html)
- [pytest-asyncio](https://pytest-asyncio.readthedocs.io/en/latest/)
- [Testcontainers for Python](https://testcontainers-python.readthedocs.io/en/latest/)

### Tasks

- uk: Написати тест з `@pytest.mark.parametrize` на 6+ граничних випадків, включно з перевіркою винятку через `pytest.raises`.
  en: Write a test with `@pytest.mark.parametrize` covering 6+ edge cases, including an exception check with `pytest.raises`.
- uk: Винести спільні fixtures у `conftest.py`, зробити fixture з `yield` для teardown і порівняти scopes `function` та `session`.
  en: Move shared fixtures to `conftest.py`, write a fixture with `yield` for teardown, and compare the `function` and `session` scopes.
- uk: Замокати зовнішній HTTP-виклик через `unittest.mock.patch` з `autospec=True` і перевірити аргументи через `assert_called_once_with`.
  en: Mock an external HTTP call with `unittest.mock.patch` and `autospec=True`, and check the arguments with `assert_called_once_with`.
- uk: Протестувати async-функцію через pytest-asyncio, підмінивши залежність на `AsyncMock`.
  en: Test an async function with pytest-asyncio, replacing a dependency with `AsyncMock`.
- uk: Написати integration test проти справжнього PostgreSQL у контейнері (Testcontainers або Compose-сервіс) з rollback після кожного тесту.
  en: Write an integration test against a real PostgreSQL in a container (Testcontainers or a Compose service) with a rollback after each test.
- uk: Заміряти branch coverage через `pytest --cov --cov-branch` і дописати тест на непокриту гілку.
  en: Measure branch coverage with `pytest --cov --cov-branch` and add a test for an uncovered branch.

### Project

uk: Набір тестів для вашого API або async-клієнта: щонайменше 25 тестів, unit tests з моками зовнішніх сервісів і integration tests на справжньому PostgreSQL у контейнері, тести проходять без доступу до інтернету, branch coverage не нижче 80%.
en: A test suite for your API or async client: at least 25 tests, unit tests with external services mocked and integration tests on a real PostgreSQL in a container, the suite passes without internet access, and branch coverage is at least 80%.

### Quiz: basic

#### 1

uk: Модуль `app/service.py` робить `from app.client import fetch`. Що треба патчити, щоб у тесті `service` отримав мок?
en: The module `app/service.py` does `from app.client import fetch`. What should you patch so `service` gets the mock in a test?

- [ ] `app.client.fetch`
- [x] `app.service.fetch`
- [ ] uk: Обидва варіанти працюють однаково
  en: Both options work the same way
- [ ] uk: `fetch` у `builtins`, бо імпорт кешується глобально
  en: `fetch` in `builtins`, because imports are cached globally

why.uk: Патчити треба там, де імʼя шукають під час виклику. `from ... import` копіює посилання в простір імен `app.service`, тому заміна в `app.client` на нього вже не вплине.
why.en: Patch where the name is looked up at call time. `from ... import` copies the reference into the `app.service` namespace, so replacing it in `app.client` no longer affects it.

#### 2

uk: Що відбувається з кодом після `yield` у fixture, якщо тест упав?
en: What happens to the code after `yield` in a fixture when the test fails?

- [ ] uk: Він пропускається, щоб зберегти стан для налагодження
  en: It is skipped to preserve state for debugging
- [ ] uk: Він виконується лише з прапорцем `--teardown`
  en: It runs only with the `--teardown` flag
- [ ] uk: Він виконується перед тестом, а не після
  en: It runs before the test, not after it
- [x] uk: Він виконується як teardown незалежно від результату тесту
  en: It runs as teardown regardless of the test result

why.uk: Fixture з `yield` — це setup до `yield` і teardown після нього. pytest гарантує teardown навіть після падіння тесту, тож ресурси не витікають.
why.en: A `yield` fixture is setup before `yield` and teardown after it. pytest guarantees the teardown even after a failure, so resources do not leak.

#### 3

uk: Fixture зі `scope="session"` повертає змінюваний `dict`, і тести його змінюють. Яка проблема?
en: A fixture with `scope="session"` returns a mutable `dict`, and tests modify it. What is the problem?

- [x] uk: Обʼєкт створюється один раз на весь запуск, тож тести впливають один на одного і залежать від порядку
  en: The object is created once per run, so tests affect each other and depend on execution order
- [ ] uk: pytest забороняє змінювати значення fixture і впаде з помилкою
  en: pytest forbids modifying fixture values and fails with an error
- [ ] uk: Кожен тест отримує копію, тож проблеми немає
  en: Each test gets a copy, so there is no problem
- [ ] uk: Fixture зі scope `session` недоступна в тестах з інших файлів
  en: A `session`-scoped fixture is not available to tests in other files

why.uk: Ширший scope пришвидшує тести, але робить стан спільним. Для змінюваних даних використовуйте `function` scope або повертайте незмінні обʼєкти.
why.en: A wider scope makes tests faster but shares state. For mutable data use `function` scope or return immutable objects.

#### 4

uk: Чим `@pytest.mark.parametrize` кращий за цикл `for` з `assert` усередині одного тесту?
en: Why is `@pytest.mark.parametrize` better than a `for` loop with `assert` inside one test?

- [ ] uk: Він запускає випадки паралельно в окремих processes
  en: It runs the cases in parallel in separate processes
- [x] uk: Кожен випадок — окремий тест з власним id, тож одна помилка не ховає решту
  en: Each case is a separate test with its own id, so one failure does not hide the others
- [ ] uk: Він автоматично генерує граничні випадки з type hints
  en: It automatically generates edge cases from type hints
- [ ] uk: Він виконує кожен випадок двічі, щоб виявити flaky tests
  en: It runs each case twice to detect flaky tests

why.uk: У циклі перший невдалий `assert` зупиняє тест, і про інші випадки ви не дізнаєтеся. Parametrize дає окремий результат на кожен набір даних.
why.en: In a loop the first failing `assert` stops the test and you learn nothing about the other cases. Parametrize reports a separate result for every input set.

#### 5

uk: Тест використовує `Mock()` без `spec`, а код викликає `client.sned()` з опечаткою. Що станеться?
en: A test uses `Mock()` without `spec`, and the code calls `client.sned()` with a typo. What happens?

- [ ] uk: Тест впаде з `AttributeError`, бо методу `sned` немає
  en: The test fails with `AttributeError` because there is no `sned` method
- [ ] uk: pytest видасть попередження про невідомий атрибут
  en: pytest emits a warning about an unknown attribute
- [x] uk: Тест пройде: `Mock` створює будь-який атрибут при зверненні, тож опечатка непомітна
  en: The test passes: `Mock` creates any attribute on access, so the typo goes unnoticed
- [ ] uk: Mock автоматично перенаправить виклик на `send`
  en: The mock automatically redirects the call to `send`

why.uk: `Mock` без специфікації приймає будь-які атрибути та аргументи. `spec`, `autospec=True` або `create_autospec` змушують мок повторювати справжній інтерфейс.
why.en: A `Mock` without a spec accepts any attribute and arguments. `spec`, `autospec=True` or `create_autospec` make the mock follow the real interface.

#### 6

uk: Coverage показує 100%. Що це гарантує?
en: Coverage shows 100%. What does that guarantee?

- [ ] uk: Що в коді немає помилок у бізнес-логіці
  en: That the business logic has no bugs
- [ ] uk: Що всі можливі комбінації вхідних даних перевірено
  en: That every possible input combination is tested
- [ ] uk: Що тести не залежать від порядку виконання
  en: That the tests do not depend on execution order
- [x] uk: Лише те, що кожен рядок виконався під час тестів, а не те, що результат перевірено
  en: Only that every line ran during the tests, not that the result was checked

why.uk: Coverage вимірює виконання, а не перевірки. Тест без `assert` теж дає покриття; coverage корисний, щоб знайти непротестовані місця, а не як доказ якості.
why.en: Coverage measures execution, not assertions. A test without `assert` still adds coverage; it is useful for finding untested code, not as proof of quality.

### Quiz: advanced

#### 1

uk: Команда хоче мокати SQLAlchemy session у всіх тестах репозиторію, щоб не піднімати БД. Яка головна вада цього підходу?
en: The team wants to mock the SQLAlchemy session in all repository tests to avoid running a database. What is the main flaw?

- [ ] uk: Моки сесії працюють повільніше, ніж справжня БД у контейнері
  en: Session mocks run slower than a real database in a container
- [x] uk: Тести не ловлять помилки SQL, constraints і транзакційну поведінку, тобто саме те, де зазвичай ламається репозиторій
  en: The tests miss SQL errors, constraints and transaction behaviour, which is exactly where repositories usually break
- [ ] uk: SQLAlchemy технічно не дозволяє мокати сесію
  en: SQLAlchemy technically does not allow mocking the session
- [ ] uk: Моки вимагають `scope="session"`, що робить тести залежними
  en: Mocks require `scope="session"`, which makes tests interdependent

why.uk: Репозиторій — це код, що розмовляє з БД, і мок перевіряє лише те, що ви викликали певні методи. Справжній PostgreSQL у контейнері коштує кілька секунд старту, зате тестує реальну поведінку.
why.en: A repository is code that talks to the database, and a mock only checks that you called certain methods. A real PostgreSQL in a container costs a few seconds of startup but tests the real behaviour.

#### 2

uk: Ізоляція тестів зроблена так: кожен тест у транзакції, наприкінці rollback. Коли цей підхід ламається?
en: Test isolation works by wrapping each test in a transaction and rolling back at the end. When does this approach break?

- [ ] uk: Коли тести запускаються в алфавітному порядку
  en: When tests run in alphabetical order
- [ ] uk: Коли таблиці мають більше ніж один індекс
  en: When tables have more than one index
- [x] uk: Коли код під тестом сам робить commit або працює через інше зʼєднання, наприклад у фоновій task
  en: When the code under test commits on its own or uses another connection, for example in a background task
- [ ] uk: Коли в тесті є більше одного `assert`
  en: When a test has more than one `assert`

why.uk: Rollback покриває лише одну транзакцію на одному зʼєднанні. Інше зʼєднання не бачить незакомічених даних, а власний commit коду вимагає savepoints або очищення таблиць.
why.en: The rollback covers a single transaction on a single connection. Another connection cannot see uncommitted data, and code that commits needs savepoints or table cleanup.

#### 3

uk: Тест async-коду іноді падає в CI: він робить `await asyncio.sleep(0.1)` і чекає, що фонова task уже завершилася. Як виправити правильно?
en: An async test sometimes fails in CI: it does `await asyncio.sleep(0.1)` and expects a background task to be done. What is the proper fix?

- [ ] uk: Збільшити паузу до 1 секунди
  en: Increase the sleep to 1 second
- [ ] uk: Позначити тест як flaky і перезапускати до трьох разів
  en: Mark the test flaky and rerun it up to three times
- [ ] uk: Запускати цей тест лише локально
  en: Run this test only locally
- [x] uk: Чекати на явний сигнал — await саму task, `asyncio.Event` або результат у черзі — замість паузи
  en: Wait for an explicit signal (await the task itself, an `asyncio.Event` or a queue result) instead of sleeping

why.uk: Пауза — це ставка на швидкість середовища, а CI-машини повільніші й нестабільні. Синхронізація через події робить тест детермінованим і швидшим.
why.en: A sleep is a bet on the environment's speed, and CI machines are slower and noisier. Synchronizing on events makes the test deterministic and faster.

#### 4

uk: Як розумно тестувати код, що викликає LLM API?
en: What is a sensible way to test code that calls an LLM API?

- [x] uk: Unit tests на фейкових або записаних відповідях у кожному CI, а невеликий набір перевірок проти справжнього API — окремо й рідше
  en: Unit tests on fake or recorded responses in every CI run, and a small set of checks against the real API run separately and less often
- [ ] uk: Лише справжні виклики API в кожному CI, бо моки не відображають модель
  en: Only real API calls in every CI run, because mocks do not reflect the model
- [ ] uk: Не тестувати взагалі, бо відповіді моделі недетерміновані
  en: Do not test at all, because model responses are non-deterministic
- [ ] uk: Ставити `temperature=0` і порівнювати відповідь з еталоном посимвольно
  en: Set `temperature=0` and compare the response character by character with a golden answer

why.uk: Логіка навколо моделі (промпти, парсинг, обробка помилок) детермінована й тестується дешево. Поведінку самої моделі перевіряють evals; навіть `temperature=0` не гарантує однакового тексту.
why.en: The logic around the model (prompts, parsing, error handling) is deterministic and cheap to test. The model's behaviour is checked with evals; even `temperature=0` does not guarantee identical text.

## Skill: backend-api

uk: FastAPI та Pydantic
en: FastAPI and Pydantic
requires: async-python

### Description

uk: FastAPI і Pydantic v2: routing, dependency injection, валідація, обробка помилок, background tasks, lifespan і OpenAPI. Майже кожна AI-фіча доходить до користувача через API, а Pydantic ще й валідує structured output від LLM.
en: FastAPI and Pydantic v2: routing, dependency injection, validation, error handling, background tasks, lifespan and OpenAPI. Nearly every AI feature reaches users through an API, and Pydantic also validates structured output from LLMs.

### Sources

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [FastAPI: Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/)
- [FastAPI: Concurrency and async / await](https://fastapi.tiangolo.com/async/)
- [Pydantic: Models](https://docs.pydantic.dev/latest/concepts/models/)
- [Pydantic: Validators](https://docs.pydantic.dev/latest/concepts/validators/)

### Tasks

- uk: Зробити CRUD для `Document` з окремими схемами `DocumentCreate`, `DocumentUpdate` і `DocumentRead` та `response_model` на кожному endpoint.
  en: Build CRUD for `Document` with separate `DocumentCreate`, `DocumentUpdate` and `DocumentRead` schemas and a `response_model` on every endpoint.
- uk: Додати `field_validator` і `model_validator` та подивитися, як виглядає відповідь 422 при невалідних даних.
  en: Add a `field_validator` and a `model_validator` and look at the 422 response for invalid input.
- uk: Зробити залежності `get_session` (з `yield`) і `get_current_user` через `Depends` та підмінити їх у тестах через `app.dependency_overrides`.
  en: Write `get_session` (with `yield`) and `get_current_user` dependencies via `Depends`, and replace them in tests with `app.dependency_overrides`.
- uk: Створити доменний виняток `DocumentNotFound` і `exception_handler`, що повертає єдиний формат JSON-помилки.
  en: Create a `DocumentNotFound` domain exception and an `exception_handler` that returns a single JSON error format.
- uk: Запустити обробку після завантаження файлу через `BackgroundTasks`, а спільний `httpx.AsyncClient` створювати й закривати в `lifespan`.
  en: Run post-upload processing with `BackgroundTasks`, and create and close a shared `httpx.AsyncClient` in `lifespan`.
- uk: Налаштувати OpenAPI: tags, приклади запитів, коди відповідей для помилок, і перевірити результат у `/docs`.
  en: Tune the OpenAPI schema (tags, request examples, error response codes) and check the result in `/docs`.

### Project

uk: Document Management API: реєстрація й авторизація, завантаження документів, метадані в PostgreSQL, CRUD і фонова обробка. Критерії: повна OpenAPI-документація, єдиний формат помилок без витоку внутрішніх деталей, тести з `dependency_overrides`, запуск однією командою.
en: A Document Management API: sign-up and auth, document upload, metadata in PostgreSQL, CRUD and background processing. Criteria: complete OpenAPI docs, a single error format that leaks no internals, tests with `dependency_overrides`, and a one-command start.

### Quiz: basic

#### 1

uk: Endpoint викликає синхронну бібліотеку (наприклад, `requests`). Як його оголосити у FastAPI?
en: An endpoint calls a synchronous library (for example `requests`). How should it be declared in FastAPI?

- [ ] uk: `async def`, бо FastAPI сам зробить виклик асинхронним
  en: `async def`, because FastAPI makes the call asynchronous by itself
- [ ] uk: Неважливо: FastAPI виконує обидва варіанти однаково
  en: It does not matter: FastAPI runs both the same way
- [x] uk: Звичайною `def`: FastAPI виконає її в threadpool і не заблокує event loop
  en: As a plain `def`: FastAPI runs it in a threadpool and does not block the event loop
- [ ] uk: `async def` з `await requests.get(...)`
  en: `async def` with `await requests.get(...)`

why.uk: `async def` виконується прямо на event loop, тож блокуючий виклик зупинить усі запити. Звичайні `def`-обробники FastAPI відправляє в threadpool.
why.en: `async def` runs directly on the event loop, so a blocking call stalls every request. FastAPI sends plain `def` handlers to a threadpool.

#### 2

uk: Тіло запиту не проходить валідацію Pydantic-моделі. Що відбувається?
en: The request body fails validation against the Pydantic model. What happens?

- [x] uk: FastAPI повертає 422 з переліком помилок по полях, і код обробника не виконується
  en: FastAPI returns a 422 listing the errors per field, and the handler code does not run
- [ ] uk: Обробник отримує `None` замість моделі і має перевірити це сам
  en: The handler receives `None` instead of the model and must check it itself
- [ ] uk: FastAPI повертає 500, бо виняток валідації не оброблено
  en: FastAPI returns 500 because the validation exception is unhandled
- [ ] uk: Невалідні поля відкидаються, а решта передається в обробник
  en: Invalid fields are dropped and the rest is passed to the handler

why.uk: Валідація відбувається до виклику обробника. `RequestValidationError` перетворюється на 422 з деталями, і формат можна змінити власним exception handler.
why.en: Validation happens before the handler is called. A `RequestValidationError` becomes a 422 with details, and you can change the format with a custom exception handler.

#### 3

uk: Обробник повертає ORM-обʼєкт користувача з полем `password_hash`, а в декораторі вказано `response_model=UserRead` без цього поля. Що отримає клієнт?
en: A handler returns a user ORM object that has a `password_hash` field, and the decorator sets `response_model=UserRead` without that field. What does the client get?

- [ ] uk: Усі поля ORM-обʼєкта, включно з `password_hash`
  en: All fields of the ORM object, including `password_hash`
- [ ] uk: Помилку 500, бо обʼєкт має зайве поле
  en: A 500 error, because the object has an extra field
- [ ] uk: Порожній обʼєкт, бо ORM-обʼєкти не серіалізуються
  en: An empty object, because ORM objects cannot be serialized
- [x] uk: Лише поля `UserRead`: FastAPI фільтрує відповідь за `response_model`
  en: Only the `UserRead` fields: FastAPI filters the response by `response_model`

why.uk: `response_model` валідує й обрізає вихідні дані, тому це основний захист від випадкового витоку полів. Для ORM-обʼєктів у схемі потрібен `from_attributes=True`.
why.en: `response_model` validates and trims the output, which is the main guard against leaking fields by accident. ORM objects need `from_attributes=True` on the schema.

#### 4

uk: Поле Pydantic-моделі має тип `int`, а клієнт надіслав `"42"` (рядок). Що буде в стандартному режимі?
en: A Pydantic model field is typed `int` and the client sends `"42"` (a string). What happens in the default mode?

- [ ] uk: Помилка валідації, бо тип не збігається
  en: A validation error, because the type does not match
- [x] uk: Значення стане `42`: у lax mode Pydantic перетворює сумісні значення
  en: The value becomes `42`: in lax mode Pydantic coerces compatible values
- [ ] uk: Поле лишиться рядком `"42"`, бо анотації не перевіряються
  en: The field stays the string `"42"`, because annotations are not enforced
- [ ] uk: Поле отримає значення за замовчуванням
  en: The field gets its default value

why.uk: За замовчуванням Pydantic працює в lax mode і приводить очевидно сумісні значення. Якщо потрібна точна відповідність типів, вмикають strict mode для поля або моделі.
why.en: By default Pydantic runs in lax mode and coerces obviously compatible values. When exact types are required, enable strict mode on the field or the model.

#### 5

uk: Що правда про `BackgroundTasks` у FastAPI?
en: What is true about `BackgroundTasks` in FastAPI?

- [ ] uk: Задачі зберігаються в БД і переживуть перезапуск сервера
  en: Tasks are stored in the database and survive a server restart
- [ ] uk: Задачі виконуються в окремому кластері воркерів
  en: Tasks run on a separate cluster of workers
- [x] uk: Задача виконується в тому ж процесі після відправки відповіді і зникне, якщо процес упаде
  en: The task runs in the same process after the response is sent and is lost if the process dies
- [ ] uk: Задачі виконуються до відправки відповіді, тому подовжують latency
  en: Tasks run before the response is sent, so they add latency

why.uk: `BackgroundTasks` зручні для дрібної роботи на кшталт листа чи логу. Для важкої або важливої обробки потрібна справжня черга з retry і окремими воркерами.
why.en: `BackgroundTasks` suit small jobs like sending an email or writing a log. Heavy or important processing needs a real queue with retries and separate workers.

#### 6

uk: Навіщо залежність `get_session` пишуть з `yield`, а не з `return`?
en: Why is a `get_session` dependency written with `yield` rather than `return`?

- [ ] uk: Щоб FastAPI кешував сесію між запитами
  en: So FastAPI caches the session across requests
- [ ] uk: Бо залежності з `return` не можуть бути async
  en: Because dependencies with `return` cannot be async
- [ ] uk: Щоб сесія створювалася один раз під час старту застосунку
  en: So the session is created once at application startup
- [x] uk: Щоб після обробки запиту гарантовано виконати очищення, наприклад закрити сесію
  en: So cleanup, such as closing the session, is guaranteed after the request is handled

why.uk: Код до `yield` — setup, код після — teardown, як у context manager. Так кожен запит отримує свою сесію, і вона закривається навіть після помилки.
why.en: Code before `yield` is setup and code after it is teardown, like a context manager. Each request gets its own session, and it is closed even after an error.

### Quiz: advanced

#### 1

uk: Після завантаження документа треба витягти текст, порізати його і порахувати embeddings, що займає до кількох хвилин. Де це робити?
en: After a document upload you must extract text, chunk it and compute embeddings, which takes up to a few minutes. Where should this run?

- [ ] uk: У `BackgroundTasks`, бо вони не блокують відповідь
  en: In `BackgroundTasks`, because they do not block the response
- [ ] uk: Прямо в обробнику, а клієнту поставити timeout 5 хвилин
  en: Directly in the handler, with a 5-minute client timeout
- [x] uk: У черзі з окремими воркерами: стійкість до падінь, retry, статус задачі й незалежне масштабування
  en: In a queue with separate workers: crash resilience, retries, job status and independent scaling
- [ ] uk: В `asyncio.create_task`, бо це найпростіший спосіб паралелізму
  en: In `asyncio.create_task`, because it is the simplest form of parallelism

why.uk: Довга робота в API-процесі конкурує із запитами за CPU і губиться при деплої чи падінні. Черга розділяє навантаження й дає retry та видимий статус.
why.en: Long work in the API process competes with requests for CPU and is lost on deploy or crash. A queue separates the load and gives retries and visible status.

#### 2

uk: Чому не варто використовувати одну модель і для таблиці БД, і для API-відповіді?
en: Why not use one model both for the database table and for the API response?

- [ ] uk: FastAPI технічно не вміє серіалізувати ORM-моделі
  en: FastAPI technically cannot serialize ORM models
- [x] uk: Контракт API привʼязується до схеми БД: внутрішні поля витікають, а зміна таблиці ламає клієнтів
  en: The API contract becomes tied to the DB schema: internal fields leak and a table change breaks clients
- [ ] uk: Одна модель працює повільніше, ніж дві окремі
  en: A single model is slower than two separate ones
- [ ] uk: Pydantic і SQLAlchemy не можуть описувати ті самі поля
  en: Pydantic and SQLAlchemy cannot describe the same fields

why.uk: Окремі схеми коштують трохи дублювання, але дозволяють змінювати БД і API незалежно та явно контролювати, що бачить клієнт.
why.en: Separate schemas cost some duplication, but they let the database and the API evolve independently and control exactly what clients see.

#### 3

uk: Rate limiter і кеш зроблені як `dict` у памʼяті процесу. Сервіс запустили з 4 воркерами Uvicorn. Що станеться?
en: A rate limiter and a cache are implemented as an in-process `dict`. The service runs with 4 Uvicorn workers. What happens?

- [ ] uk: Воркери автоматично синхронізують `dict` через shared memory
  en: The workers sync the `dict` automatically through shared memory
- [ ] uk: Нічого: воркери ділять один процес і спільну памʼять
  en: Nothing: the workers share one process and the same memory
- [ ] uk: Uvicorn відмовиться стартувати з глобальним станом
  en: Uvicorn refuses to start with global state
- [x] uk: Кожен процес має свою копію, тож ліміт фактично множиться на 4, а кеш розбігається
  en: Each process has its own copy, so the limit is effectively multiplied by 4 and caches diverge

why.uk: Воркери — окремі processes без спільної памʼяті. Стан, що має бути спільним (ліміти, сесії, кеш), виносять у Redis або БД.
why.en: Workers are separate processes with no shared memory. State that must be shared (limits, sessions, cache) goes to Redis or the database.

#### 4

uk: Як краще влаштувати обробку помилок у сервісі з бізнес-логікою поза HTTP-шаром?
en: What is a good way to handle errors in a service whose business logic lives outside the HTTP layer?

- [ ] uk: Піднімати `HTTPException` прямо в бізнес-логіці, щоб не дублювати коди
  en: Raise `HTTPException` directly in the business logic to avoid duplicating codes
- [ ] uk: Перехоплювати всі винятки в кожному обробнику і повертати 200 з полем `error`
  en: Catch all exceptions in every handler and return 200 with an `error` field
- [x] uk: Логіка піднімає доменні винятки, exception handlers мапують їх на HTTP, а невідомі дають 500 без деталей і з request id у логах
  en: Logic raises domain exceptions, exception handlers map them to HTTP, and unknown errors give a 500 with no details and a request id in the logs
- [ ] uk: Повертати клієнту повний traceback, щоб спростити налагодження
  en: Return the full traceback to the client to make debugging easier

why.uk: Доменні винятки не залежать від HTTP, тож ту саму логіку можна викликати з воркера чи CLI. Внутрішні деталі не мають доходити до клієнта, а request id звʼязує відповідь із логами.
why.en: Domain exceptions do not depend on HTTP, so the same logic can be called from a worker or CLI. Internals must not reach the client, and a request id links the response to the logs.

## Skill: sql-postgres

uk: SQL, PostgreSQL та SQLAlchemy
en: SQL, PostgreSQL and SQLAlchemy
requires: python

### Description

uk: SQL і PostgreSQL (індекси, транзакції, JSONB), async SQLAlchemy 2.0 та міграції Alembic. PostgreSQL — типове сховище для метаданих, історії діалогів і, з pgvector, навіть для векторів, тож AI-інженер має розуміти, що відбувається під ORM.
en: SQL and PostgreSQL (indexes, transactions, JSONB), async SQLAlchemy 2.0 and Alembic migrations. PostgreSQL is the usual store for metadata, chat history and, with pgvector, even vectors, so an AI engineer has to understand what happens under the ORM.

### Sources

- [PostgreSQL: Indexes](https://www.postgresql.org/docs/current/indexes.html)
- [PostgreSQL: Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [PostgreSQL: JSON Types](https://www.postgresql.org/docs/current/datatype-json.html)
- [SQLAlchemy Unified Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)
- [SQLAlchemy: Asynchronous I/O](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html)

### Tasks

- uk: Описати таблиці `users` і `documents` з foreign key та unique constraint, згенерувати першу міграцію через `alembic revision --autogenerate`, переглянути її і виконати `upgrade` та `downgrade`.
  en: Define `users` and `documents` tables with a foreign key and a unique constraint, generate the first migration with `alembic revision --autogenerate`, review it, and run `upgrade` and `downgrade`.
- uk: Порівняти `EXPLAIN ANALYZE` запиту до і після додавання composite B-tree індексу.
  en: Compare `EXPLAIN ANALYZE` of a query before and after adding a composite B-tree index.
- uk: Додати колонку `metadata JSONB` з GIN-індексом і написати запит з оператором `@>`, що використовує цей індекс.
  en: Add a `metadata JSONB` column with a GIN index and write a query with the `@>` operator that uses it.
- uk: Налаштувати `create_async_engine` і `async_sessionmaker`, написати запити через `select()` і прибрати N+1 за допомогою `selectinload`.
  en: Set up `create_async_engine` and `async_sessionmaker`, write queries with `select()`, and remove an N+1 with `selectinload`.
- uk: Реалізувати операцію в `async with session.begin()`, показати rollback при винятку і захистити конкурентне оновлення через `SELECT ... FOR UPDATE`.
  en: Implement an operation inside `async with session.begin()`, show the rollback on an exception, and protect a concurrent update with `SELECT ... FOR UPDATE`.
- uk: Додати колонку `NOT NULL` до заповненої таблиці у три кроки: nullable-колонка, backfill, constraint.
  en: Add a `NOT NULL` column to a populated table in three steps: nullable column, backfill, constraint.

### Project

uk: Шар даних для Document Management API: async-репозиторій, міграції з нуля, пошук за JSONB-метаданими з індексом. Критерії: `alembic upgrade head` працює на порожній БД, `downgrade` теж, ключові запити використовують індекси за `EXPLAIN`, integration tests на справжньому PostgreSQL.
en: The data layer for the Document Management API: an async repository, migrations from scratch, and indexed search over JSONB metadata. Criteria: `alembic upgrade head` works on an empty database and so does `downgrade`, key queries use indexes according to `EXPLAIN`, and integration tests run on a real PostgreSQL.

### Quiz: basic

#### 1

uk: Є індекс на `(user_id, created_at)`. Який запит використає його найефективніше?
en: There is an index on `(user_id, created_at)`. Which query uses it most efficiently?

- [ ] `WHERE created_at > now() - interval '1 day'`
- [ ] `WHERE created_at > ? ORDER BY user_id`
- [ ] `WHERE lower(title) = ?`
- [x] `WHERE user_id = ? ORDER BY created_at DESC`

why.uk: B-tree індекс відсортований за першою колонкою, потім за другою. Фільтр за `user_id` звужує діапазон, а сортування за `created_at` вже готове; лише за `created_at` індекс допомагає погано.
why.en: A B-tree index is sorted by the first column, then the second. Filtering on `user_id` narrows the range and the `created_at` order comes for free; filtering on `created_at` alone gets little help.

#### 2

uk: Чому не варто індексувати кожну колонку таблиці «про запас»?
en: Why not index every column of a table "just in case"?

- [x] uk: Кожен індекс сповільнює INSERT/UPDATE і займає місце, а planner може його й не використати
  en: Every index slows INSERT/UPDATE and takes space, and the planner may not use it anyway
- [ ] uk: PostgreSQL дозволяє лише один індекс на таблицю
  en: PostgreSQL allows only one index per table
- [ ] uk: Індекси вимикають транзакції для таблиці
  en: Indexes disable transactions for the table
- [ ] uk: Індекси працюють лише для колонок типу `integer`
  en: Indexes work only for `integer` columns

why.uk: Індекс — це окрема структура, яку треба оновлювати при кожному записі. Додавайте його під реальні запити й перевіряйте через `EXPLAIN`.
why.en: An index is a separate structure updated on every write. Add one for real queries and confirm with `EXPLAIN`.

#### 3

uk: Що означає рівень ізоляції Read Committed у PostgreSQL?
en: What does the Read Committed isolation level mean in PostgreSQL?

- [ ] uk: Транзакція бачить незакомічені зміни інших транзакцій
  en: A transaction sees uncommitted changes from other transactions
- [ ] uk: Транзакція весь час бачить один знімок даних, зроблений на її початку
  en: A transaction sees one snapshot taken at its start for its whole duration
- [x] uk: Кожен запит бачить дані, закомічені до його початку, тож два запити в одній транзакції можуть побачити різне
  en: Each statement sees data committed before it began, so two statements in one transaction can see different data
- [ ] uk: Транзакції виконуються строго по черзі, без конкуренції
  en: Transactions run strictly one after another, with no concurrency

why.uk: У Read Committed знімок береться для кожного запиту. Єдиний знімок на всю транзакцію дає Repeatable Read, а повну послідовність — Serializable.
why.en: In Read Committed a snapshot is taken per statement. One snapshot for the whole transaction is Repeatable Read, and full serial order is Serializable.

#### 4

uk: Чим `JSONB` відрізняється від `JSON` у PostgreSQL?
en: How does `JSONB` differ from `JSON` in PostgreSQL?

- [ ] uk: `JSONB` зберігає текст як є, включно з пробілами й порядком ключів
  en: `JSONB` stores the text as is, including whitespace and key order
- [x] uk: `JSONB` зберігається в розібраному бінарному вигляді, підтримує GIN-індекси, але не зберігає порядок ключів і дублікати
  en: `JSONB` is stored in a parsed binary form and supports GIN indexes, but does not keep key order or duplicate keys
- [ ] uk: `JSONB` дозволяє лише плоскі обʼєкти без вкладених масивів
  en: `JSONB` allows only flat objects without nested arrays
- [ ] uk: Різниці немає, `JSONB` — застарілий синонім `JSON`
  en: There is no difference; `JSONB` is a legacy alias for `JSON`

why.uk: `JSON` зберігає вхідний текст і парсить його при кожному доступі. `JSONB` парсить один раз при записі, тому запити швидші й можливе індексування.
why.en: `JSON` stores the input text and reparses it on every access. `JSONB` parses once on write, so queries are faster and indexing is possible.

#### 5

uk: В async SQLAlchemy після запиту документів звернення до `doc.owner` падає з помилкою. Чому?
en: In async SQLAlchemy, accessing `doc.owner` after loading documents raises an error. Why?

- [ ] uk: Async SQLAlchemy не підтримує relationships
  en: Async SQLAlchemy does not support relationships
- [ ] uk: Сесію треба створювати з `autocommit=True`
  en: The session must be created with `autocommit=True`
- [ ] uk: `doc.owner` доступний лише після `session.commit()`
  en: `doc.owner` is available only after `session.commit()`
- [x] uk: Lazy loading робить неявний I/O під час доступу до атрибута, а під asyncio це неможливо без `await`
  en: Lazy loading does implicit I/O on attribute access, which is not possible under asyncio without `await`

why.uk: В async-режимі звʼязки завантажують заздалегідь (`selectinload`, `joinedload`) або явно через `awaitable_attrs`. Це ще й прибирає проблему N+1.
why.en: In async mode relationships are loaded up front (`selectinload`, `joinedload`) or explicitly through `awaitable_attrs`. This also removes the N+1 problem.

#### 6

uk: Ви перейменували колонку в моделі і запустили `alembic revision --autogenerate`. Що, найімовірніше, буде в міграції?
en: You renamed a column in the model and ran `alembic revision --autogenerate`. What will the migration most likely contain?

- [ ] uk: `op.alter_column` з перейменуванням і збереженням даних
  en: `op.alter_column` renaming the column and keeping the data
- [x] uk: Видалення старої колонки й додавання нової, тобто втрата даних, якщо не виправити вручну
  en: A drop of the old column and an add of the new one, losing data unless fixed by hand
- [ ] uk: Порожня міграція, бо перейменування не змінює схему
  en: An empty migration, because a rename does not change the schema
- [ ] uk: Помилка: autogenerate не працює зі зміненими колонками
  en: An error: autogenerate does not work with changed columns

why.uk: Autogenerate порівнює схеми і не знає ваших намірів, тож перейменування бачить як drop + add. Згенеровані міграції завжди треба переглядати.
why.en: Autogenerate compares schemas and cannot know your intent, so it sees a rename as drop + add. Always review generated migrations.

### Quiz: advanced

#### 1

uk: Код читає лічильник кредитів, у Python віднімає 1 і записує `UPDATE ... SET credits = :new`. Під навантаженням кредити «зникають» неправильно. Що відбувається і як виправити?
en: Code reads a credit counter, subtracts 1 in Python and writes `UPDATE ... SET credits = :new`. Under load the credits drift. What is happening and how do you fix it?

- [ ] uk: Read Committed не дозволяє оновлень, потрібен Read Uncommitted
  en: Read Committed does not allow updates; Read Uncommitted is needed
- [ ] uk: Проблема в пулі зʼєднань; треба виставити `pool_size=1`
  en: The connection pool is the problem; set `pool_size=1`
- [ ] uk: Треба додати індекс на `credits`, щоб запис був атомарним
  en: Add an index on `credits` so the write becomes atomic
- [x] uk: Lost update між конкурентними транзакціями; потрібен атомарний `SET credits = credits - 1`, `SELECT ... FOR UPDATE` або optimistic locking
  en: A lost update between concurrent transactions; use an atomic `SET credits = credits - 1`, `SELECT ... FOR UPDATE` or optimistic locking

why.uk: Дві транзакції читають одне значення і обидві записують своє, тож одне оновлення губиться. Атомарний вираз чи блокування рядка серіалізують зміни.
why.en: Two transactions read the same value and both write their own result, so one update is lost. An atomic expression or a row lock serializes the changes.

#### 2

uk: Треба додати індекс до великої таблиці, у яку постійно пишуть. Що врахувати?
en: You need to add an index to a large table under constant writes. What should you consider?

- [ ] uk: Звичайний `CREATE INDEX` не блокує записи, тож достатньо його
  en: A plain `CREATE INDEX` does not block writes, so it is enough
- [x] uk: `CREATE INDEX CONCURRENTLY` не блокує записи, але не може виконуватися в блоці транзакції, тож у міграції це треба врахувати
  en: `CREATE INDEX CONCURRENTLY` does not block writes but cannot run inside a transaction block, so the migration must allow for that
- [ ] uk: Індекс можна додати лише після зупинки всіх застосунків
  en: An index can only be added after stopping all applications
- [ ] uk: Краще створити копію таблиці з індексом і перейменувати її
  en: It is better to create an indexed copy of the table and rename it

why.uk: Звичайний `CREATE INDEX` блокує записи на весь час побудови. `CONCURRENTLY` працює довше й може залишити невалідний індекс при збої, але не зупиняє продакшн.
why.en: A plain `CREATE INDEX` blocks writes for the whole build. `CONCURRENTLY` takes longer and can leave an invalid index on failure, but does not stop production.

#### 3

uk: Коли поле краще винести з `JSONB` в окрему колонку?
en: When should a field move out of `JSONB` into its own column?

- [x] uk: Коли за ним часто фільтрують, сортують чи джойнять або на нього потрібні constraints і foreign keys
  en: When it is often filtered, sorted or joined on, or needs constraints and foreign keys
- [ ] uk: Ніколи: JSONB з GIN-індексом завжди не гірший за колонки
  en: Never: JSONB with a GIN index is always as good as columns
- [ ] uk: Лише тоді, коли JSON-документ більший за 1 КБ
  en: Only when the JSON document is larger than 1 KB
- [ ] uk: Коли поле є в кожному документі, незалежно від того, як його використовують
  en: When the field is present in every document, regardless of how it is used

why.uk: Колонки дають типи, constraints, статистику для planner і прості B-tree індекси. JSONB хороший для розріджених і змінних метаданих, якими рідко фільтрують.
why.en: Columns give types, constraints, planner statistics and simple B-tree indexes. JSONB suits sparse, changing metadata that is rarely filtered on.

#### 4

uk: Сервіс має 8 подів по 4 воркери, у кожного `pool_size=10, max_overflow=10`. PostgreSQL почав відмовляти в зʼєднаннях. Чому?
en: A service has 8 pods with 4 workers each, every one with `pool_size=10, max_overflow=10`. PostgreSQL starts refusing connections. Why?

- [ ] uk: `max_overflow` вимикає повторне використання зʼєднань
  en: `max_overflow` disables connection reuse
- [ ] uk: Пули всіх процесів спільні, тож ліміт завжди 20
  en: All processes share one pool, so the limit is always 20
- [x] uk: Кожен процес має власний пул: до 8 × 4 × 20 = 640 зʼєднань, що перевищує `max_connections`; допоможе менший пул або PgBouncer
  en: Each process has its own pool: up to 8 × 4 × 20 = 640 connections, above `max_connections`; use smaller pools or PgBouncer
- [ ] uk: Async-драйвери відкривають нове зʼєднання на кожен запит
  en: Async drivers open a new connection for every query

why.uk: Пул живе в межах процесу, тож загальна кількість зʼєднань множиться на всі процеси. Зʼєднання PostgreSQL дорогі, тому їх рахують заздалегідь і використовують пулер.
why.en: A pool lives inside one process, so total connections multiply across all processes. PostgreSQL connections are expensive, so you budget them up front and use a pooler.

## Skill: docker-ci

uk: Docker та CI
en: Docker and CI
requires: backend-api

### Description

uk: Docker-образи, Docker Compose для локального оточення, GitHub Actions для CI, конфігурація через змінні середовища і робота із секретами. Так сервіс однаково запускається в колеги, в CI і в продакшені, а API-ключі до LLM-провайдерів не потрапляють у репозиторій.
en: Docker images, Docker Compose for local environments, GitHub Actions for CI, configuration through environment variables, and secrets handling. This is how a service runs the same on a colleague's laptop, in CI and in production, and how LLM provider API keys stay out of the repository.

### Sources

- [Docker: Get started](https://docs.docker.com/get-started/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Docker: Building best practices](https://docs.docker.com/build/building/best-practices/)
- [uv: Using uv in Docker](https://docs.astral.sh/uv/guides/integration/docker/)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)

### Tasks

- uk: Написати multi-stage `Dockerfile` для FastAPI-сервісу з uv, запуском від non-root користувача і `.dockerignore`; порівняти розмір образу з однокроковим варіантом.
  en: Write a multi-stage `Dockerfile` for the FastAPI service with uv, a non-root user and a `.dockerignore`; compare the image size with a single-stage build.
- uk: Упорядкувати шари так, щоб `pyproject.toml` і `uv.lock` копіювалися й встановлювалися до коду, і показати, що після зміни коду збірка бере залежності з кешу.
  en: Order the layers so `pyproject.toml` and `uv.lock` are copied and installed before the code, and show that a rebuild after a code change reuses the cached dependencies.
- uk: Написати `compose.yaml` з API і PostgreSQL, healthcheck для БД, `depends_on` з `condition: service_healthy` і named volume.
  en: Write a `compose.yaml` with the API and PostgreSQL, a database healthcheck, `depends_on` with `condition: service_healthy`, and a named volume.
- uk: Читати конфігурацію через `pydantic-settings` зі змінних середовища, закомітити `.env.example`, а `.env` додати в `.gitignore`.
  en: Read configuration with `pydantic-settings` from environment variables, commit a `.env.example`, and add `.env` to `.gitignore`.
- uk: Налаштувати GitHub Actions workflow на кожен PR: `ruff`, type check і `pytest` з PostgreSQL як service container, з кешем uv.
  en: Set up a GitHub Actions workflow on every PR: `ruff`, a type check and `pytest` with PostgreSQL as a service container, with uv caching.
- uk: Передати API-ключ у workflow через GitHub Actions secrets і переконатися, що в логах він замаскований.
  en: Pass an API key to the workflow through GitHub Actions secrets and confirm it is masked in the logs.

### Project

uk: Готовий до деплою каркас сервісу: `docker compose up` з чистого checkout піднімає API, PostgreSQL і застосовує міграції; CI на PR проганяє лінтер і тести проти PostgreSQL і має бути зеленим; у репозиторії й образі немає секретів; контейнер працює від non-root користувача.
en: A deploy-ready service skeleton: `docker compose up` from a clean checkout starts the API and PostgreSQL and applies migrations; CI on PRs runs the linter and tests against PostgreSQL and is green; no secrets in the repo or the image; the container runs as a non-root user.

### Quiz: basic

#### 1

uk: У чому різниця між image і container?
en: What is the difference between an image and a container?

- [ ] uk: Image — це запущений процес, а container — файл на диску
  en: An image is a running process and a container is a file on disk
- [ ] uk: Container — це стиснута версія image для передачі мережею
  en: A container is a compressed image for network transfer
- [ ] uk: Різниці немає, це синоніми
  en: There is no difference; they are synonyms
- [x] uk: Image — незмінний шаблон із шарів, container — запущений екземпляр із власним записуваним шаром
  en: An image is an immutable template of layers; a container is a running instance with its own writable layer

why.uk: З одного image можна запустити багато containers. Записуваний шар зникає разом із контейнером, тому дані, які треба зберегти, кладуть у volumes.
why.en: Many containers can run from one image. The writable layer disappears with the container, so data you must keep goes into volumes.

#### 2

uk: У `Dockerfile` спершу `COPY . .`, а потім встановлення залежностей. Чому збірки повільні?
en: A `Dockerfile` does `COPY . .` first and then installs dependencies. Why are builds slow?

- [x] uk: Будь-яка зміна коду інвалідує кеш шару з залежностями, і вони встановлюються заново
  en: Any code change invalidates the dependency layer cache, so dependencies are reinstalled
- [ ] uk: `COPY . .` завжди стискає файли, що займає час
  en: `COPY . .` always compresses the files, which takes time
- [ ] uk: Docker не кешує шари, у яких є `RUN`
  en: Docker does not cache layers that contain `RUN`
- [ ] uk: Залежності треба встановлювати лише в окремому образі
  en: Dependencies must only be installed in a separate image

why.uk: Шар кешується, доки не змінилися його входи та всі попередні шари. Спершу копіюють `pyproject.toml` і lock-файл, встановлюють залежності, а код копіюють останнім.
why.en: A layer is cached while its inputs and all earlier layers are unchanged. Copy `pyproject.toml` and the lock file first, install dependencies, and copy the code last.

#### 3

uk: У Compose є сервіси `api` і `db`. API підключається до `localhost:5432` і отримує connection refused. Чому?
en: Compose has `api` and `db` services. The API connects to `localhost:5432` and gets connection refused. Why?

- [ ] uk: PostgreSQL у Docker слухає лише порт 5433
  en: PostgreSQL in Docker listens only on port 5433
- [ ] uk: Compose забороняє мережеві зʼєднання між сервісами
  en: Compose forbids network connections between services
- [x] uk: Усередині контейнера `localhost` — це сам контейнер `api`; до БД треба звертатися за імʼям сервісу `db`
  en: Inside a container `localhost` is the `api` container itself; reach the database by its service name `db`
- [ ] uk: Потрібно додати `network_mode: none` для обох сервісів
  en: You need `network_mode: none` on both services

why.uk: Compose створює спільну мережу, де кожен сервіс доступний за своїм імʼям через вбудований DNS. `localhost` вказує на мережевий простір поточного контейнера.
why.en: Compose creates a shared network where each service is reachable by name through built-in DNS. `localhost` points to the current container's own network namespace.

#### 4

uk: API має `depends_on: [db]` без умов, але при старті іноді падає, бо БД ще не готова. Чому?
en: The API has `depends_on: [db]` with no condition but sometimes fails at startup because the database is not ready. Why?

- [ ] uk: `depends_on` працює лише в Kubernetes
  en: `depends_on` only works in Kubernetes
- [x] uk: Без умови `depends_on` чекає лише запуску контейнера, а не готовності БД; потрібні healthcheck і `condition: service_healthy`
  en: Without a condition `depends_on` only waits for the container to start, not for the database to be ready; add a healthcheck and `condition: service_healthy`
- [ ] uk: `depends_on` запускає сервіси в зворотному порядку
  en: `depends_on` starts services in reverse order
- [ ] uk: Треба вказати `restart: never` для БД
  en: You must set `restart: never` on the database

why.uk: Запущений процес PostgreSQL ще кілька секунд ініціалізується. Healthcheck (наприклад, `pg_isready`) дає Compose сигнал реальної готовності; retry при підключенні все одно корисний.
why.en: A started PostgreSQL process still initializes for a few seconds. A healthcheck (such as `pg_isready`) tells Compose when it is really ready; connection retries are still a good idea.

#### 5

uk: API-ключ передали в образ через `ENV OPENAI_API_KEY=...` у `Dockerfile`. Чим це погано?
en: An API key is put into the image with `ENV OPENAI_API_KEY=...` in the `Dockerfile`. Why is this bad?

- [ ] uk: Змінні `ENV` недоступні в Python-коді
  en: `ENV` variables are not available to Python code
- [ ] uk: Ключ зникне після першого перезапуску контейнера
  en: The key disappears after the first container restart
- [ ] uk: Docker шифрує `ENV`, і ключ не вдасться прочитати
  en: Docker encrypts `ENV`, so the key cannot be read
- [x] uk: Значення зберігається в метаданих образу, і його прочитає будь-хто з доступом до образу
  en: The value is stored in the image metadata, and anyone with access to the image can read it

why.uk: Конфігурацію й секрети передають під час запуску (змінні середовища, secrets оркестратора), а не вшивають у образ. Те саме стосується `ARG`: значення видно в історії збірки.
why.en: Configuration and secrets are supplied at run time (environment variables, orchestrator secrets), not baked into the image. The same goes for `ARG`: values show up in the build history.

#### 6

uk: Workflow запускається на `pull_request` з форку і падає, бо `secrets.API_KEY` порожній. Чому?
en: A workflow runs on `pull_request` from a fork and fails because `secrets.API_KEY` is empty. Why?

- [x] uk: GitHub не передає секрети (крім `GITHUB_TOKEN`) у workflows, запущені з форків, щоб чужий код їх не вкрав
  en: GitHub does not pass secrets (except `GITHUB_TOKEN`) to workflows triggered from forks, so outside code cannot steal them
- [ ] uk: Секрети доступні лише в гілці `main`
  en: Secrets are only available on the `main` branch
- [ ] uk: Секрет треба явно експортувати через `echo` на початку job
  en: The secret has to be exported explicitly with `echo` at the start of the job
- [ ] uk: Секрети працюють лише на self-hosted runners
  en: Secrets only work on self-hosted runners

why.uk: Код із форку недовірений, тож GitHub не дає йому секретів. Тести мають проходити без справжніх ключів, на моках.
why.en: Code from a fork is untrusted, so GitHub does not give it secrets. Tests should pass without real keys, using mocks.

### Quiz: advanced

#### 1

uk: Міграції БД запускаються в entrypoint контейнера API, а сервіс деплоять у 5 репліках. Який ризик і що краще?
en: Database migrations run in the API container's entrypoint, and the service is deployed with 5 replicas. What is the risk and what is better?

- [ ] uk: Ризику немає: Alembic сам блокує паралельний запуск між репліками
  en: No risk: Alembic itself prevents parallel runs across replicas
- [ ] uk: Міграції треба запускати вручну на кожній репліці по черзі
  en: Migrations should be run by hand on each replica in turn
- [x] uk: Репліки можуть запустити міграції одночасно; краще окремий крок або job перед розгортанням нової версії
  en: Replicas may run migrations at the same time; a separate step or job before rolling out the new version is better
- [ ] uk: Ризик лише в тому, що старт займе більше часу
  en: The only risk is a slower startup

why.uk: Окремий крок виконується один раз, його помилку видно до того, як нова версія прийме трафік, і міграції лишаються сумісними зі старою версією під час rolling update.
why.en: A separate step runs once, its failure is visible before the new version takes traffic, and migrations stay compatible with the old version during a rolling update.

#### 2

uk: Для Python-сервісу обирають базовий образ. Чому `python:*-slim` часто кращий за Alpine?
en: Choosing a base image for a Python service: why is `python:*-slim` often better than Alpine?

- [ ] uk: Alpine не підтримує Python 3
  en: Alpine does not support Python 3
- [ ] uk: Slim-образ завжди менший за Alpine
  en: The slim image is always smaller than Alpine
- [ ] uk: Alpine не можна запускати від non-root користувача
  en: Alpine cannot run as a non-root user
- [x] uk: Alpine використовує musl, тож для частини пакетів немає готових wheels і вони збираються з сирців, що повільно й крихко
  en: Alpine uses musl, so some packages have no prebuilt wheels and get compiled from source, which is slow and fragile

why.uk: Більшість наукових і ML-пакетів розраховані на glibc. Slim-образ трохи більший, зате збірки швидші й передбачуваніші; розмір зменшують через multi-stage.
why.en: Most scientific and ML packages target glibc. The slim image is a bit bigger, but builds are faster and more predictable; multi-stage builds keep the size down.

#### 3

uk: Workflow на `pull_request_target` робить checkout коду з PR і запускає його тести. Чим це небезпечно?
en: A workflow on `pull_request_target` checks out the PR code and runs its tests. Why is that dangerous?

- [ ] uk: Тести запускатимуться двічі
  en: The tests will run twice
- [x] uk: `pull_request_target` має доступ до секретів базового репозиторію, тож код із форку може їх викрасти
  en: `pull_request_target` has access to the base repository's secrets, so code from a fork can steal them
- [ ] uk: `pull_request_target` не підтримує service containers
  en: `pull_request_target` does not support service containers
- [ ] uk: Checkout у такому workflow завжди бере стару версію коду
  en: Checkout in such a workflow always gets a stale version of the code

why.uk: `pull_request_target` виконується в контексті базової гілки з секретами й правами на запис. Запускати в ньому недовірений код PR не можна.
why.en: `pull_request_target` runs in the base branch's context with secrets and write permissions. Running untrusted PR code there is unsafe.

#### 4

uk: Як безпечніше підключати сторонню action у workflow?
en: What is the safer way to use a third-party action in a workflow?

- [x] uk: Закріпити на повному commit SHA, бо тег можна перенести на інший коміт
  en: Pin it to a full commit SHA, because a tag can be moved to another commit
- [ ] uk: Завжди використовувати гілку `main`, щоб отримувати виправлення безпеки
  en: Always use the `main` branch to get security fixes
- [ ] uk: Копіювати код action у кожен workflow вручну
  en: Copy the action's code into every workflow by hand
- [ ] uk: Використовувати мажорний тег, бо GitHub гарантує його незмінність
  en: Use the major tag, because GitHub guarantees it never changes

why.uk: Тег чи гілка можуть вказати на шкідливий код після компрометації автора. SHA незмінний, а оновлення можна автоматизувати через Dependabot.
why.en: A tag or branch can point to malicious code after the author is compromised. A SHA is immutable, and updates can be automated with Dependabot.

## Skill: ml-basics

uk: Основи Machine Learning
en: Machine learning basics
requires: python

### Description

uk: NumPy і Pandas, розбиття на train/validation/test, overfitting, метрики (precision, recall, F1, ROC-AUC), pipelines у scikit-learn, gradient descent і базова ідея нейромереж. Без цього неможливо чесно оцінити якість моделі, класифікатора чи навіть RAG-системи.
en: NumPy and Pandas, train/validation/test splits, overfitting, metrics (precision, recall, F1, ROC-AUC), scikit-learn pipelines, gradient descent and the basic idea of neural networks. Without this you cannot honestly evaluate a model, a classifier or even a RAG system.

### Sources

- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course)
- [3Blue1Brown: Neural Networks](https://www.3blue1brown.com/topics/neural-networks)
- [NumPy Quickstart](https://numpy.org/doc/stable/user/quickstart.html)
- [pandas: Getting started](https://pandas.pydata.org/docs/getting_started/index.html)
- [scikit-learn: Getting Started](https://scikit-learn.org/stable/getting_started.html)
- [scikit-learn: Common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html)

### Tasks

- uk: Завантажити датасет відгуків у Pandas і дослідити баланс класів, пропуски та розподіл довжини текстів.
  en: Load a review dataset into Pandas and explore class balance, missing values and text length distribution.
- uk: Розбити дані на train/validation/test через `train_test_split` зі `stratify` і фіксованим `random_state`.
  en: Split the data into train/validation/test with `train_test_split`, `stratify` and a fixed `random_state`.
- uk: Зібрати `Pipeline` з `TfidfVectorizer` і `LogisticRegression` та вивести `classification_report` і confusion matrix.
  en: Build a `Pipeline` of `TfidfVectorizer` and `LogisticRegression` and print the `classification_report` and confusion matrix.
- uk: Порівняти модель із `DummyClassifier` і пояснити, чому accuracy оманлива на незбалансованих даних.
  en: Compare the model with a `DummyClassifier` and explain why accuracy is misleading on imbalanced data.
- uk: Підібрати гіперпараметр `C` через `GridSearchCV` на pipeline, не торкаючись test set.
  en: Tune the `C` hyperparameter with `GridSearchCV` on the pipeline without touching the test set.
- uk: Реалізувати gradient descent для лінійної регресії на NumPy і побудувати графік loss для трьох значень learning rate.
  en: Implement gradient descent for linear regression in NumPy and plot the loss for three learning rates.

### Project

uk: Класифікатор відгуків: scikit-learn pipeline, підбір гіперпараметрів через cross-validation, фінальні метрики на відкладеному test set, розбір щонайменше 20 помилок моделі з висновками в README.
en: A review classifier: a scikit-learn pipeline, hyperparameter tuning with cross-validation, final metrics on a held-out test set, and an analysis of at least 20 model errors with conclusions in the README.

### Quiz: basic

#### 1

uk: Чому test set не можна використовувати для підбору гіперпараметрів?
en: Why must the test set not be used for hyperparameter tuning?

- [ ] uk: Бо test set зазвичай найменший і модель на ньому не навчиться
  en: Because the test set is usually the smallest and the model cannot learn from it
- [ ] uk: Бо scikit-learn забороняє викликати `fit` на test set
  en: Because scikit-learn forbids calling `fit` on the test set
- [x] uk: Бо тоді оцінка на ньому стане оптимістичною: ви підігнали модель під ці дані
  en: Because its score becomes optimistic: you have tuned the model to that data
- [ ] uk: Бо гіперпараметри не впливають на якість на test set
  en: Because hyperparameters do not affect test set quality

why.uk: Test set має імітувати нові дані, яких модель і ви не бачили. Для підбору використовують validation set або cross-validation на train.
why.en: The test set must mimic new data that neither the model nor you have seen. Tune on a validation set or with cross-validation on train.

#### 2

uk: Train accuracy 99%, validation accuracy 70%. Що це найімовірніше означає?
en: Train accuracy is 99% and validation accuracy is 70%. What does this most likely mean?

- [x] uk: Overfitting: модель запамʼятала тренувальні дані й погано узагальнює
  en: Overfitting: the model memorized the training data and generalizes poorly
- [ ] uk: Underfitting: модель занадто проста для задачі
  en: Underfitting: the model is too simple for the task
- [ ] uk: Validation set занадто великий
  en: The validation set is too large
- [ ] uk: Learning rate занадто малий
  en: The learning rate is too small

why.uk: Великий розрив між train і validation — класична ознака overfitting. Допомагають регуляризація, простіша модель, більше даних або рання зупинка.
why.en: A large gap between train and validation is the classic sign of overfitting. Regularization, a simpler model, more data or early stopping help.

#### 3

uk: У датасеті 95% нормальних транзакцій і 5% шахрайських. Модель має accuracy 95%. Що найімовірніше?
en: A dataset has 95% normal transactions and 5% fraud. The model has 95% accuracy. What is most likely?

- [ ] uk: Модель відмінна, бо 95% — високий результат
  en: The model is excellent, because 95% is a high score
- [ ] uk: Модель перенавчена на шахрайських транзакціях
  en: The model is overfitted on the fraud transactions
- [ ] uk: Модель має recall 95% для шахрайства
  en: The model has 95% recall on fraud
- [x] uk: Модель може просто завжди казати «норма» і не знаходити жодного шахрайства
  en: The model may just always say "normal" and catch no fraud at all

why.uk: На незбалансованих даних accuracy маскує провал на малому класі. Дивіться на precision і recall для цільового класу та на confusion matrix.
why.en: On imbalanced data accuracy hides failure on the minority class. Look at precision and recall for the target class and at the confusion matrix.

#### 4

uk: Модель шукає шахрайські транзакції, а пропуск шахрайства коштує набагато дорожче за хибну тривогу. Яку метрику пріоритезувати?
en: A model flags fraud, and missing fraud costs far more than a false alarm. Which metric do you prioritize?

- [ ] uk: Precision, бо вона показує частку правильних тривог
  en: Precision, because it shows the share of correct alarms
- [x] uk: Recall, бо вона показує, яку частку справжнього шахрайства модель знаходить
  en: Recall, because it shows what share of actual fraud the model catches
- [ ] uk: Accuracy, бо вона враховує обидва класи
  en: Accuracy, because it accounts for both classes
- [ ] uk: Training loss, бо вона показує якість навчання
  en: Training loss, because it shows training quality

why.uk: Recall = TP / (TP + FN), тобто частка знайдених позитивних випадків. Коли дорогі пропуски, піднімають recall ціною частини precision.
why.en: Recall = TP / (TP + FN), the share of positive cases found. When misses are costly, you raise recall at the expense of some precision.

#### 5

uk: Під час gradient descent loss не зменшується, а скаче і зростає. Яка найімовірніша причина?
en: During gradient descent the loss does not decrease but jumps around and grows. What is the most likely cause?

- [ ] uk: Learning rate занадто малий
  en: The learning rate is too small
- [ ] uk: Модель занадто проста
  en: The model is too simple
- [x] uk: Learning rate занадто великий, і кроки перестрибують мінімум
  en: The learning rate is too large, and the steps overshoot the minimum
- [ ] uk: У датасеті занадто багато прикладів
  en: The dataset has too many examples

why.uk: Gradient descent рухається проти градієнта кроком розміру learning rate. Завеликий крок перестрибує мінімум і розганяє loss, замалий — збігається дуже повільно.
why.en: Gradient descent steps against the gradient by the learning rate. Too large a step overshoots the minimum and makes the loss blow up; too small converges very slowly.

#### 6

uk: Навіщо класти `StandardScaler` або `TfidfVectorizer` всередину `Pipeline`, а не викликати `fit` на всьому датасеті заздалегідь?
en: Why put `StandardScaler` or `TfidfVectorizer` inside a `Pipeline` instead of fitting it on the whole dataset up front?

- [ ] uk: Бо так модель навчається швидше
  en: Because the model trains faster that way
- [ ] uk: Бо `Pipeline` автоматично підбирає гіперпараметри
  en: Because `Pipeline` tunes hyperparameters automatically
- [ ] uk: Бо інакше не можна зберегти модель у файл
  en: Because otherwise the model cannot be saved to a file
- [x] uk: Щоб перетворення навчалося лише на train і статистики validation/test не протікали в модель
  en: So the transform is fitted only on train and validation/test statistics do not leak into the model

why.uk: Fit на всіх даних — це data leakage: середні, словник чи IDF уже «бачили» test. `Pipeline` гарантує правильний порядок і в cross-validation.
why.en: Fitting on all data is data leakage: the means, vocabulary or IDF have already "seen" the test set. A `Pipeline` keeps the right order, including in cross-validation.

### Quiz: advanced

#### 1

uk: Позитивний клас становить 0,5% даних. Модель має ROC-AUC 0,95, але на практиці більшість її тривог хибні. Як це пояснити?
en: The positive class is 0.5% of the data. The model has a ROC-AUC of 0.95, but most of its alerts are false in practice. How do you explain this?

- [ ] uk: ROC-AUC порахований неправильно, на таких даних він завжди близький до 0,5
  en: ROC-AUC was computed wrong; on such data it is always near 0.5
- [x] uk: ROC-AUC слабо реагує на false positives при великій кількості негативів; PR-крива і precision кажуть більше
  en: ROC-AUC barely reflects false positives when negatives dominate; the PR curve and precision tell more
- [ ] uk: Модель перенавчена, і ROC-AUC це вже показує
  en: The model is overfitted, and ROC-AUC already shows it
- [ ] uk: Потрібно рахувати accuracy, бо вона стійка до дисбалансу
  en: You should use accuracy, because it is robust to imbalance

why.uk: False positive rate ділиться на величезну кількість негативів, тож навіть тисячі хибних тривог дають малий FPR. Precision показує, яка частка тривог справжня.
why.en: The false positive rate is divided by a huge number of negatives, so even thousands of false alarms give a small FPR. Precision shows what share of alerts are real.

#### 2

uk: Модель прогнозує відтік клієнтів наступного місяця. Дані випадково перемішали і розбили на train/test, і метрики чудові, а в продакшені значно гірші. Чому?
en: A model predicts next month's customer churn. The data was shuffled and split randomly, metrics look great, but production results are much worse. Why?

- [ ] uk: Модель занадто проста для продакшен-даних
  en: The model is too simple for production data
- [ ] uk: У продакшені треба використовувати той самий `random_state`
  en: Production must use the same `random_state`
- [x] uk: Випадкове розбиття пустило «майбутнє» в train; для часових даних потрібен split за часом
  en: The random split leaked "future" data into train; time-dependent data needs a time-based split
- [ ] uk: Test set був занадто великим
  en: The test set was too large

why.uk: Коли train містить пізніші за test дані, модель користується інформацією, недоступною на момент прогнозу. Валідація має імітувати реальний порядок подій.
why.en: When train contains data from after the test period, the model uses information that would not exist at prediction time. Validation must mimic the real order of events.

#### 3

uk: Класифікатор повертає ймовірність, а продукт має ухвалити рішення «так/ні». Як обрати поріг?
en: A classifier returns a probability, and the product must make a yes/no decision. How do you choose the threshold?

- [ ] uk: Завжди 0,5, бо це математично правильний поріг
  en: Always 0.5, because it is the mathematically correct threshold
- [ ] uk: Обрати поріг, що дає найкращий F1 на test set
  en: Pick the threshold that gives the best F1 on the test set
- [ ] uk: Обрати поріг, при якому модель найчастіше каже «так»
  en: Pick the threshold at which the model says "yes" most often
- [x] uk: На validation set з урахуванням вартості помилок обох типів, а test лишити для фінальної перевірки
  en: On the validation set, weighing the cost of both error types, and keep the test set for the final check

why.uk: Поріг — це бізнес-рішення про баланс precision і recall. Підбирати його на test означає знову підганяти модель під test.
why.en: The threshold is a business decision about the precision/recall trade-off. Picking it on the test set means tuning to the test set again.

#### 4

uk: Модель, що добре працювала на старті, за пів року помітно погіршилася, хоча код не змінювався. Що найімовірніше і що робити?
en: A model that worked well at launch got noticeably worse six months later, though the code did not change. What is most likely and what should you do?

- [x] uk: Data drift: змінився розподіл вхідних даних; моніторити розподіли й метрики на розмічених зразках і перенавчати
  en: Data drift: the input distribution changed; monitor distributions and metrics on labeled samples and retrain
- [ ] uk: Ваги моделі деградують із часом через округлення
  en: The model weights degrade over time due to rounding
- [ ] uk: Модель перенавчилася на продакшен-запитах
  en: The model overfitted on production requests
- [ ] uk: Треба збільшити learning rate і продовжити навчання на старих даних
  en: Increase the learning rate and keep training on the old data

why.uk: Модель — це знімок світу на момент навчання. Користувачі, продукт і сезонність змінюються, тому якість треба вимірювати постійно, а не лише перед релізом.
why.en: A model is a snapshot of the world at training time. Users, product and seasonality change, so quality must be measured continuously, not only before release.

## Skill: llm-basics

uk: Основи LLM
en: LLM fundamentals
requires: ml-basics

### Description

uk: Токени й tokenization, transformer та attention на рівні концепцій, context window, sampling (temperature, top-p), embeddings і cosine similarity, hallucinations, різниця між pretraining та instruction tuning. Це ментальна модель, без якої промпти, RAG і агенти перетворюються на шаманство.
en: Tokens and tokenization, the transformer and attention at concept level, the context window, sampling (temperature, top-p), embeddings and cosine similarity, hallucinations, and pretraining vs instruction tuning. This is the mental model without which prompts, RAG and agents turn into guesswork.

### Sources

- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1)
- [Hugging Face LLM Course: Tokenizers](https://huggingface.co/learn/llm-course/chapter6/1)
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [Hugging Face: Generation strategies](https://huggingface.co/docs/transformers/main/en/generation_strategies)
- [Sentence Transformers](https://sbert.net/)

### Tasks

- uk: Токенізувати однаковий текст англійською та українською через `AutoTokenizer` і порівняти кількість токенів та розбиття рідкісних слів.
  en: Tokenize the same text in English and Ukrainian with `AutoTokenizer` and compare token counts and how rare words are split.
- uk: Отримати embeddings для 20 речень через sentence-transformers, реалізувати cosine similarity на NumPy і знайти 3 найближчі речення для кожного.
  en: Get embeddings for 20 sentences with sentence-transformers, implement cosine similarity in NumPy, and find the 3 nearest sentences for each.
- uk: Згенерувати текст малою відкритою моделлю через `pipeline("text-generation")` з різними `temperature` і `top_p` та записати, як змінюються відповіді.
  en: Generate text with a small open model via `pipeline("text-generation")` at different `temperature` and `top_p` values and note how the outputs change.
- uk: Порахувати токени довгого документа перед відправкою в модель і реалізувати обрізання або розбиття, щоб вкластися в context window.
  en: Count the tokens of a long document before sending it to a model and implement truncation or splitting to fit the context window.
- uk: Зібрати 5 прикладів hallucinations (вигадані факти чи посилання) і для кожного записати, який контекст у промпті їм запобіг би.
  en: Collect 5 examples of hallucinations (made-up facts or citations) and note for each what context in the prompt would have prevented it.

### Project

uk: Semantic search: 500–1000 документів, embeddings збережені локально, cosine similarity реалізована вручну, пошук за текстовим запитом і письмове порівняння з keyword search щонайменше на 10 запитах.
en: Semantic search: 500–1000 documents, embeddings stored locally, cosine similarity implemented by hand, search by text query, and a written comparison with keyword search on at least 10 queries.

### Quiz: basic

#### 1

uk: Чому LLM часто помиляється, коли рахує літери в слові?
en: Why do LLMs often get it wrong when counting letters in a word?

- [ ] uk: Бо моделі навчають лише на числах, а не на тексті
  en: Because models are trained only on numbers, not text
- [x] uk: Бо модель бачить токени (часто частини слів), а не окремі символи
  en: Because the model sees tokens (often word pieces), not individual characters
- [ ] uk: Бо context window занадто малий для одного слова
  en: Because the context window is too small for a single word
- [ ] uk: Бо temperature за замовчуванням додає випадкові літери
  en: Because the default temperature adds random letters

why.uk: Tokenizer розбиває текст на subword-токени, і модель працює з їхніми ідентифікаторами. Інформація про окремі літери всередині токена для неї непряма.
why.en: The tokenizer splits text into subword tokens, and the model works with their ids. Information about individual letters inside a token is only indirect.

#### 2

uk: Що робить параметр temperature під час генерації?
en: What does the temperature parameter do during generation?

- [ ] uk: Обмежує максимальну довжину відповіді
  en: It limits the maximum response length
- [ ] uk: Визначає, скільки документів модель читає з інтернету
  en: It sets how many documents the model reads from the internet
- [ ] uk: Змінює ваги моделі під час інференсу
  en: It changes the model weights during inference
- [x] uk: Масштабує logits перед softmax: низька робить розподіл різкішим, висока — пласкішим і різноманітнішим
  en: It scales the logits before softmax: low makes the distribution sharper, high makes it flatter and more varied

why.uk: Модель видає розподіл ймовірностей наступного токена. Temperature змінює його форму, а ваги моделі лишаються тими самими.
why.en: The model outputs a probability distribution over the next token. Temperature changes its shape; the model weights stay the same.

#### 3

uk: Що означає `top_p=0.9` (nucleus sampling)?
en: What does `top_p=0.9` (nucleus sampling) mean?

- [x] uk: Вибір лише з найменшого набору токенів, сумарна ймовірність яких сягає 0,9
  en: Sampling only from the smallest set of tokens whose cumulative probability reaches 0.9
- [ ] uk: Модель відкидає 10% найдовших токенів
  en: The model drops the 10% longest tokens
- [ ] uk: Генерація зупиняється, коли впевненість падає нижче 0,9
  en: Generation stops when confidence drops below 0.9
- [ ] uk: Береться завжди 90 найімовірніших токенів
  en: The 90 most probable tokens are always used

why.uk: Top-p відсікає «довгий хвіст» малоймовірних токенів, а розмір набору адаптується: коли модель упевнена, кандидатів мало, коли ні — більше.
why.en: Top-p cuts off the long tail of unlikely tokens, and the set size adapts: few candidates when the model is confident, more when it is not.

#### 4

uk: Як на концептуальному рівні працює self-attention?
en: How does self-attention work at the concept level?

- [ ] uk: Кожен токен обробляється окремо, а потім результати конкатенуються
  en: Each token is processed independently and the results are concatenated
- [ ] uk: Модель читає текст справа наліво, щоб краще запамʼятати кінець
  en: The model reads text right to left to remember the end better
- [x] uk: Кожен токен отримує зважену суміш представлень інших токенів, а ваги залежать від схожості query і key
  en: Each token gets a weighted mix of other tokens' representations, with weights from query-key similarity
- [ ] uk: Модель шукає в словнику синоніми кожного токена
  en: The model looks up synonyms of each token in a dictionary

why.uk: Для кожного токена рахуються query, key і value. Схожість query з keys дає ваги, якими змішуються values, тож контекст впливає на представлення кожного слова.
why.en: Each token has a query, a key and a value. Query-key similarity gives the weights used to mix the values, so context shapes every word's representation.

#### 5

uk: Cosine similarity двох embeddings дорівнює 0,95. Що це означає?
en: The cosine similarity of two embeddings is 0.95. What does this mean?

- [ ] uk: Тексти збігаються на 95% символів
  en: The texts share 95% of their characters
- [ ] uk: Один текст на 95% довший за інший
  en: One text is 95% longer than the other
- [ ] uk: Модель на 95% упевнена, що тексти правдиві
  en: The model is 95% confident the texts are true
- [x] uk: Вектори майже однаково спрямовані, тобто за цією моделлю тексти близькі за змістом
  en: The vectors point in almost the same direction, so by this model the texts are close in meaning

why.uk: Cosine similarity вимірює кут між векторами і не залежить від їхньої довжини. Близькість «за змістом» — це те, чого навчилася конкретна embedding-модель.
why.en: Cosine similarity measures the angle between vectors and ignores their length. "Close in meaning" is whatever the specific embedding model learned.

#### 6

uk: Що таке context window?
en: What is the context window?

- [ ] uk: Час, протягом якого модель памʼятає попередні діалоги з користувачем
  en: How long the model remembers previous conversations with a user
- [x] uk: Максимальна кількість токенів, яку модель обробляє за раз; поза нею модель нічого не памʼятає
  en: The maximum number of tokens the model processes at once; outside it the model remembers nothing
- [ ] uk: Кількість відповідей, які модель генерує паралельно
  en: The number of responses the model generates in parallel
- [ ] uk: Розмір навчального датасету моделі в токенах
  en: The size of the model's training dataset in tokens

why.uk: Модель не має памʼяті між запитами: усе, що вона «знає» про розмову, має бути в контексті. У ліміт зазвичай входять і вхідні токени, і згенеровані.
why.en: The model has no memory between requests: everything it "knows" about the conversation must be in the context. The limit usually covers both input and generated tokens.

### Quiz: advanced

#### 1

uk: Асистент вигадує неіснуючі пункти внутрішньої політики компанії. Що найефективніше зменшить проблему?
en: An assistant makes up clauses of an internal company policy that do not exist. What reduces this most effectively?

- [ ] uk: Поставити `temperature=0`, бо hallucinations зʼявляються через випадковість
  en: Set `temperature=0`, because hallucinations come from randomness
- [ ] uk: Додати в промпт фразу «не вигадуй»
  en: Add "do not make things up" to the prompt
- [x] uk: Давати моделі релевантні фрагменти документів, дозволяти відповідь «не знаю» і перевіряти посилання на джерела
  en: Give the model relevant document excerpts, allow an "I don't know" answer, and verify citations to sources
- [ ] uk: Взяти модель з більшим context window
  en: Use a model with a larger context window

why.uk: Модель навчена продовжувати текст правдоподібно, а не перевіряти факти, і внутрішньої політики вона не бачила. Grounding на джерелах і перевірка відповіді працюють; `temperature=0` лише робить ту саму вигадку стабільною.
why.en: The model is trained to continue text plausibly, not to check facts, and it never saw the internal policy. Grounding in sources and verifying answers work; `temperature=0` only makes the same fabrication consistent.

#### 2

uk: Ви ставите питання base-моделі (без instruction tuning), а вона відповідає списком схожих питань. Чому?
en: You ask a base model (no instruction tuning) a question, and it replies with a list of similar questions. Why?

- [ ] uk: Base-моделі не вміють генерувати текст українською
  en: Base models cannot generate text in Ukrainian
- [x] uk: Base-модель лише продовжує текст найімовірнішим чином, а виконувати інструкції її вчать на етапі instruction tuning
  en: A base model only continues text in the most likely way; following instructions is taught during instruction tuning
- [ ] uk: Context window base-моделі вміщує лише одне питання
  en: A base model's context window fits only one question
- [ ] uk: У base-моделі завжди висока temperature
  en: Base models always run at high temperature

why.uk: Pretraining вчить передбачати наступний токен на великому корпусі, де після питання часто йде ще питання. Instruction tuning і навчання на вподобаннях роблять із моделі асистента.
why.en: Pretraining teaches next-token prediction on a large corpus, where a question is often followed by more questions. Instruction tuning and preference training turn the model into an assistant.

#### 3

uk: Команда переходить на нову embedding-модель і хоче використовувати її лише для нових документів. Що не так?
en: A team switches to a new embedding model and wants to use it only for new documents. What is wrong?

- [ ] uk: Нічого: усі embeddings однієї розмірності сумісні
  en: Nothing: all embeddings of the same dimension are compatible
- [ ] uk: Потрібно лише нормалізувати старі вектори
  en: You only need to normalize the old vectors
- [ ] uk: Нові embeddings будуть точнішими, тож старі просто трохи гірше ранжуватимуться
  en: New embeddings are more accurate, so old ones will just rank a bit worse
- [x] uk: Вектори різних моделей живуть у різних просторах і не порівнюються; корпус треба переіндексувати повністю
  en: Vectors from different models live in different spaces and cannot be compared; the whole corpus must be re-embedded

why.uk: Кожна модель вчить власний простір, і координати однієї нічого не означають для іншої, навіть за однакової розмірності. Міграцію планують як повну переіндексацію.
why.en: Each model learns its own space, and one model's coordinates mean nothing to another, even at the same dimension. Plan the migration as a full re-index.

#### 4

uk: Чому не варто просто класти всі документи компанії в контекст моделі з великим context window?
en: Why not just put all company documents into the context of a model with a large context window?

- [x] uk: Вартість і latency ростуть з кількістю токенів, а модель гірше використовує інформацію, загублену в довгому контексті
  en: Cost and latency grow with token count, and the model makes worse use of information buried in a long context
- [ ] uk: Моделі з великим context window не підтримують українську
  en: Models with a large context window do not support Ukrainian
- [ ] uk: Великий контекст вимикає можливість використовувати temperature
  en: A large context disables the temperature setting
- [ ] uk: Великий контекст робить модель детермінованою
  en: A large context makes the model deterministic

why.uk: У стандартній attention обчислення ростуть квадратично з довжиною послідовності, і за кожен токен платять. Тому зазвичай спершу знаходять релевантні фрагменти (retrieval), а не дають усе.
why.en: Standard attention compute grows quadratically with sequence length, and every token is billed. That is why you usually retrieve the relevant pieces first instead of sending everything.
