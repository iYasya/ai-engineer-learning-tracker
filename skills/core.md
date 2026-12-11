# Core

uk: Спільний стовбур
en: Shared trunk
order: 0

## Skill: python

uk: Python та typing
en: Python and typing

### Description

uk: Мова Python на рівні продакшн-коду: collections і comprehensions, functions, closures і decorators, класи, наслідування та dataclasses, type hints, generics і `Protocol`, iterators і generators, context managers, exceptions, керування памʼяттю в CPython, virtual environments і залежності через uv. Це фундамент для всього іншого: майже весь AI-стек (SDK, ML-бібліотеки, фреймворки для агентів) написаний на Python і спирається на типи.
en: Python at production level: collections and comprehensions, functions, closures and decorators, classes, inheritance and dataclasses, type hints, generics and `Protocol`, iterators and generators, context managers, exceptions, memory management in CPython, virtual environments and dependencies with uv. It is the foundation for everything else: almost the whole AI stack (SDKs, ML libraries, agent frameworks) is Python and relies on types.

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
- uk: Побудувати ієрархію доменних винятків (`AppError` → `NotFound`, `ValidationFailed`), обгортати низькорівневі помилки через `raise ... from err` і перевірити, що traceback зберігає першопричину.
  en: Build a domain exception hierarchy (`AppError` → `NotFound`, `ValidationFailed`), wrap low-level errors with `raise ... from err`, and check that the traceback keeps the root cause.
- uk: Типізувати вкладену структуру (наприклад, конфіг з `TypedDict`, `Literal` і `dict[str, list[...]]`) так, щоб `mypy --strict` ловив опечатку в ключі та неприпустиме значення.
  en: Type a nested structure (for example, a config with `TypedDict`, `Literal` and `dict[str, list[...]]`) so that `mypy --strict` catches a typo in a key and an invalid value.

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

- [ ] uk: `Protocol` перевіряє типи аргументів на кожному виклику, а `ABC` — лише при створенні класу
  en: `Protocol` checks argument types on every call, while an `ABC` checks them only at class creation
- [ ] uk: `Protocol` можна використовувати лише з dataclasses, бо він читає анотації їхніх полів, щоб побудувати інтерфейс
  en: `Protocol` can only be used with dataclasses, because it reads their field annotations to build the interface
- [ ] uk: `Protocol` швидший, бо не створює таблицю методів і не шукає по MRO на кожному виклику
  en: `Protocol` is faster because it builds no method table and skips the MRO lookup on each call
- [x] uk: Клас відповідає `Protocol`, якщо має потрібні методи, навіть не успадковуючи його
  en: A class satisfies a `Protocol` by having the right methods, without inheriting from it

why.uk: `Protocol` — це structural subtyping («duck typing» для type checker): відповідність визначається формою класу, а не ієрархією. `ABC` вимагає явного успадкування або реєстрації.
why.en: `Protocol` is structural subtyping (duck typing for the type checker): conformance depends on the class's shape, not its hierarchy. An `ABC` needs explicit inheritance or registration.

#### 3

uk: Що станеться, якщо передати рядок у параметр з анотацією `count: int` у звичайній функції?
en: What happens if you pass a string to a parameter annotated `count: int` in a plain function?

- [x] uk: Нічого: Python не перевіряє анотації під час виконання, помилку знайде лише type checker
  en: Nothing: Python does not enforce annotations at runtime; only a type checker reports it
- [ ] uk: Python автоматично перетворить рядок на `int` під час виклику, так само як це роблять Pydantic і FastAPI
  en: Python converts the string to `int` automatically on the call, the same way Pydantic and FastAPI do
- [ ] uk: Виклик впаде з `TypeError` ще до виконання тіла функції, бо анотації перевіряються на вході
  en: The call fails with `TypeError` before the body runs, since annotations are checked on entry
- [ ] uk: Інтерпретатор видасть `SyntaxWarning` під час імпорту модуля, а потім виконає виклик як звичайно
  en: The interpreter emits a `SyntaxWarning` when the module is imported and then runs the call as usual

why.uk: Анотації — це метадані. Їх перевіряють mypy/pyright статично, а бібліотеки на кшталт Pydantic або FastAPI читають їх явно, щоб валідувати дані.
why.en: Annotations are metadata. mypy/pyright check them statically, and libraries like Pydantic or FastAPI read them explicitly to validate data.

#### 4

uk: Чому `sum(x * x for x in range(10**9))` не вичерпує памʼять, а `sum([x * x for x in range(10**9)])` може?
en: Why does `sum(x * x for x in range(10**9))` not exhaust memory while `sum([x * x for x in range(10**9)])` might?

- [ ] uk: Generator expression CPython компілює в C, тому він узагалі не створює Python-обʼєктів у heap
  en: A generator expression is compiled to C by CPython, so it creates no Python objects on the heap at all
- [x] uk: Generator expression віддає значення по одному, а list comprehension спершу будує весь список
  en: A generator expression yields values one at a time, while a list comprehension builds the whole list first
- [ ] uk: `sum` кешує проміжні часткові суми лише для списків, тож версія зі списком тримає мільярд int у памʼяті
  en: `sum` caches intermediate partial sums only for lists, so the list version holds a billion integers in memory
- [ ] uk: Квадратні дужки змушують Python використовувати `float` замість `int`
  en: Square brackets make Python use `float` instead of `int`

why.uk: Generators ліниві: наступне значення обчислюється лише тоді, коли споживач його просить, тому памʼять стала незалежно від кількості елементів.
why.en: Generators are lazy: the next value is computed only when the consumer asks for it, so memory stays constant regardless of the number of items.

#### 5

uk: У блоці `with` виникає виняток. Що робить context manager?
en: An exception is raised inside a `with` block. What does the context manager do?

- [ ] uk: `__exit__` при винятку не викликається, ресурс треба закрити вручну в `except`
  en: `__exit__` is not called on an exception; the resource must be closed manually in `except`
- [ ] uk: Виняток завжди пригнічується, щоб ресурс встиг закритися
  en: The exception is always suppressed so the resource can close
- [ ] uk: `__exit__` викликається лише для винятків-підкласів `OSError`, інші помилки пропускають очищення
  en: `__exit__` is called only for subclasses of `OSError`; other exceptions skip the cleanup
- [x] uk: `__exit__` викликається з даними про виняток; якщо він поверне `True`, виняток пригнічується
  en: `__exit__` is called with the exception details; if it returns `True`, the exception is suppressed

why.uk: Context manager гарантує очищення за будь-якого виходу з блоку. Виняток прокидається далі, якщо `__exit__` не повернув істинне значення.
why.en: A context manager guarantees cleanup however the block exits. The exception propagates unless `__exit__` returns a truthy value.

#### 6

uk: Навіщо в decorator обгортати внутрішню функцію в `@functools.wraps(func)`?
en: Why wrap the inner function of a decorator in `@functools.wraps(func)`?

- [ ] uk: Без нього decorator не можна застосувати до методів класу, бо `self` не передається в обгортку
  en: Without it the decorator cannot be applied to class methods, because `self` is not passed to the wrapper
- [x] uk: Щоб обгортка зберегла `__name__`, `__doc__` і посилання на оригінал для introspection та логів
  en: So the wrapper keeps `__name__`, `__doc__` and a link to the original for introspection and logs
- [ ] uk: Щоб decorator виконувався лише один раз при імпорті модуля
  en: So the decorator runs only once, when the module is imported
- [ ] uk: Щоб Python перевикористовував frame оригіналу і не створював новий при кожному виклику
  en: So Python reuses the original function's frame and does not create a new one on every call

why.uk: Без `wraps` обгортка виглядає як функція `wrapper`: ламаються логи, документація, а також інструменти, що читають сигнатуру (FastAPI, pytest).
why.en: Without `wraps` the wrapper looks like a function called `wrapper`: logs and docs break, and so do tools that read the signature (FastAPI, pytest).

#### 7

uk: `fns = [lambda: i for i in range(3)]`. Що поверне `[f() for f in fns]`?
en: `fns = [lambda: i for i in range(3)]`. What does `[f() for f in fns]` return?

- [ ] `[0, 1, 2]`
- [x] `[2, 2, 2]`
- [ ] `[None, None, None]`
- [ ] uk: `NameError`, бо `i` не існує після завершення comprehension
  en: `NameError`, because `i` no longer exists once the comprehension ends

why.uk: Closure захоплює змінну, а не її значення: усі lambda читають `i` вже після завершення циклу. Фікс — default-аргумент `lambda i=i: i` або `functools.partial`.
why.en: A closure captures the variable, not its value: every lambda reads `i` after the loop has finished. The fix is a default argument `lambda i=i: i` or `functools.partial`.

#### 8

uk: Навіщо писати `raise ConfigError("bad config") from err` усередині `except KeyError as err`?
en: Why write `raise ConfigError("bad config") from err` inside `except KeyError as err`?

- [x] uk: Щоб зберегти першопричину в `__cause__` і показати її в traceback як пряму причину
  en: To keep the root cause in `__cause__` and show it in the traceback as the direct cause
- [ ] uk: Щоб `KeyError` перехопив ще раз зовнішній `except KeyError` вище по стеку викликів
  en: So that an outer `except KeyError` higher up the call stack catches the `KeyError` again
- [ ] uk: Щоб Python не створював новий обʼєкт винятку і не витрачав памʼять на traceback
  en: So Python creates no new exception object and spends no memory on the traceback
- [ ] uk: Без `from` піднімати новий виняток усередині `except` заборонено, це `SyntaxError`
  en: Without `from`, raising a new exception inside `except` is forbidden and is a `SyntaxError`

why.uk: `from err` записує першопричину в `__cause__`, і traceback показує «The above exception was the direct cause». Без `from` вона теж зберігається (у `__context__`), але виглядає як нова помилка під час обробки.
why.en: `from err` stores the root cause in `__cause__`, and the traceback says "The above exception was the direct cause". Without `from` it is still kept (in `__context__`), but reads as a new error raised while handling the first.

### Quiz: advanced

#### 1

uk: Сервіс отримує JSON від клієнтів і передає дані глибше в бізнес-логіку. Який підхід до моделей найрозумніший?
en: A service receives JSON from clients and passes the data down into business logic. Which approach to models makes the most sense?

- [ ] uk: Скрізь моделі Pydantic, бо валідація на кожному рівні робить код надійнішим
  en: Pydantic models everywhere, because validation at every layer makes the code safer
- [ ] uk: Скрізь `dict`, бо так немає накладних витрат на створення обʼєктів
  en: Plain `dict` everywhere, because it has no object creation overhead
- [x] uk: Pydantic на межі системи для недовірених даних, усередині — dataclasses або прості класи
  en: Pydantic at the system boundary for untrusted data, dataclasses or plain classes inside
- [ ] uk: `TypedDict` на межі системи, бо він сам валідує всі вхідні дані під час виконання
  en: `TypedDict` at the boundary, because it validates the incoming data at runtime

why.uk: Валідувати варто там, де дані недовірені; усередині типи вже гарантовані, і повторна валідація лише коштує CPU. `TypedDict` нічого не перевіряє під час виконання.
why.en: Validate where data is untrusted; inside, the types are already guaranteed and re-validating only costs CPU. `TypedDict` checks nothing at runtime.

#### 2

uk: Код парсить відповідь зовнішнього API без схеми. Що краще для типізації сирих даних?
en: Code parses an external API response that has no schema. What is better for typing the raw data?

- [ ] uk: `Any`, бо він дозволяє будь-які операції, не заважає рефакторингу, а решту типів mypy однаково виведе сам
  en: `Any`, because it allows any operation, never gets in the way of refactoring, and mypy infers the rest anyway
- [x] uk: `object` або `TypedDict` з явним звуженням типів, бо `Any` вимикає перевірки скрізь, куди потрапляє значення
  en: `object` or a `TypedDict` with explicit narrowing, because `Any` disables checks everywhere the value flows
- [ ] uk: `# type: ignore` на кожному рядку, бо це найточніше документує проблему
  en: `# type: ignore` on every line, because that documents the problem most precisely
- [ ] uk: `str`, бо JSON однаково є текстом, а конкретні типи можна відновити пізніше через `json.loads` у місці виклику
  en: `str`, because JSON is text anyway and the concrete types can be restored later with `json.loads` where needed

why.uk: `Any` «заражає» код: усе, що з нього виходить, теж не перевіряється. `object` змушує явно перевірити тип перед використанням, тож помилки ловляться на межі.
why.en: `Any` spreads: everything derived from it is unchecked too. `object` forces an explicit type check before use, so errors are caught at the boundary.

#### 3

uk: Generator відкриває файл у `with` і віддає рядки. Споживач бере перші 10 рядків і зупиняється, але тримає посилання на generator. Що з файлом?
en: A generator opens a file in `with` and yields lines. The consumer takes the first 10 lines and stops but keeps a reference to the generator. What happens to the file?

- [ ] uk: Файл закривається одразу після останнього виклику `next()`, бо споживач перестав ітерувати
  en: The file is closed right after the last `next()` call, since the consumer has stopped iterating
- [ ] uk: Файл закривається щоразу, коли generator віддає керування через `yield`, і знову відкривається на наступному `next()`
  en: The file is closed every time the generator yields control and reopened on the next `next()` call
- [ ] uk: Python забороняє `with` усередині generator-функції, тож код впаде з `SyntaxError` при імпорті
  en: Python forbids `with` inside a generator function, so the code fails with a `SyntaxError` on import
- [x] uk: Файл лишається відкритим, доки generator не закриють через `close()` або збирач сміття
  en: The file stays open until the generator is closed by `close()` or the garbage collector

why.uk: Блок `with` у generator завершується, лише коли generator вичерпано або закрито. Для довгоживучих сервісів краще явно закривати generator (`contextlib.closing`) або відкривати ресурс у споживача.
why.en: A `with` block inside a generator exits only when the generator is exhausted or closed. In long-running services close it explicitly (`contextlib.closing`) or open the resource in the consumer.

#### 4

uk: Для сервісу, що деплоїться в Docker, ви вирішуєте, чи комітити `uv.lock`. Яке рішення правильне і чому?
en: For a service deployed in Docker you decide whether to commit `uv.lock`. Which decision is right and why?

- [x] uk: Комітити: застосунку потрібні відтворювані збірки, однакові версії в CI, локально і в продакшені
  en: Commit it: an application needs reproducible builds with the same versions in CI, locally and in production
- [ ] uk: Не комітити: lock-файл потрібен лише бібліотекам у PyPI, а Docker-образ і так фіксує версії
  en: Do not commit it: lock files are only for libraries on PyPI, and the Docker image pins versions anyway
- [ ] uk: Не комітити: діапазонів версій у `pyproject.toml` достатньо для відтворюваності
  en: Do not commit it: version ranges in `pyproject.toml` are enough for reproducibility
- [ ] uk: Комітити лише в гілку релізу, щоб він не блокував звичайні оновлення залежностей у main
  en: Commit it only to the release branch, so it does not block routine dependency updates on main

why.uk: Діапазони в `pyproject.toml` дозволяють різні транзитивні версії в різний час. Lock-файл фіксує точне дерево залежностей; оновлення роблять явно через `uv lock --upgrade`.
why.en: Ranges in `pyproject.toml` allow different transitive versions at different times. The lock file pins the exact dependency tree; upgrades happen explicitly with `uv lock --upgrade`.

#### 5

uk: Довгоживучий сервіс поступово росте в памʼяті. Причина — метод з `@functools.cache` у класі, екземпляри якого створюються на кожен запит. Що відбувається?
en: A long-running service slowly grows in memory. The cause is a method decorated with `@functools.cache` on a class instantiated per request. What is happening?

- [x] uk: Кеш тримає `self` у ключах, тож усі екземпляри лишаються досяжними і не звільняються
  en: The cache holds `self` in its keys, so every instance stays reachable and cannot be freed
- [ ] uk: `functools.cache` копіює весь екземпляр на кожен виклик, і копії накопичуються в heap
  en: `functools.cache` copies the whole instance on every call, and the copies pile up on the heap
- [ ] uk: Reference counting не працює для методів класу, тому звільнити їх може лише циклічний GC
  en: Reference counting does not apply to class methods, so only the cyclic GC can free them
- [ ] uk: Кеш живе в окремому потоці, а CPython не звільняє памʼять, виділену в інших потоках
  en: The cache lives in a separate thread, and CPython does not free memory allocated by other threads

why.uk: CPython звільняє обʼєкт, щойно його лічильник посилань падає до нуля (цикли прибирає GC). Кеш на рівні класу — сильне посилання на кожен `self`. Фікс: кеш з `maxsize`, кеш на рівні екземпляра (`cached_property`) або функція без `self`.
why.en: CPython frees an object as soon as its reference count drops to zero (the GC handles cycles). A class-level cache is a strong reference to every `self`. Fix it with a bounded `maxsize`, a per-instance cache (`cached_property`) or a function without `self`.

#### 6

uk: Decorator `timed` міряє час так: `start = perf_counter(); result = func(*args, **kwargs); log(perf_counter() - start)`. Його застосували до `async def` функції. Що покаже лог?
en: A `timed` decorator measures time like this: `start = perf_counter(); result = func(*args, **kwargs); log(perf_counter() - start)`. It is applied to an `async def` function. What does the log show?

- [ ] uk: Повний час виконання coroutine, бо decorator чекає на її результат
  en: The full run time of the coroutine, because the decorator waits for its result
- [x] uk: Майже нуль: виклик лише створює coroutine, тож потрібна `async` обгортка з `await`
  en: Almost zero: the call only creates a coroutine, so an `async` wrapper with `await` is needed
- [ ] uk: Decorator впаде з `TypeError`, бо до `async def` функцій decorators не застосовуються
  en: The decorator fails with `TypeError`, because decorators cannot wrap `async def` functions
- [ ] uk: Час до першого `await` у функції, бо саме тоді event loop перемикається на іншу task
  en: The time until the first `await` in the function, since that is when the loop switches tasks

why.uk: Виклик `async def` функції повертає coroutine, не виконуючи тіла. Decorator для async-функцій має бути `async def wrapper` з `await func(...)`; універсальний decorator перевіряє `inspect.iscoroutinefunction`.
why.en: Calling an `async def` function returns a coroutine without running the body. A decorator for async functions must be an `async def wrapper` with `await func(...)`; a universal one checks `inspect.iscoroutinefunction`.

## Skill: async-python

uk: asyncio та concurrency
en: asyncio and concurrency
requires: python

### Description

uk: Event loop, tasks, `gather` і `TaskGroup`, semaphores, timeouts, cancellation, різниця між sync та async I/O і між concurrency та parallelism, а також коли брати threads чи processes з огляду на GIL і free-threaded збірку CPython. AI-сервіси здебільшого чекають на мережу (LLM API, vector DB), тому від правильної concurrency залежать latency і пропускна здатність.
en: The event loop, tasks, `gather` and `TaskGroup`, semaphores, timeouts, cancellation, sync vs async I/O and concurrency vs parallelism, and when to reach for threads or processes given the GIL and the free-threaded CPython build. AI services mostly wait on the network (LLM APIs, vector DBs), so latency and throughput depend on getting concurrency right.

### Sources

- [Python: asyncio](https://docs.python.org/3/library/asyncio.html)
- [Python: Coroutines and Tasks](https://docs.python.org/3/library/asyncio-task.html)
- [Python: asyncio synchronization primitives](https://docs.python.org/3/library/asyncio-sync.html)
- [Python: Developing with asyncio](https://docs.python.org/3/library/asyncio-dev.html)
- [Python: concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- [Python: Free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html)
- [Real Python: Async IO in Python](https://realpython.com/async-io-python/)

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

uk: Асинхронний HTTP-клієнт на `httpx` і `asyncio`: приймає список URL і виконує запити паралельно з лімітом одночасних запитів; має timeout і retry з exponential backoff та jitter; обробляє помилки окремих URL без падіння всього батчу і повертає результат для кожного; збирає статистику часу (p50/p95, кількість успішних і невдалих запитів, retries); має щонайменше 15 unit tests на `pytest`, що не ходять у мережу (`httpx.MockTransport`); код проходить `ruff` і `mypy --strict` і опублікований на GitHub.
en: An async HTTP client on `httpx` and `asyncio`: takes a list of URLs and runs the requests in parallel with a concurrency limit; has a timeout and retry with exponential backoff and jitter; handles per-URL errors without failing the whole batch and returns a result for each; collects timing stats (p50/p95, success and failure counts, retries); has at least 15 `pytest` unit tests that never touch the network (`httpx.MockTransport`); the code passes `ruff` and `mypy --strict` and is published on GitHub.

### Quiz: basic

#### 1

uk: Що відбувається, коли викликати функцію `async def fetch()` як `fetch()` без `await`?
en: What happens when you call an `async def fetch()` function as `fetch()` without `await`?

- [ ] uk: Функція виконується синхронно і блокує потік до завершення
  en: The function runs synchronously and blocks the thread until done
- [ ] uk: Функція одразу запускається у фоні як окрема task на поточному event loop
  en: The function starts right away in the background as a task on the current event loop
- [x] uk: Повертається coroutine object, а тіло функції не виконується взагалі
  en: A coroutine object is returned and the function body does not run at all
- [ ] uk: Python одразу піднімає `RuntimeError` у місці виклику через відсутній `await`
  en: Python immediately raises `RuntimeError` at the call site because of the missing `await`

why.uk: Виклик coroutine function лише створює coroutine. Вона почне виконуватися, коли її await-нуть або загорнуть у task; інакше буде попередження «was never awaited».
why.en: Calling a coroutine function only creates a coroutine. It runs when awaited or wrapped in a task; otherwise you get a "was never awaited" warning.

#### 2

uk: У coroutine хтось написав `time.sleep(2)` замість `await asyncio.sleep(2)`. Який наслідок?
en: Someone wrote `time.sleep(2)` instead of `await asyncio.sleep(2)` inside a coroutine. What is the consequence?

- [x] uk: Увесь event loop стоїть 2 секунди: жодна інша task у цьому потоці не просувається
  en: The whole event loop stalls for 2 seconds: no other task on that thread makes progress
- [ ] uk: Зупиняється лише поточна task на 2 секунди, інші tasks на loop працюють як звичайно
  en: Only the current task pauses for 2 seconds; the other tasks on the loop keep running as usual
- [ ] uk: asyncio розпізнає блокуючий виклик і автоматично переносить його в thread pool за замовчуванням
  en: asyncio detects the blocking call and automatically moves it to the default thread pool executor
- [ ] uk: Затримка ігнорується, бо coroutine не може спати синхронно, і `time.sleep` одразу повертає керування
  en: The delay is ignored, because a coroutine cannot sleep synchronously and `time.sleep` returns at once

why.uk: asyncio — це кооперативна багатозадачність в одному потоці. Перемикання між tasks відбувається лише на `await`, тож будь-який блокуючий виклик зупиняє всіх.
why.en: asyncio is cooperative multitasking on a single thread. Tasks switch only at `await`, so any blocking call stops everyone.

#### 3

uk: `asyncio.gather(a(), b(), c())` викликано без `return_exceptions`. Coroutine `a` піднімає виняток. Що з `b` і `c`?
en: `asyncio.gather(a(), b(), c())` is called without `return_exceptions`. Coroutine `a` raises. What happens to `b` and `c`?

- [ ] uk: Вони автоматично скасовуються, як у `TaskGroup`, і `gather` чекає на їх завершення
  en: They are cancelled automatically, as in a `TaskGroup`, and `gather` waits for them to finish
- [ ] uk: `gather` чекає на завершення всіх і повертає список, де на місці `a` стоїть виняток
  en: `gather` waits for all of them and returns a list with the exception in place of `a`
- [ ] uk: Event loop зупиняється через необроблений виняток, і всі три tasks втрачаються разом із результатами
  en: The event loop stops on the unhandled exception, and all three tasks are lost along with their results
- [x] uk: Виняток одразу йде до того, хто чекає на `gather`, а `b` і `c` працюють далі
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
- [ ] uk: Coroutines за замовчуванням обмежені однією task на ядро процесора, тож решта девʼять чекають у черзі
  en: Coroutines are capped at one task per CPU core by default, so the other nine wait in a queue
- [ ] uk: Треба було додати `asyncio.Semaphore`, бо без нього `gather` запускає coroutines строго одну за одною
  en: An `asyncio.Semaphore` was needed, because without it `gather` runs the coroutines one after another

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
- [ ] uk: Кожна coroutine у блоці отримає timeout 10 секунд, після якого її буде скасовано
  en: Each coroutine inside the block gets a 10-second timeout and is cancelled after it

why.uk: Semaphore тримає лічильник дозволів: `acquire` зменшує його і чекає, якщо він нульовий. Так обмежують навантаження на зовнішній API чи БД.
why.en: A semaphore keeps a permit counter: `acquire` decrements it and waits when it is zero. It is how you cap load on an external API or database.

#### 6

uk: У стандартній збірці CPython (з GIL) коли threads реально пришвидшують програму?
en: In the standard CPython build (with the GIL), when do threads actually speed a program up?

- [ ] uk: Для CPU-bound коду на чистому Python, якщо ядер більше, ніж потоків
  en: For CPU-bound pure-Python code, when there are more cores than threads
- [ ] uk: Ніколи, бо GIL дозволяє існувати лише одному потоку на весь процес
  en: Never, because the GIL allows only one thread to exist in the whole process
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

- [ ] uk: Ризику немає: event loop тримає сильне посилання на task до її завершення
  en: No risk: the event loop keeps a strong reference to each task until it ends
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

- [ ] uk: Нічого: перехоплення `BaseException` — безпечний спосіб залогувати будь-яку помилку, навіть `KeyboardInterrupt`
  en: Nothing: catching `BaseException` is a safe way to log any error, even `KeyboardInterrupt` and `SystemExit`
- [ ] uk: Лише форматування traceback у логах, бо `log()` виконується поза початковим frame
  en: Only the traceback formatting in the logs, because `log()` runs outside the original frame
- [x] uk: Cancellation: `CancelledError` проковтується, тож timeouts, `TaskGroup` і shutdown перестають працювати
  en: Cancellation: `CancelledError` is swallowed, so timeouts, `TaskGroup` and shutdown stop working
- [ ] uk: Event loop переходить у debug mode після першої проковтнутої помилки і сповільнює всі наступні tasks
  en: The event loop switches to debug mode on the first swallowed error and slows every later task down

why.uk: Скасування в asyncio — це виняток `CancelledError`, що прокидається в task. Після очищення його треба піднімати далі, інакше timeouts і структурована concurrency не працюють.
why.en: Cancellation in asyncio is a `CancelledError` thrown into the task. After cleanup it must be re-raised, otherwise timeouts and structured concurrency fail.

#### 3

uk: Async-сервіс має рахувати embeddings локальною моделлю, і це займає ~200 мс CPU на запит. Що обрати?
en: An async service must compute embeddings with a local model at ~200 ms of CPU per request. What do you choose?

- [x] uk: Окремий worker або process pool; `to_thread` допоможе, лише якщо native-код моделі відпускає GIL
  en: A separate worker or process pool; `to_thread` only helps if the model's native code releases the GIL
- [ ] uk: Викликати модель прямо в `async def`, бо event loop сам розподілить CPU-роботу між ядрами процесора
  en: Call the model directly in `async def`, since the event loop spreads CPU work across cores by itself
- [ ] uk: Обгорнути виклик в `asyncio.timeout`, щоб loop міг його перервати і він не блокував інші запити
  en: Wrap the call in `asyncio.timeout`, so the loop can interrupt it and it no longer blocks other requests
- [ ] uk: Збільшити ліміт semaphore, щоб більше запитів рахувалося одночасно
  en: Raise the semaphore limit so more requests compute at the same time

why.uk: CPU-робота в event loop блокує всі запити. Багато бібліотек (NumPy, PyTorch) відпускають GIL у native-операціях, тоді threads допомагають; інакше потрібні processes або окремий сервіс.
why.en: CPU work on the event loop blocks every request. Many libraries (NumPy, PyTorch) release the GIL in native ops, and then threads help; otherwise you need processes or a separate service.

#### 4

uk: Producer читає документи з диска швидко, consumers повільно надсилають їх у LLM API, і памʼять процесу росте. Що виправить проблему?
en: A producer reads documents from disk quickly, consumers slowly send them to an LLM API, and process memory keeps growing. What fixes it?

- [ ] uk: Замінити `asyncio.Queue` на звичайний `list`, бо він швидший і не має накладних витрат на блокування
  en: Replace `asyncio.Queue` with a plain `list`, because it is faster and has no locking overhead
- [ ] uk: Запускати `gc.collect()` після кожного документа
  en: Call `gc.collect()` after every document
- [ ] uk: Створювати окрему task на кожен документ одразу після читання, щоб жоден не чекав у черзі
  en: Create a separate task for every document right after reading it, so none of them waits in a queue
- [x] uk: `asyncio.Queue(maxsize=N)`, щоб `await queue.put()` чекав, доки consumers звільнять місце
  en: `asyncio.Queue(maxsize=N)`, so `await queue.put()` waits until consumers free up space

why.uk: Обмежена черга створює backpressure: швидкий producer автоматично сповільнюється до темпу consumers, і памʼять лишається обмеженою.
why.en: A bounded queue creates backpressure: the fast producer is slowed down to the consumers' pace, and memory stays bounded.

#### 5

uk: Команда хоче пришвидшити CPU-bound обробку threads на free-threaded збірці CPython 3.14 (`python3.14t`). Що треба врахувати?
en: A team wants to speed up CPU-bound processing with threads on the free-threaded CPython 3.14 build (`python3.14t`). What must they take into account?

- [ ] uk: Free-threaded збірка — стандартна з 3.14, тож достатньо оновити Python, і код стане паралельним
  en: The free-threaded build is the default since 3.14, so upgrading Python makes the code parallel
- [x] uk: Threads справді йдуть паралельно, але C-розширення без підтримки знову вмикають GIL
  en: Threads really run in parallel, but C extensions without support turn the GIL back on
- [ ] uk: Без GIL `asyncio` більше не потрібен, бо threads стають такими ж дешевими, як coroutines
  en: Without the GIL `asyncio` is no longer needed, since threads become as cheap as coroutines
- [ ] uk: Паралельними стають лише процеси `multiprocessing`, а threads і далі виконуються по черзі
  en: Only `multiprocessing` processes become parallel; threads still take turns as before

why.uk: Free-threaded збірка офіційно підтримується з 3.14, але не є стандартною. Threads виконують Python-код на кількох ядрах, проте імпорт extension, не позначеного як сумісне, знову вмикає GIL з попередженням. Однопотоковий код трохи повільніший, а спільний стан потребує явних locks.
why.en: The free-threaded build is officially supported since 3.14 but is not the default. Threads run Python code on several cores, yet importing an extension not marked as compatible turns the GIL back on with a warning. Single-threaded code is somewhat slower, and shared state needs explicit locks.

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
- uk: Запускати unit tests з вимкненою мережею (`pytest-socket`, `--disable-socket`), а HTTP-клієнт тестувати через `httpx.MockTransport`, щоб набір не залежав від зовнішніх сервісів.
  en: Run unit tests with networking disabled (`pytest-socket`, `--disable-socket`) and test the HTTP client through `httpx.MockTransport`, so the suite does not depend on external services.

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

- [x] uk: Обʼєкт створюється раз на весь запуск, тож тести впливають один на одного і залежать від порядку
  en: The object is created once per run, so tests affect each other and depend on execution order
- [ ] uk: pytest заморожує значення fixture зі scope `session` і піднімає помилку при першій зміні
  en: pytest freezes session-scoped fixture values and raises an error on the first modification
- [ ] uk: Кожен тест отримує власну глибоку копію повернутого обʼєкта, тож проблеми немає
  en: Each test gets its own deep copy of the returned object, so there is no problem
- [ ] uk: Fixture зі scope `session` видима лише тестам того ж файлу, тож інші модулі отримують власну нову копію
  en: A `session`-scoped fixture is visible only to tests in the same file, so other modules get a fresh copy

why.uk: Ширший scope пришвидшує тести, але робить стан спільним. Для змінюваних даних використовуйте `function` scope або повертайте незмінні обʼєкти.
why.en: A wider scope makes tests faster but shares state. For mutable data use `function` scope or return immutable objects.

#### 4

uk: Чим `@pytest.mark.parametrize` кращий за цикл `for` з `assert` усередині одного тесту?
en: Why is `@pytest.mark.parametrize` better than a `for` loop with `assert` inside one test?

- [ ] uk: Він запускає випадки паралельно в окремих processes, тож увесь набір проходить швидше
  en: It runs the cases in parallel in separate processes, so the suite finishes faster
- [x] uk: Кожен випадок — окремий тест з власним id, тож одна помилка не ховає решту
  en: Each case is a separate test with its own id, so one failure does not hide the others
- [ ] uk: Він автоматично генерує граничні випадки з type hints
  en: It automatically generates edge cases from type hints
- [ ] uk: Він виконує кожен випадок двічі й порівнює результати, щоб виявити flaky tests
  en: It runs each case twice and compares the results to detect flaky tests

why.uk: У циклі перший невдалий `assert` зупиняє тест, і про інші випадки ви не дізнаєтеся. Parametrize дає окремий результат на кожен набір даних.
why.en: In a loop the first failing `assert` stops the test and you learn nothing about the other cases. Parametrize reports a separate result for every input set.

#### 5

uk: Тест використовує `Mock()` без `spec`, а код викликає `client.sned()` з опечаткою. Що станеться?
en: A test uses `Mock()` without `spec`, and the code calls `client.sned()` with a typo. What happens?

- [ ] uk: Тест впаде з `AttributeError`, бо в моку немає методу `sned`, який можна викликати
  en: The test fails with `AttributeError`, because the mock has no `sned` method to call
- [ ] uk: pytest видасть попередження про невідомий атрибут і позначить тест проваленим на етапі teardown
  en: pytest emits a warning about an unknown attribute and marks the test as failed at teardown
- [x] uk: Тест пройде: `Mock` створює будь-який атрибут при зверненні, тож опечатка непомітна
  en: The test passes: `Mock` creates any attribute on access, so the typo goes unnoticed
- [ ] uk: Mock знаходить найближчу існуючу назву методу і автоматично перенаправляє виклик на `send`
  en: The mock finds the closest existing method name and automatically redirects the call to `send`

why.uk: `Mock` без специфікації приймає будь-які атрибути та аргументи. `spec`, `autospec=True` або `create_autospec` змушують мок повторювати справжній інтерфейс.
why.en: A `Mock` without a spec accepts any attribute and arguments. `spec`, `autospec=True` or `create_autospec` make the mock follow the real interface.

#### 6

uk: Coverage показує 100%. Що це гарантує?
en: Coverage shows 100%. What does that guarantee?

- [ ] uk: Що в бізнес-логіці немає помилок, адже кожна гілка коду виконалася хоча б один раз
  en: That the business logic has no bugs, since every branch was executed at least once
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

- [ ] uk: Моки сесії в підсумку працюють повільніше за справжню БД у контейнері, бо кожен результат запиту будують вручну
  en: Session mocks end up slower than a real database in a container, because every query result is built by hand
- [x] uk: Тести не ловлять помилки SQL, constraints і транзакційну поведінку — саме те, де зазвичай ламається репозиторій
  en: The tests miss SQL errors, constraints and transaction behaviour, exactly where repositories usually break
- [ ] uk: SQLAlchemy технічно не дозволяє мокати сесію
  en: SQLAlchemy technically does not allow mocking the session
- [ ] uk: Моки сесії вимагають fixtures зі `scope="session"`, що робить тести залежними один від одного
  en: Session mocks require fixtures with `scope="session"`, which makes the tests depend on each other

why.uk: Репозиторій — це код, що розмовляє з БД, і мок перевіряє лише те, що ви викликали певні методи. Справжній PostgreSQL у контейнері коштує кілька секунд старту, зате тестує реальну поведінку.
why.en: A repository is code that talks to the database, and a mock only checks that you called certain methods. A real PostgreSQL in a container costs a few seconds of startup but tests the real behaviour.

#### 2

uk: Ізоляція тестів зроблена так: кожен тест у транзакції, наприкінці rollback. Коли цей підхід ламається?
en: Test isolation works by wrapping each test in a transaction and rolling back at the end. When does this approach break?

- [ ] uk: Коли тести запускаються в алфавітному порядку, і наступний тест бачить рядки, які попередній не відкотив
  en: When tests run in alphabetical order, so a later test reads rows an earlier one never rolled back
- [ ] uk: Коли таблиці мають більше ніж один індекс, бо зміни індексів не відкочуються разом із рядками
  en: When tables have more than one index, because index changes are not rolled back together with the rows
- [x] uk: Коли код під тестом сам робить commit або йде через інше зʼєднання, як-от фонова task
  en: When the code under test commits on its own or uses another connection, e.g. a background task
- [ ] uk: Коли в тесті більше одного `assert`, бо кожна перевірка відкриває власний savepoint
  en: When a test has more than one `assert`, since each assertion opens its own savepoint

why.uk: Rollback покриває лише одну транзакцію на одному зʼєднанні. Інше зʼєднання не бачить незакомічених даних, а власний commit коду вимагає savepoints або очищення таблиць.
why.en: The rollback covers a single transaction on a single connection. Another connection cannot see uncommitted data, and code that commits needs savepoints or table cleanup.

#### 3

uk: Тест async-коду іноді падає в CI: він робить `await asyncio.sleep(0.1)` і чекає, що фонова task уже завершилася. Як виправити правильно?
en: An async test sometimes fails in CI: it does `await asyncio.sleep(0.1)` and expects a background task to be done. What is the proper fix?

- [ ] uk: Збільшити паузу до 1 секунди, щоб навіть повільна CI-машина встигла завершити фонову task
  en: Increase the sleep to 1 second, which gives even a slow CI machine time for the task to finish
- [ ] uk: Позначити тест як flaky і перезапускати до трьох разів, бо падіння в CI спричиняє саме середовище
  en: Mark the test flaky and rerun it up to three times, since the failures come from the CI environment
- [ ] uk: Запускати цей тест лише локально
  en: Run this test only locally
- [x] uk: Чекати на явний сигнал (await саму task, `asyncio.Event` або елемент у черзі) замість паузи
  en: Wait for an explicit signal (await the task, an `asyncio.Event` or a queue item) instead of sleeping

why.uk: Пауза — це ставка на швидкість середовища, а CI-машини повільніші й нестабільні. Синхронізація через події робить тест детермінованим і швидшим.
why.en: A sleep is a bet on the environment's speed, and CI machines are slower and noisier. Synchronizing on events makes the test deterministic and faster.

#### 4

uk: Як розумно тестувати код, що викликає LLM API?
en: What is a sensible way to test code that calls an LLM API?

- [x] uk: Unit tests на фейкових чи записаних відповідях у кожному CI, а невеликий набір перевірок зі справжнім API — окремо й рідше
  en: Unit tests on fake or recorded responses in every CI run, plus a small set of real-API checks run separately and less often
- [ ] uk: Лише справжні виклики API в кожному CI, бо моки ніколи не відображають реальну поведінку моделі
  en: Only real API calls in every CI run, because mocks never reflect how the model actually behaves
- [ ] uk: Не тестувати взагалі, бо відповіді моделі недетерміновані
  en: Do not test at all, because model responses are non-deterministic
- [ ] uk: Ставити `temperature=0`, що робить модель повністю детермінованою, і порівнювати відповідь з еталоном посимвольно в кожному CI
  en: Set `temperature=0`, which makes the model fully deterministic, and compare the response character by character with a golden answer

why.uk: Логіка навколо моделі (промпти, парсинг, обробка помилок) детермінована й тестується дешево. Поведінку самої моделі перевіряють evals; навіть `temperature=0` не гарантує однакового тексту.
why.en: The logic around the model (prompts, parsing, error handling) is deterministic and cheap to test. The model's behaviour is checked with evals; even `temperature=0` does not guarantee identical text.

#### 5

uk: Unit tests HTTP-клієнта ходять у sandbox платіжного провайдера: набір повільний і періодично червоний через збої sandbox. Що найкраще?
en: The HTTP client's unit tests call a payment provider's sandbox: the suite is slow and periodically red because of sandbox outages. What is best?

- [ ] uk: Додати `pytest-rerunfailures` з трьома повторами, щоб нестабільні тести не блокували merge
  en: Add `pytest-rerunfailures` with three reruns so the flaky tests stop blocking merges
- [x] uk: Мокати транспорт в unit tests, а sandbox винести в окремі contract tests за розкладом
  en: Mock the transport in unit tests and move the sandbox to separate scheduled contract tests
- [ ] uk: Прибрати тести клієнта зовсім, бо інтеграцію однаково перевіряє QA на staging
  en: Remove the client tests altogether, since QA checks the integration on staging anyway
- [ ] uk: Один раз записати відповіді sandbox і більше ніколи їх не оновлювати, щоб тести були стабільні
  en: Record the sandbox responses once and never refresh them, so that the tests stay stable

why.uk: Unit tests мають бути швидкими й детермінованими, тому зовнішній API підмінюють на рівні транспорту. Реальну сумісність з API перевіряє невеликий окремий набір contract tests, падіння якого сигналізує про зміну API, а не блокує кожен PR. Записані відповіді треба періодично оновлювати.
why.en: Unit tests must be fast and deterministic, so the external API is replaced at the transport level. Real compatibility is checked by a small separate contract suite whose failure signals an API change instead of blocking every PR. Recorded responses need periodic refreshing.

## Skill: backend-api

uk: FastAPI та Pydantic
en: FastAPI and Pydantic
requires: async-python

### Description

uk: FastAPI і Pydantic v2: routing, dependency injection, валідація, middleware, обробка помилок, background tasks, lifespan, автентифікація, логування, конфігурація і OpenAPI. Майже кожна AI-фіча доходить до користувача через API, а Pydantic ще й валідує structured output від LLM. Для довгих LLM-задач — черги фонових задач (arq або Celery, аналог Sidekiq) з retries та idempotency, а для багатокрокових процесів, що мають пережити збій, — durable workflows у Temporal.
en: FastAPI and Pydantic v2: routing, dependency injection, validation, middleware, error handling, background tasks, lifespan, authentication, logging, configuration and OpenAPI. Nearly every AI feature reaches users through an API, and Pydantic also validates structured output from LLMs. For long LLM jobs, background job queues (arq or Celery, the Sidekiq counterparts) with retries and idempotency, and for multi-step processes that must survive a crash, durable workflows in Temporal.

### Sources

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [FastAPI: Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/)
- [FastAPI: Concurrency and async / await](https://fastapi.tiangolo.com/async/)
- [Pydantic: Models](https://docs.pydantic.dev/latest/concepts/models/)
- [Pydantic: Validators](https://docs.pydantic.dev/latest/concepts/validators/)
- [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/)
- [FastAPI: OAuth2 with Password (and hashing), Bearer with JWT tokens](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)
- [FastAPI Advanced User Guide](https://fastapi.tiangolo.com/advanced/)
- [arq documentation](https://arq-docs.helpmanual.io/)
- [Celery: First steps](https://docs.celeryq.dev/en/stable/getting-started/first-steps-with-celery.html)
- [Temporal: Python SDK](https://docs.temporal.io/develop/python)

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
- uk: Реалізувати реєстрацію і вхід з хешуванням паролів та OAuth2 password flow з JWT і захистити endpoints документів залежністю `get_current_user`.
  en: Implement sign-up and login with password hashing and the OAuth2 password flow with JWT, and protect the document endpoints with a `get_current_user` dependency.
- uk: Додати HTTP middleware, що присвоює кожному запиту `X-Request-ID` і пише структурований лог з методом, шляхом, статусом і тривалістю.
  en: Add an HTTP middleware that assigns every request an `X-Request-ID` and writes a structured log line with method, path, status and duration.
- uk: Перенести обробку після завантаження з `BackgroundTasks` у воркер arq (або Celery) з Redis: retries з backoff, idempotency key, endpoint статусу задачі; показати, що після перезапуску API-процесу задача не губиться.
  en: Move post-upload processing from `BackgroundTasks` into an arq (or Celery) worker with Redis: retries with backoff, an idempotency key and a job status endpoint; show that the job is not lost when the API process restarts.
- uk: Реалізувати обробку документа як Temporal workflow з activities `parse`, `embed` і `summarize`, вбити воркер посеред виконання і показати, що після перезапуску workflow продовжується з незавершеної activity, а не з початку.
  en: Implement document processing as a Temporal workflow with `parse`, `embed` and `summarize` activities, kill the worker mid-run and show that after a restart the workflow continues from the unfinished activity, not from the start.

### Project

uk: Document Management API на FastAPI: реєстрація й авторизація користувачів, завантаження документів, метадані в PostgreSQL з міграціями, CRUD з перевіркою власника, фонова обробка після завантаження. Зрозуміла структура модулів (routers, services, repositories), повна OpenAPI-документація, єдиний формат помилок без витоку внутрішніх деталей, структуровані логи з request id, конфігурація через змінні середовища. Проєкт запускається однією командою через Docker Compose, а unit та integration tests (з `dependency_overrides`) проходять без зовнішніх сервісів.
en: A Document Management API on FastAPI: user sign-up and auth, document upload, metadata in PostgreSQL with migrations, CRUD with an ownership check, and background processing after upload. A clear module structure (routers, services, repositories), complete OpenAPI docs, a single error format that leaks no internals, structured logs with a request id, and configuration through environment variables. The project starts with one command via Docker Compose, and the unit and integration tests (with `dependency_overrides`) pass without external services.

### Quiz: basic

#### 1

uk: Endpoint викликає синхронну бібліотеку (наприклад, `requests`). Як його оголосити у FastAPI?
en: An endpoint calls a synchronous library (for example `requests`). How should it be declared in FastAPI?

- [ ] uk: `async def`, бо FastAPI сам зробить будь-який блокуючий виклик асинхронним
  en: `async def`, because FastAPI detects the blocking call and makes it async itself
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
- [ ] uk: Обробник отримує `None` замість моделі і має сам перевірити це та повернути помилку
  en: The handler receives `None` instead of the model and must check for it and return an error itself
- [ ] uk: FastAPI повертає 500, бо виняток валідації не оброблено
  en: FastAPI returns 500 because the validation exception is unhandled
- [ ] uk: Невалідні поля відкидаються, а решта передається в обробник
  en: Invalid fields are dropped and the rest is passed to the handler

why.uk: Валідація відбувається до виклику обробника. `RequestValidationError` перетворюється на 422 з деталями, і формат можна змінити власним exception handler.
why.en: Validation happens before the handler is called. A `RequestValidationError` becomes a 422 with details, and you can change the format with a custom exception handler.

#### 3

uk: Обробник повертає ORM-обʼєкт користувача з полем `password_hash`, а в декораторі вказано `response_model=UserRead` без цього поля. Що отримає клієнт?
en: A handler returns a user ORM object that has a `password_hash` field, and the decorator sets `response_model=UserRead` without that field. What does the client get?

- [ ] uk: Усі поля ORM-обʼєкта, включно з `password_hash`, бо `response_model` лише додає документацію
  en: All fields of the ORM object, including `password_hash`, since `response_model` only adds docs
- [ ] uk: Помилку 500, бо повернутий обʼєкт має поле, якого немає в response model
  en: A 500 error, because the returned object has a field the response model does not declare
- [ ] uk: Порожній обʼєкт, бо ORM-обʼєкти не серіалізуються в JSON без власного encoder
  en: An empty object, because ORM objects cannot be serialized to JSON without a custom encoder
- [x] uk: Лише поля `UserRead`: FastAPI фільтрує відповідь за `response_model`
  en: Only the `UserRead` fields: FastAPI filters the response by `response_model`

why.uk: `response_model` валідує й обрізає вихідні дані, тому це основний захист від випадкового витоку полів. Для ORM-обʼєктів у схемі потрібен `from_attributes=True`.
why.en: `response_model` validates and trims the output, which is the main guard against leaking fields by accident. ORM objects need `from_attributes=True` on the schema.

#### 4

uk: Поле Pydantic-моделі має тип `int`, а клієнт надіслав `"42"` (рядок). Що буде в стандартному режимі?
en: A Pydantic model field is typed `int` and the client sends `"42"` (a string). What happens in the default mode?

- [ ] uk: Помилка валідації 422, бо рядок не збігається з типом `int`
  en: A 422 validation error, because a string does not match `int`
- [x] uk: Значення стане `42`: у lax mode Pydantic перетворює сумісні значення
  en: The value becomes `42`: in lax mode Pydantic coerces compatible values
- [ ] uk: Поле лишиться рядком `"42"`, бо Pydantic не перевіряє анотації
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
- [ ] uk: Задачі виконуються в окремому кластері воркерів, який FastAPI запускає й обслуговує поруч із застосунком
  en: Tasks run on a separate cluster of workers that FastAPI starts and manages next to the app process
- [x] uk: Задача виконується в тому ж процесі після відправки відповіді і зникне, якщо процес упаде
  en: The task runs in the same process after the response is sent and is lost if the process dies
- [ ] uk: Задачі виконуються до відправки відповіді, тому кожна з них напряму додає latency, яку бачить клієнт
  en: Tasks run before the response is sent, so each one adds directly to the latency the client sees

why.uk: `BackgroundTasks` зручні для дрібної роботи на кшталт листа чи логу. Для важкої або важливої обробки потрібна справжня черга з retry і окремими воркерами.
why.en: `BackgroundTasks` suit small jobs like sending an email or writing a log. Heavy or important processing needs a real queue with retries and separate workers.

#### 6

uk: Навіщо залежність `get_session` пишуть з `yield`, а не з `return`?
en: Why is a `get_session` dependency written with `yield` rather than `return`?

- [ ] uk: Щоб FastAPI кешував сесію і перевикористовував її між запитами одного клієнта
  en: So FastAPI caches the session and reuses it across requests from the same client
- [ ] uk: Бо залежності з `return` не можуть бути async
  en: Because dependencies with `return` cannot be async
- [ ] uk: Щоб сесія створювалася один раз під час старту застосунку і була спільною для всіх обробників
  en: So the session is created once at application startup and shared by all request handlers
- [x] uk: Щоб після обробки запиту гарантовано виконати очищення, наприклад закрити сесію
  en: So cleanup, such as closing the session, is guaranteed after the request is handled

why.uk: Код до `yield` — setup, код після — teardown, як у context manager. Так кожен запит отримує свою сесію, і вона закривається навіть після помилки.
why.en: Code before `yield` is setup and code after it is teardown, like a context manager. Each request gets its own session, and it is closed even after an error.

#### 7

uk: Для кожного запиту треба згенерувати request id, заміряти тривалість і записати їх у лог, включно з 404 і помилками валідації. Де це зробити у FastAPI?
en: Every request needs a request id and a duration written to the log, including 404s and validation errors. Where should this go in FastAPI?

- [x] uk: В HTTP middleware, яке обгортає кожен запит ще до вибору route
  en: In an HTTP middleware that wraps every request before routing
- [ ] uk: У залежності, доданій через `Depends` до кожного endpoint окремо
  en: In a dependency added with `Depends` to each endpoint separately
- [ ] uk: В `exception_handler`, бо він викликається для кожної відповіді
  en: In an `exception_handler`, since it runs for every response
- [ ] uk: У `lifespan`, бо він виконується навколо кожного запиту
  en: In `lifespan`, because it runs around each incoming request

why.uk: Middleware бачить кожен запит і відповідь, навіть ті, що не дійшли до route (404) або впали на валідації. Залежності виконуються лише для знайденого route, `exception_handler` — лише для винятків, а `lifespan` — один раз на старті й зупинці застосунку.
why.en: A middleware sees every request and response, including those that never reach a route (404) or fail validation. Dependencies run only for a matched route, an `exception_handler` only for exceptions, and `lifespan` once at application startup and shutdown.

### Quiz: advanced

#### 1

uk: Після завантаження документа треба витягти текст, порізати його і порахувати embeddings, що займає до кількох хвилин. Де це робити?
en: After a document upload you must extract text, chunk it and compute embeddings, which takes up to a few minutes. Where should this run?

- [ ] uk: У `BackgroundTasks`, бо вони виконуються вже після відповіді й не блокують ні клієнта, ні інші запити
  en: In `BackgroundTasks`, because they run after the response and do not block the client or other requests
- [ ] uk: Прямо в обробнику, а клієнту поставити timeout 5 хвилин
  en: Directly in the handler, with a 5-minute client timeout
- [x] uk: У черзі з окремими воркерами: стійкість до падінь, retry, статус задачі й незалежне масштабування
  en: In a queue with separate workers: crash resilience, retries, job status and independent scaling
- [ ] uk: В `asyncio.create_task`, бо це найпростіший спосіб паралелізму, що не потребує додаткової інфраструктури
  en: In `asyncio.create_task`, because it is the simplest form of parallelism and needs no extra infrastructure

why.uk: Довга робота в API-процесі конкурує із запитами за CPU і губиться при деплої чи падінні. Черга розділяє навантаження й дає retry та видимий статус.
why.en: Long work in the API process competes with requests for CPU and is lost on deploy or crash. A queue separates the load and gives retries and visible status.

#### 2

uk: Чому не варто використовувати одну модель і для таблиці БД, і для API-відповіді?
en: Why not use one model both for the database table and for the API response?

- [ ] uk: FastAPI технічно не вміє серіалізувати ORM-моделі, тож кожна відповідь з такою моделлю падала б з помилкою 500
  en: FastAPI technically cannot serialize ORM models, so every response built from one would fail with a 500 error
- [x] uk: Контракт API привʼязується до схеми БД: внутрішні поля витікають, а зміна таблиці ламає клієнтів
  en: The API contract becomes tied to the DB schema: internal fields leak and a table change breaks clients
- [ ] uk: Одна спільна модель працює повільніше за дві окремі, бо на кожному запиті валідуються і поля таблиці, і поля API
  en: A single model is slower than two separate ones, because each request validates both the table and the API fields
- [ ] uk: Pydantic і SQLAlchemy конфліктують, коли описують ті самі поля, і падають ще під час імпорту моделей
  en: Pydantic and SQLAlchemy conflict when they describe the same fields and fail as soon as the models are imported

why.uk: Окремі схеми коштують трохи дублювання, але дозволяють змінювати БД і API незалежно та явно контролювати, що бачить клієнт.
why.en: Separate schemas cost some duplication, but they let the database and the API evolve independently and control exactly what clients see.

#### 3

uk: Rate limiter і кеш зроблені як `dict` у памʼяті процесу. Сервіс запустили з 4 воркерами Uvicorn. Що станеться?
en: A rate limiter and a cache are implemented as an in-process `dict`. The service runs with 4 Uvicorn workers. What happens?

- [ ] uk: Воркери автоматично синхронізують `dict` через shared memory, тож ліміти лишаються глобальними
  en: The workers sync the `dict` automatically through shared memory, so the limits stay global
- [ ] uk: Нічого: воркери Uvicorn — це потоки в одному процесі, тож усі вони ділять той самий `dict` у памʼяті
  en: Nothing: Uvicorn workers are threads inside one process, so they all share the same `dict` in memory
- [ ] uk: Uvicorn відмовиться стартувати з глобальним станом
  en: Uvicorn refuses to start with global state
- [x] uk: Кожен процес має свою копію, тож ліміт фактично множиться на 4, а кеш розбігається
  en: Each process has its own copy, so the limit is effectively multiplied by 4 and caches diverge

why.uk: Воркери — окремі processes без спільної памʼяті. Стан, що має бути спільним (ліміти, сесії, кеш), виносять у Redis або БД.
why.en: Workers are separate processes with no shared memory. State that must be shared (limits, sessions, cache) goes to Redis or the database.

#### 4

uk: Як краще влаштувати обробку помилок у сервісі з бізнес-логікою поза HTTP-шаром?
en: What is a good way to handle errors in a service whose business logic lives outside the HTTP layer?

- [ ] uk: Піднімати `HTTPException` прямо в бізнес-логіці, щоб статус-коди були поруч із правилом і не дублювалися
  en: Raise `HTTPException` directly in the business logic, so status codes sit next to the rule they enforce and are not duplicated
- [ ] uk: Перехоплювати всі винятки в кожному обробнику і повертати 200 з полем `error`, щоб клієнт мав один формат відповіді
  en: Catch all exceptions in every handler and return 200 with an `error` field, so clients have one response format to parse
- [x] uk: Логіка піднімає доменні винятки, handlers мапують їх на HTTP, а невідомі дають 500 без деталей і з request id у логах
  en: Logic raises domain exceptions, handlers map them to HTTP codes, and unknown errors return a bare 500 with a request id logged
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

- [x] uk: Кожен індекс сповільнює запис і займає місце, а planner може його й не використати
  en: Every index slows writes and takes space, and the planner may not even use it
- [ ] uk: PostgreSQL дозволяє лише один індекс на таблицю, тож другий `CREATE INDEX` замінює перший
  en: PostgreSQL allows only one index per table, so a second `CREATE INDEX` replaces the first
- [ ] uk: Індекси вимикають MVCC для таблиці, тож конкурентні транзакції починають блокувати одна одну на читанні
  en: Indexes disable MVCC for the table, so concurrent transactions start blocking each other on reads
- [ ] uk: Індекси працюють лише для колонок типу `integer`, тож на текстових колонках вони будуються, але не використовуються
  en: Indexes work only for `integer` columns, so on text columns they are built but never used

why.uk: Індекс — це окрема структура, яку треба оновлювати при кожному записі. Додавайте його під реальні запити й перевіряйте через `EXPLAIN`.
why.en: An index is a separate structure updated on every write. Add one for real queries and confirm with `EXPLAIN`.

#### 3

uk: Що означає рівень ізоляції Read Committed у PostgreSQL?
en: What does the Read Committed isolation level mean in PostgreSQL?

- [ ] uk: Транзакція бачить незакомічені зміни інших транзакцій
  en: A transaction sees uncommitted changes from other transactions
- [ ] uk: Транзакція бачить один знімок, зроблений на її початку, тож повторні читання дають ті самі рядки
  en: A transaction sees one snapshot taken at its start, so repeated reads always return the same rows
- [x] uk: Кожен запит бачить закомічене до свого початку, тож два запити однієї транзакції можуть побачити різне
  en: Each statement sees data committed before it began, so two statements in one transaction may differ
- [ ] uk: Транзакції виконуються строго по черзі, тож конкурентні записи просто чекають у черзі
  en: Transactions run strictly one after another, so concurrent writers simply wait in a queue

why.uk: У Read Committed знімок береться для кожного запиту. Єдиний знімок на всю транзакцію дає Repeatable Read, а повну послідовність — Serializable.
why.en: In Read Committed a snapshot is taken per statement. One snapshot for the whole transaction is Repeatable Read, and full serial order is Serializable.

#### 4

uk: Чим `JSONB` відрізняється від `JSON` у PostgreSQL?
en: How does `JSONB` differ from `JSON` in PostgreSQL?

- [ ] uk: `JSONB` зберігає текст як є, включно з пробілами й порядком ключів, і парсить його ліниво заново при кожному читанні
  en: `JSONB` stores the text as is, including whitespace and key order, and is parsed lazily on every read
- [x] uk: `JSONB` зберігається розібраним у бінарному вигляді, підтримує GIN-індекси, але губить порядок ключів і дублікати
  en: `JSONB` is stored parsed in binary and supports GIN indexes, but drops key order and duplicate keys
- [ ] uk: `JSONB` дозволяє лише плоскі обʼєкти без вкладених масивів, і саме це робить можливими GIN-індекси на ньому
  en: `JSONB` allows only flat objects without nested arrays, which is what makes GIN indexing on it possible
- [ ] uk: Різниці немає, `JSONB` — застарілий синонім `JSON`
  en: There is no difference; `JSONB` is a legacy alias for `JSON`

why.uk: `JSON` зберігає вхідний текст і парсить його при кожному доступі. `JSONB` парсить один раз при записі, тому запити швидші й можливе індексування.
why.en: `JSON` stores the input text and reparses it on every access. `JSONB` parses once on write, so queries are faster and indexing is possible.

#### 5

uk: В async SQLAlchemy після запиту документів звернення до `doc.owner` падає з помилкою. Чому?
en: In async SQLAlchemy, accessing `doc.owner` after loading documents raises an error. Why?

- [ ] uk: Async SQLAlchemy узагалі не підтримує relationships, лише прості колонки й ручні join
  en: Async SQLAlchemy does not support relationships at all, only plain columns and manual joins
- [ ] uk: Сесію треба створювати з `autocommit=True`, інакше повʼязані обʼєкти взагалі не завантажуються з бази
  en: The session must be created with `autocommit=True`, otherwise related objects are never loaded
- [ ] uk: `doc.owner` стає доступним лише після `session.commit()`, коли повʼязані рядки записано в базу даних
  en: `doc.owner` is available only after `session.commit()` has flushed the related rows to the database
- [x] uk: Lazy loading робить неявний I/O при доступі до атрибута, а під asyncio це неможливо без `await`
  en: Lazy loading does implicit I/O on attribute access, which asyncio cannot do without `await`

why.uk: В async-режимі звʼязки завантажують заздалегідь (`selectinload`, `joinedload`) або явно через `awaitable_attrs`. Це ще й прибирає проблему N+1.
why.en: In async mode relationships are loaded up front (`selectinload`, `joinedload`) or explicitly through `awaitable_attrs`. This also removes the N+1 problem.

#### 6

uk: Ви перейменували колонку в моделі і запустили `alembic revision --autogenerate`. Що, найімовірніше, буде в міграції?
en: You renamed a column in the model and ran `alembic revision --autogenerate`. What will the migration most likely contain?

- [ ] uk: `op.alter_column` з `new_column_name`, що перейменовує колонку на місці і зберігає дані
  en: `op.alter_column` with `new_column_name`, renaming the column in place and keeping the data
- [x] uk: Видалення старої колонки й додавання нової, тобто втрата даних, якщо не виправити вручну
  en: A drop of the old column and an add of the new one, losing data unless fixed by hand
- [ ] uk: Порожня міграція, бо перейменування не змінює схему
  en: An empty migration, because a rename does not change the schema
- [ ] uk: Помилка: autogenerate відмовляється працювати, коли колонку змінено, і вимагає ручну міграцію
  en: An error: autogenerate refuses to run when a column has changed and asks for a manual migration

why.uk: Autogenerate порівнює схеми і не знає ваших намірів, тож перейменування бачить як drop + add. Згенеровані міграції завжди треба переглядати.
why.en: Autogenerate compares schemas and cannot know your intent, so it sees a rename as drop + add. Always review generated migrations.

### Quiz: advanced

#### 1

uk: Код читає лічильник кредитів, у Python віднімає 1 і записує `UPDATE ... SET credits = :new`. Під навантаженням кредити «зникають» неправильно. Що відбувається і як виправити?
en: Code reads a credit counter, subtracts 1 in Python and writes `UPDATE ... SET credits = :new`. Under load the credits drift. What is happening and how do you fix it?

- [ ] uk: Read Committed ховає конкурентні записи; треба Read Uncommitted, щоб транзакція бачила останнє значення
  en: Read Committed hides concurrent writes; switch to Read Uncommitted to see the latest value
- [ ] uk: Проблема в пулі зʼєднань; треба виставити `pool_size=1`
  en: The connection pool is the problem; set `pool_size=1`
- [ ] uk: Треба додати індекс на `credits`, щоб рядок блокувався під час читання і запис став атомарним
  en: Add an index on `credits`, so the row is locked during the read and the write becomes atomic
- [x] uk: Lost update: потрібен атомарний `SET credits = credits - 1`, `SELECT ... FOR UPDATE` або optimistic locking
  en: Lost update: use an atomic `SET credits = credits - 1`, `SELECT ... FOR UPDATE` or optimistic locking

why.uk: Дві транзакції читають одне значення і обидві записують своє, тож одне оновлення губиться. Атомарний вираз чи блокування рядка серіалізують зміни.
why.en: Two transactions read the same value and both write their own result, so one update is lost. An atomic expression or a row lock serializes the changes.

#### 2

uk: Треба додати індекс до великої таблиці, у яку постійно пишуть. Що врахувати?
en: You need to add an index to a large table under constant writes. What should you consider?

- [ ] uk: Звичайний `CREATE INDEX` у сучасному PostgreSQL не блокує записи, тож його достатньо за наявності primary key
  en: A plain `CREATE INDEX` does not block writes in modern PostgreSQL, so it is enough if the table has a primary key
- [x] uk: `CREATE INDEX CONCURRENTLY` не блокує записи, але не працює в блоці транзакції, і міграція має це врахувати
  en: `CREATE INDEX CONCURRENTLY` does not block writes but cannot run in a transaction, so the migration must handle that
- [ ] uk: Індекс можна додати лише після зупинки всіх застосунків
  en: An index can only be added after stopping all applications
- [ ] uk: Краще створити копію таблиці з індексом і перейменувати її, бо копіювання ніколи не блокує оригінал
  en: It is better to create an indexed copy of the table, then rename it, since copying never blocks the original

why.uk: Звичайний `CREATE INDEX` блокує записи на весь час побудови. `CONCURRENTLY` працює довше й може залишити невалідний індекс при збої, але не зупиняє продакшн.
why.en: A plain `CREATE INDEX` blocks writes for the whole build. `CONCURRENTLY` takes longer and can leave an invalid index on failure, but does not stop production.

#### 3

uk: Коли поле краще винести з `JSONB` в окрему колонку?
en: When should a field move out of `JSONB` into its own column?

- [x] uk: Коли за ним часто фільтрують, сортують чи джойнять або потрібні constraints і foreign keys
  en: When it is often filtered, sorted or joined on, or needs constraints and foreign keys
- [ ] uk: Ніколи: JSONB з GIN-індексом завжди не гірший за колонки і до того ж лишає схему гнучкою
  en: Never: JSONB with a GIN index is always as fast as columns and also keeps the schema flexible
- [ ] uk: Лише тоді, коли JSON-документ більший за 1 КБ
  en: Only when the JSON document is larger than 1 KB
- [ ] uk: Коли поле є в кожному документі, незалежно від того, як і наскільки часто його використовують
  en: When the field is present in every document, regardless of how it is used

why.uk: Колонки дають типи, constraints, статистику для planner і прості B-tree індекси. JSONB хороший для розріджених і змінних метаданих, якими рідко фільтрують.
why.en: Columns give types, constraints, planner statistics and simple B-tree indexes. JSONB suits sparse, changing metadata that is rarely filtered on.

#### 4

uk: Сервіс має 8 подів по 4 воркери, у кожного `pool_size=10, max_overflow=10`. PostgreSQL почав відмовляти в зʼєднаннях. Чому?
en: A service has 8 pods with 4 workers each, every one with `pool_size=10, max_overflow=10`. PostgreSQL starts refusing connections. Why?

- [ ] uk: `max_overflow` вимикає повторне використання зʼєднань, тож кожен запит понад `pool_size` відкриває нове і не закриває його
  en: `max_overflow` disables connection reuse, so every query above `pool_size` opens and leaks a new connection
- [ ] uk: Пули всіх процесів спільні, тож ліміт завжди 20
  en: All processes share one pool, so the limit is always 20
- [x] uk: Кожен процес має власний пул: до 8 × 4 × 20 = 640 зʼєднань, понад `max_connections`; допоможе менший пул або PgBouncer
  en: Each process has its own pool: up to 8 × 4 × 20 = 640 connections, over `max_connections`; use smaller pools or PgBouncer
- [ ] uk: Async-драйвери обходять пул і відкривають нове зʼєднання на кожен запит, тож налаштування пулу повністю ігноруються
  en: Async drivers bypass the pool and open a fresh connection for every query, so the configured pool settings are ignored entirely

why.uk: Пул живе в межах процесу, тож загальна кількість зʼєднань множиться на всі процеси. Зʼєднання PostgreSQL дорогі, тому їх рахують заздалегідь і використовують пулер.
why.en: A pool lives inside one process, so total connections multiply across all processes. PostgreSQL connections are expensive, so you budget them up front and use a pooler.

## Skill: docker-ci

uk: Docker та CI
en: Docker and CI
requires: backend-api

### Description

uk: Docker-образи й контейнери, Docker Compose для локального оточення (API, worker, PostgreSQL з pgvector, Redis), фонові воркери та обробка через черги, health checks, GitHub Actions для CI/CD, конфігурація через змінні середовища і робота із секретами. Так сервіс однаково запускається в колеги, в CI і в продакшені, а API-ключі до LLM-провайдерів не потрапляють у репозиторій.
en: Docker images and containers, Docker Compose for local environments (API, worker, PostgreSQL with pgvector, Redis), background workers and queue-based processing, health checks, GitHub Actions for CI/CD, configuration through environment variables, and secrets handling. This is how a service runs the same on a colleague's laptop, in CI and in production, and how LLM provider API keys stay out of the repository.

### Sources

- [Docker: Get started](https://docs.docker.com/get-started/)
- [Docker Compose](https://docs.docker.com/compose/)
- [Docker: Building best practices](https://docs.docker.com/build/building/best-practices/)
- [uv: Using uv in Docker](https://docs.astral.sh/uv/guides/integration/docker/)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [Redis Documentation](https://redis.io/docs/latest/)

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
- uk: Додати в `compose.yaml` Redis і окремий сервіс worker з того самого образу з іншою командою, що забирає задачі з черги, і показати, що worker масштабується окремо від API (`docker compose up --scale worker=3`).
  en: Add Redis and a separate worker service to `compose.yaml`, built from the same image with a different command, that consumes jobs from a queue, and show that the worker scales separately from the API (`docker compose up --scale worker=3`).
- uk: Додати endpoints `/health/live` і `/health/ready` (ready перевіряє PostgreSQL і Redis) та використати ready як `healthcheck` сервісу API в Compose.
  en: Add `/health/live` and `/health/ready` endpoints (ready checks PostgreSQL and Redis) and use ready as the API service `healthcheck` in Compose.

### Project

uk: Розгортання AI-застосунку: Docker Compose для локального запуску з окремими процесами API і worker, PostgreSQL з pgvector, Redis і фоновою індексацією документів через чергу. Конфігурація лише через змінні середовища (`.env.example` у репозиторії, секретів немає ні в репозиторії, ні в образі), health checks для API і його залежностей, CI на кожен PR автоматично проганяє лінтер і тести. Monitoring і tracing дозволяють простежити запит від API до LLM і бази даних, latency і token cost вимірюються, недоступність зовнішнього LLM API обробляється контрольовано, а система розгортається на чистому середовищі за README.
en: Deploying an AI application: Docker Compose for local runs with separate API and worker processes, PostgreSQL with pgvector, Redis, and background document ingestion through a queue. Configuration only through environment variables (`.env.example` in the repo, no secrets in the repo or the image), health checks for the API and its dependencies, and CI on every PR that runs the linter and tests automatically. Monitoring and tracing let you follow a request from the API to the LLM and the database, latency and token cost are measured, an outage of the external LLM API is handled in a controlled way, and the system deploys to a clean environment by following the README.

### Quiz: basic

#### 1

uk: У чому різниця між image і container?
en: What is the difference between an image and a container?

- [ ] uk: Image — це запущений процес, а container — файл на диску з шарами, з якого цей процес стартував
  en: An image is a running process, and a container is the file on disk it was started from, with its layers
- [ ] uk: Container — це стиснута й підписана копія image для передачі між registries мережею
  en: A container is a compressed, signed copy of an image used to move it between registries over the network
- [ ] uk: Різниці немає, це синоніми
  en: There is no difference; they are synonyms
- [x] uk: Image — незмінний шаблон із шарів, container — його запущений екземпляр із записуваним шаром
  en: An image is an immutable layered template; a container is its running instance with a writable layer

why.uk: З одного image можна запустити багато containers. Записуваний шар зникає разом із контейнером, тому дані, які треба зберегти, кладуть у volumes.
why.en: Many containers can run from one image. The writable layer disappears with the container, so data you must keep goes into volumes.

#### 2

uk: У `Dockerfile` спершу `COPY . .`, а потім встановлення залежностей. Чому збірки повільні?
en: A `Dockerfile` does `COPY . .` first and then installs dependencies. Why are builds slow?

- [x] uk: Будь-яка зміна коду інвалідує кеш шару з залежностями, і вони встановлюються заново
  en: Any code change invalidates the dependency layer cache, so dependencies are reinstalled
- [ ] uk: `COPY . .` щоразу стискає весь build context у новий архів, і це забирає час
  en: `COPY . .` always compresses the whole build context into a new archive, which takes time
- [ ] uk: Docker ніколи не кешує шари з `RUN`, бо команди можуть мати побічні ефекти
  en: Docker never caches layers that contain `RUN`, because commands may have side effects
- [ ] uk: Залежності треба встановлювати лише в окремому базовому образі, інакше Docker ставить їх заново
  en: Dependencies must only be installed in a separate base image, otherwise Docker reinstalls them

why.uk: Шар кешується, доки не змінилися його входи та всі попередні шари. Спершу копіюють `pyproject.toml` і lock-файл, встановлюють залежності, а код копіюють останнім.
why.en: A layer is cached while its inputs and all earlier layers are unchanged. Copy `pyproject.toml` and the lock file first, install dependencies, and copy the code last.

#### 3

uk: У Compose є сервіси `api` і `db`. API підключається до `localhost:5432` і отримує connection refused. Чому?
en: Compose has `api` and `db` services. The API connects to `localhost:5432` and gets connection refused. Why?

- [ ] uk: PostgreSQL у Docker за замовчуванням слухає порт 5433, щоб не конфліктувати з локальною установкою
  en: PostgreSQL in Docker listens on port 5433 by default, so that it never clashes with a local install
- [ ] uk: Compose ізолює сервіси один від одного, доки порти не опубліковано через `ports:`
  en: Compose isolates services from each other unless their ports are published with `ports:`
- [x] uk: Усередині контейнера `localhost` — це сам `api`; до БД звертаються за імʼям сервісу `db`
  en: Inside a container `localhost` is the `api` container itself; use the service name `db`
- [ ] uk: Потрібно додати `network_mode: none` для обох сервісів
  en: You need `network_mode: none` on both services

why.uk: Compose створює спільну мережу, де кожен сервіс доступний за своїм імʼям через вбудований DNS. `localhost` вказує на мережевий простір поточного контейнера.
why.en: Compose creates a shared network where each service is reachable by name through built-in DNS. `localhost` points to the current container's own network namespace.

#### 4

uk: API має `depends_on: [db]` без умов, але при старті іноді падає, бо БД ще не готова. Чому?
en: The API has `depends_on: [db]` with no condition but sometimes fails at startup because the database is not ready. Why?

- [ ] uk: `depends_on` враховують лише Docker Swarm і Kubernetes, а звичайний `docker compose up` повністю його ігнорує
  en: `depends_on` is only honoured by Docker Swarm and Kubernetes; plain `docker compose up` ignores it entirely
- [x] uk: Він чекає лише запуску контейнера `db`, а не готовності; потрібні healthcheck і `condition: service_healthy`
  en: It only waits for the `db` container to start, not for readiness; add a healthcheck with `condition: service_healthy`
- [ ] uk: `depends_on` запускає сервіси у зворотному порядку, тож спершу піднімається `api`, а `db` стартує лише після нього
  en: `depends_on` starts services in reverse order, so `api` comes up first and `db` is started only after it is fully running
- [ ] uk: Треба вказати `restart: never` для БД, інакше Compose перезапускає її саме тоді, коли API підключається
  en: You must set `restart: never` on the database, otherwise Compose restarts it while the API is connecting

why.uk: Запущений процес PostgreSQL ще кілька секунд ініціалізується. Healthcheck (наприклад, `pg_isready`) дає Compose сигнал реальної готовності; retry при підключенні все одно корисний.
why.en: A started PostgreSQL process still initializes for a few seconds. A healthcheck (such as `pg_isready`) tells Compose when it is really ready; connection retries are still a good idea.

#### 5

uk: API-ключ передали в образ через `ENV OPENAI_API_KEY=...` у `Dockerfile`. Чим це погано?
en: An API key is put into the image with `ENV OPENAI_API_KEY=...` in the `Dockerfile`. Why is this bad?

- [ ] uk: Змінні `ENV` недоступні в Python-коді, лише в інструкціях `RUN` під час збірки
  en: `ENV` variables are not available to Python code, only to `RUN` instructions during the build
- [ ] uk: Ключ зникне вже після першого перезапуску контейнера, бо `ENV` живе лише в записуваному шарі
  en: The key disappears after the first container restart, because `ENV` lives only in the writable layer
- [ ] uk: Docker шифрує значення `ENV` в образі, тож ключ не вдасться прочитати навіть самому застосунку
  en: Docker encrypts `ENV` values in the image, so the key cannot be read back even by the application
- [x] uk: Значення зберігається в метаданих образу, і його прочитає будь-хто з доступом до образу
  en: The value is stored in the image metadata, and anyone with access to the image can read it

why.uk: Конфігурацію й секрети передають під час запуску (змінні середовища, secrets оркестратора), а не вшивають у образ. Те саме стосується `ARG`: значення видно в історії збірки.
why.en: Configuration and secrets are supplied at run time (environment variables, orchestrator secrets), not baked into the image. The same goes for `ARG`: values show up in the build history.

#### 6

uk: Workflow запускається на `pull_request` з форку і падає, бо `secrets.API_KEY` порожній. Чому?
en: A workflow runs on `pull_request` from a fork and fails because `secrets.API_KEY` is empty. Why?

- [x] uk: GitHub не передає секрети (крім `GITHUB_TOKEN`) у workflows із форків, щоб чужий код їх не вкрав
  en: GitHub does not give secrets (other than `GITHUB_TOKEN`) to fork-triggered workflows, so outside code cannot steal them
- [ ] uk: Секрети доступні лише в гілці `main`, тож будь-який workflow для іншої гілки чи pull request отримує порожні значення
  en: Secrets are only available on the `main` branch, so any workflow running for another branch or a pull request gets empty values
- [ ] uk: Секрет треба явно експортувати через `echo` у `$GITHUB_ENV` на початку job, інакше він лишається порожнім
  en: The secret has to be exported explicitly with `echo` into `$GITHUB_ENV` at the start of the job, or it stays empty
- [ ] uk: Секрети працюють лише на self-hosted runners
  en: Secrets only work on self-hosted runners

why.uk: Код із форку недовірений, тож GitHub не дає йому секретів. Тести мають проходити без справжніх ключів, на моках.
why.en: Code from a fork is untrusted, so GitHub does not give it secrets. Tests should pass without real keys, using mocks.

#### 7

uk: Навіщо запускати API і worker фонових задач як окремі сервіси, навіть якщо вони зібрані з одного образу?
en: Why run the API and the background job worker as separate services, even when they are built from the same image?

- [ ] uk: Docker не дозволяє одночасно запускати два процеси Python з одного образу
  en: Docker does not allow two Python processes from one image to run at the same time
- [x] uk: Їх масштабують і перезапускають окремо, а довгі задачі не забирають ресурси API
  en: They scale and restart separately, and long jobs do not take resources from the API
- [ ] uk: Так образ стає меншим, бо кожен сервіс завантажує лише свою частину коду
  en: It makes the image smaller, because each service loads only its own part of the code
- [ ] uk: Worker без окремого сервісу не має доступу до змінних середовища з файлу `.env`
  en: Without its own service the worker has no access to environment variables from `.env`

why.uk: Навантаження API (короткі запити) і воркерів (довгі задачі) різне, тому їх масштабують, обмежують і перезапускають незалежно. Один образ з різними командами спрощує збірку і гарантує однаковий код.
why.en: The API (short requests) and the workers (long jobs) have different load, so they are scaled, limited and restarted independently. One image with different commands keeps the build simple and the code identical.

### Quiz: advanced

#### 1

uk: Міграції БД запускаються в entrypoint контейнера API, а сервіс деплоять у 5 репліках. Який ризик і що краще?
en: Database migrations run in the API container's entrypoint, and the service is deployed with 5 replicas. What is the risk and what is better?

- [ ] uk: Ризику немає: Alembic бере advisory lock у базі, тож паралельні запуски з реплік виконуються по черзі
  en: No risk: Alembic takes an advisory lock in the database, so parallel runs across replicas are serialized
- [ ] uk: Міграції треба запускати вручну на кожній репліці по черзі
  en: Migrations should be run by hand on each replica in turn
- [x] uk: Репліки можуть запустити міграції одночасно; краще окремий крок або job перед розгортанням
  en: Replicas may run migrations at the same time; better a separate step or job before the rollout
- [ ] uk: Ризик лише в тому, що старт займе більше часу, і це лікується довшим timeout у readiness probe
  en: The only risk is a slower startup, which is solved by raising the readiness probe timeout

why.uk: Окремий крок виконується один раз, його помилку видно до того, як нова версія прийме трафік, і міграції лишаються сумісними зі старою версією під час rolling update.
why.en: A separate step runs once, its failure is visible before the new version takes traffic, and migrations stay compatible with the old version during a rolling update.

#### 2

uk: Для Python-сервісу обирають базовий образ. Чому `python:*-slim` часто кращий за Alpine?
en: Choosing a base image for a Python service: why is `python:*-slim` often better than Alpine?

- [ ] uk: Alpine не має пакетів Python 3, тож інтерпретатор доводиться збирати з сирців у кожній збірці
  en: Alpine does not ship Python 3 packages, so the interpreter has to be compiled from source in every build
- [ ] uk: Slim-образ завжди менший за Alpine, бо Debian вирізає документацію й локалі, які Alpine залишає в образі
  en: The slim image is always smaller than Alpine, because Debian strips the docs and locales that Alpine keeps
- [ ] uk: Alpine не можна запускати від non-root користувача, бо в BusyBox немає `useradd` і повʼязаних інструментів
  en: Alpine cannot run as a non-root user, because BusyBox lacks `useradd` and the tooling around it
- [x] uk: Alpine має musl, тож частина пакетів не має готових wheels і збирається з сирців — повільно й крихко
  en: Alpine uses musl, so many packages lack prebuilt wheels and compile from source, which is slow and fragile

why.uk: Більшість наукових і ML-пакетів розраховані на glibc. Slim-образ трохи більший, зате збірки швидші й передбачуваніші; розмір зменшують через multi-stage.
why.en: Most scientific and ML packages target glibc. The slim image is a bit bigger, but builds are faster and more predictable; multi-stage builds keep the size down.

#### 3

uk: Workflow на `pull_request_target` робить checkout коду з PR і запускає його тести. Чим це небезпечно?
en: A workflow on `pull_request_target` checks out the PR code and runs its tests. Why is that dangerous?

- [ ] uk: Тести запускатимуться двічі — для базової гілки і для PR, — що вдвічі збільшує хвилини CI
  en: The tests will run twice, once for the base branch and once for the PR, doubling CI minutes
- [x] uk: `pull_request_target` бачить секрети базового репозиторію, тож код із форку може їх викрасти
  en: `pull_request_target` can access the base repo's secrets, so code from a fork can steal them
- [ ] uk: `pull_request_target` не підтримує service containers
  en: `pull_request_target` does not support service containers
- [ ] uk: Checkout у такому workflow завжди бере застарілу кешовану версію коду PR
  en: Checkout in such a workflow always gets a stale, cached version of the PR code

why.uk: `pull_request_target` виконується в контексті базової гілки з секретами й правами на запис. Запускати в ньому недовірений код PR не можна.
why.en: `pull_request_target` runs in the base branch's context with secrets and write permissions. Running untrusted PR code there is unsafe.

#### 4

uk: Як безпечніше підключати сторонню action у workflow?
en: What is the safer way to use a third-party action in a workflow?

- [x] uk: Закріпити на повному commit SHA, бо тег можна перенести на інший коміт
  en: Pin it to a full commit SHA, because a tag can be moved to another commit
- [ ] uk: Завжди використовувати гілку `main`, щоб виправлення безпеки від автора доходили одразу
  en: Always use the `main` branch, so security fixes from the author reach you right away
- [ ] uk: Копіювати код action у кожен workflow вручну
  en: Copy the action's code into every workflow by hand
- [ ] uk: Використовувати мажорний тег, бо GitHub гарантує його незмінність
  en: Use the major tag, because GitHub guarantees that a published tag never changes

why.uk: Тег чи гілка можуть вказати на шкідливий код після компрометації автора. SHA незмінний, а оновлення можна автоматизувати через Dependabot.
why.en: A tag or branch can point to malicious code after the author is compromised. A SHA is immutable, and updates can be automated with Dependabot.

#### 5

uk: Readiness-перевірка API робить тестовий запит до зовнішнього LLM-провайдера і повертає 503, якщо він не відповідає. Що станеться під час збою провайдера?
en: The API's readiness check sends a test request to the external LLM provider and returns 503 when it does not answer. What happens during a provider outage?

- [x] uk: Усі репліки одночасно стануть «неготовими», і весь сервіс зникне з балансувальника
  en: All replicas turn "not ready" at once and the whole service drops out of the load balancer
- [ ] uk: Оркестратор перенаправить трафік на здорові репліки, тож користувачі не помітять збою
  en: The orchestrator moves traffic to the healthy replicas, so users will not notice the outage
- [ ] uk: Перевірка лише витратить трохи токенів, зате балансувальник завжди знатиме реальний стан провайдера
  en: The check only costs a few tokens, and in return the load balancer always knows the provider's real state
- [ ] uk: Compose і Kubernetes ігнорують код 503 у health checks і реагують лише на timeout
  en: Compose and Kubernetes ignore a 503 in health checks and react only to timeouts

why.uk: Readiness має перевіряти власні залежності сервісу (БД, Redis), а не спільний зовнішній API: інакше збій провайдера одночасно вимикає всі репліки. Недоступність LLM обробляють у коді: timeout, circuit breaker, fallback або зрозуміла помилка користувачу.
why.en: Readiness should check the service's own dependencies (database, Redis), not a shared external API; otherwise a provider outage takes every replica out at once. LLM unavailability is handled in code: timeout, circuit breaker, fallback or a clear error to the user.

## Skill: ml-basics

uk: Основи Machine Learning
en: Machine learning basics
requires: python

### Description

uk: Supervised і unsupervised learning, classification і regression, features і labels, NumPy і Pandas, розбиття на train/validation/test, overfitting і underfitting, loss functions і gradient descent, метрики (precision, recall, F1, confusion matrix, ROC-AUC), pipelines у scikit-learn, нейромережі та backpropagation на концептуальному рівні. Без цього неможливо чесно оцінити якість моделі, класифікатора чи навіть RAG-системи.
en: Supervised and unsupervised learning, classification and regression, features and labels, NumPy and Pandas, train/validation/test splits, overfitting and underfitting, loss functions and gradient descent, metrics (precision, recall, F1, confusion matrix, ROC-AUC), scikit-learn pipelines, and neural networks and backpropagation at concept level. Without this you cannot honestly evaluate a model, a classifier or even a RAG system.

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
- uk: Очистити тексти (дублікати, порожні й надто короткі відгуки, HTML-розмітка) і перевірити, що однакові тексти не потрапили одночасно в train і test.
  en: Clean the texts (duplicates, empty or very short reviews, HTML markup) and check that identical texts did not end up in both train and test.

### Project

uk: Класифікатор текстів відгуків: датасет очищено і розбито на train/test зі стратифікацією; проста classification model у scikit-learn pipeline з підбором гіперпараметрів через cross-validation лише на train; precision, recall, F1 і confusion matrix на відкладеному test set порівняно з baseline `DummyClassifier`; розбір щонайменше 20 помилок моделі з висновками в README.
en: A review text classifier: the dataset is cleaned and split into train/test with stratification; a simple classification model in a scikit-learn pipeline with hyperparameters tuned by cross-validation on train only; precision, recall, F1 and the confusion matrix on a held-out test set compared with a `DummyClassifier` baseline; and an analysis of at least 20 model errors with conclusions in the README.

### Quiz: basic

#### 1

uk: Чому test set не можна використовувати для підбору гіперпараметрів?
en: Why must the test set not be used for hyperparameter tuning?

- [ ] uk: Бо test set зазвичай найменший, і модель на ньому нічого корисного не навчиться
  en: Because the test set is usually the smallest and the model cannot learn anything useful from it
- [ ] uk: Бо scikit-learn забороняє викликати `fit` на test set і піднімає помилку
  en: Because scikit-learn forbids calling `fit` on the test set and raises an error
- [x] uk: Бо тоді оцінка на ньому стане оптимістичною: ви підігнали модель під ці дані
  en: Because its score becomes optimistic: you have tuned the model to that data
- [ ] uk: Бо гіперпараметри не впливають на якість на test set, лише на швидкість навчання моделі
  en: Because hyperparameters do not affect test set quality, only how fast the model trains

why.uk: Test set має імітувати нові дані, яких модель і ви не бачили. Для підбору використовують validation set або cross-validation на train.
why.en: The test set must mimic new data that neither the model nor you have seen. Tune on a validation set or with cross-validation on train.

#### 2

uk: Train accuracy 99%, validation accuracy 70%. Що це найімовірніше означає?
en: Train accuracy is 99% and validation accuracy is 70%. What does this most likely mean?

- [x] uk: Overfitting: модель запамʼятала тренувальні дані й погано узагальнює
  en: Overfitting: the model memorized the training data and generalizes poorly
- [ ] uk: Underfitting: модель занадто проста, щоб вловити справжні закономірності в даних
  en: Underfitting: the model is too simple to capture the real patterns in the data
- [ ] uk: Validation set занадто великий, тож у ньому більше складних прикладів, ніж у train
  en: The validation set is too large, so it contains harder examples than the training set
- [ ] uk: Learning rate занадто малий, тож навчання зупинилося раніше, ніж модель дійшла до якості на validation
  en: The learning rate is too small, so training stopped before the model reached validation quality

why.uk: Великий розрив між train і validation — класична ознака overfitting. Допомагають регуляризація, простіша модель, більше даних або рання зупинка.
why.en: A large gap between train and validation is the classic sign of overfitting. Regularization, a simpler model, more data or early stopping help.

#### 3

uk: У датасеті 95% нормальних транзакцій і 5% шахрайських. Модель має accuracy 95%. Що найімовірніше?
en: A dataset has 95% normal transactions and 5% fraud. The model has 95% accuracy. What is most likely?

- [ ] uk: Модель відмінна, бо 95% accuracy — високий результат для будь-якого детектора шахрайства
  en: The model is excellent, because 95% accuracy is a high score for any fraud detector
- [ ] uk: Модель перенавчена на шахрайських транзакціях і майже ігнорує нормальні
  en: The model is overfitted on the fraud transactions and ignores the normal ones
- [ ] uk: Модель має recall 95% для шахрайства, бо на двох класах accuracy і recall збігаються
  en: The model has 95% recall on fraud, since accuracy and recall match on two classes
- [x] uk: Модель може просто завжди казати «норма» і не знаходити жодного шахрайства
  en: The model may just always say "normal" and catch no fraud at all

why.uk: На незбалансованих даних accuracy маскує провал на малому класі. Дивіться на precision і recall для цільового класу та на confusion matrix.
why.en: On imbalanced data accuracy hides failure on the minority class. Look at precision and recall for the target class and at the confusion matrix.

#### 4

uk: Модель шукає шахрайські транзакції, а пропуск шахрайства коштує набагато дорожче за хибну тривогу. Яку метрику пріоритезувати?
en: A model flags fraud, and missing fraud costs far more than a false alarm. Which metric do you prioritize?

- [ ] uk: Precision, бо вона показує, яка частка тривог моделі виявилася справжнім шахрайством
  en: Precision, because it shows what share of the model's alarms turned out to be real fraud
- [x] uk: Recall, бо вона показує, яку частку справжнього шахрайства модель знаходить
  en: Recall, because it shows what share of actual fraud the model catches
- [ ] uk: Accuracy, бо вона враховує помилки на обох класах одночасно
  en: Accuracy, because it accounts for errors on both classes at once
- [ ] uk: Training loss, бо вона показує якість навчання
  en: Training loss, because it shows training quality

why.uk: Recall = TP / (TP + FN), тобто частка знайдених позитивних випадків. Коли дорогі пропуски, піднімають recall ціною частини precision.
why.en: Recall = TP / (TP + FN), the share of positive cases found. When misses are costly, you raise recall at the expense of some precision.

#### 5

uk: Під час gradient descent loss не зменшується, а скаче і зростає. Яка найімовірніша причина?
en: During gradient descent the loss does not decrease but jumps around and grows. What is the most likely cause?

- [ ] uk: Learning rate занадто малий, тож кожен крок недостатній і похибка накопичується
  en: The learning rate is too small, so the steps are too short and the error accumulates
- [ ] uk: Модель занадто проста, тож вона не може підлаштуватися під дані, і loss розходиться
  en: The model is too simple, so it cannot fit the data and the loss diverges
- [x] uk: Learning rate занадто великий, і кроки перестрибують мінімум
  en: The learning rate is too large, and the steps overshoot the minimum
- [ ] uk: У датасеті занадто багато прикладів, тож градієнти різних батчів гасять один одного
  en: The dataset has too many examples, so the gradients from different batches cancel each other out

why.uk: Gradient descent рухається проти градієнта кроком розміру learning rate. Завеликий крок перестрибує мінімум і розганяє loss, замалий — збігається дуже повільно.
why.en: Gradient descent steps against the gradient by the learning rate. Too large a step overshoots the minimum and makes the loss blow up; too small converges very slowly.

#### 6

uk: Навіщо класти `StandardScaler` або `TfidfVectorizer` всередину `Pipeline`, а не викликати `fit` на всьому датасеті заздалегідь?
en: Why put `StandardScaler` or `TfidfVectorizer` inside a `Pipeline` instead of fitting it on the whole dataset up front?

- [ ] uk: Бо так модель навчається швидше: `Pipeline` один раз обчислює перетворення й кешує його
  en: Because the model trains faster, as the `Pipeline` computes the transform once and caches it
- [ ] uk: Бо `Pipeline` під час `fit` автоматично підбирає гіперпараметри і scaler, і моделі
  en: Because `Pipeline` tunes the scaler's and the model's hyperparameters automatically during `fit`
- [ ] uk: Бо інакше навчений scaler і модель не вийде серіалізувати через pickle разом в один файл
  en: Because otherwise the fitted scaler and the model cannot be pickled together into one file
- [x] uk: Щоб перетворення навчалося лише на train і статистики validation/test не протікали
  en: So the transform is fitted only on train, and validation/test statistics do not leak

why.uk: Fit на всіх даних — це data leakage: середні, словник чи IDF уже «бачили» test. `Pipeline` гарантує правильний порядок і в cross-validation.
why.en: Fitting on all data is data leakage: the means, vocabulary or IDF have already "seen" the test set. A `Pipeline` keeps the right order, including in cross-validation.

#### 7

uk: Що обчислює backpropagation під час навчання нейромережі?
en: What does backpropagation compute when a neural network is trained?

- [x] uk: Градієнти loss за кожною вагою, за якими gradient descent оновлює ваги
  en: Gradients of the loss for every weight, used by gradient descent to update them
- [ ] uk: Оптимальний learning rate для кожного шару, щоб навчання збігалося швидше
  en: The optimal learning rate for each layer, so that training converges faster
- [ ] uk: Передбачення моделі на validation set після кожної епохи для early stopping
  en: The model's predictions on the validation set after each epoch, for early stopping
- [ ] uk: Нові випадкові ваги для шарів, у яких loss зріс на останньому кроці
  en: New random weights for the layers whose loss grew on the last step

why.uk: Forward pass рахує передбачення і loss, backpropagation через chain rule поширює похибку від виходу до входу і дає градієнт для кожної ваги. Далі оптимізатор (gradient descent та його варіанти) робить крок проти градієнта.
why.en: The forward pass computes predictions and the loss; backpropagation uses the chain rule to push the error from the output back to the input and yields a gradient for every weight. The optimizer (gradient descent or a variant) then steps against the gradient.

#### 8

uk: Train і validation accuracy обидві близько 60%, а простий baseline дає 58%. Що це найімовірніше означає?
en: Train and validation accuracy are both around 60%, and a simple baseline gets 58%. What does this most likely mean?

- [ ] uk: Overfitting: модель запамʼятала train, тож її треба спростити або додати регуляризацію
  en: Overfitting: the model memorised train, so simplify it or add regularisation
- [x] uk: Underfitting: модель надто проста або ознаки надто слабкі
  en: Underfitting: the model is too simple or the features too weak
- [ ] uk: Data leakage: дані з test потрапили в train, тому обидві метрики завищені
  en: Data leakage: test data got into train, so both metrics are inflated
- [ ] uk: Модель навчена правильно, а проблема лише в тому, що validation set замалий
  en: The model is fine; the only problem is that the validation set is too small

why.uk: Низька якість і на train, і на validation, ледь краща за baseline, — ознака underfitting: модель не вловлює закономірностей. Overfitting виглядає інакше: train висока, validation помітно нижча.
why.en: Low quality on both train and validation, barely above the baseline, is underfitting: the model does not capture the pattern. Overfitting looks different: high train, noticeably lower validation.

#### 9

uk: Є 50 000 відгуків без розмітки, і треба знайти групи схожих тем. Який це тип задачі?
en: You have 50,000 unlabelled reviews and need to find groups of similar topics. What type of task is it?

- [ ] uk: Supervised classification, бо на виході — категорії
  en: Supervised classification, because the output is categories
- [x] uk: Unsupervised learning (clustering), бо labels немає
  en: Unsupervised learning (clustering), since there are no labels
- [ ] uk: Regression, бо кількість груп — числове значення
  en: Regression, because the number of groups is a numeric value
- [ ] uk: Reinforcement learning, бо групи уточнюються з кожною ітерацією
  en: Reinforcement learning, as the groups are refined on every iteration

why.uk: Supervised learning вчиться на парах features → label. Без labels шукають структуру в самих даних — clustering, наприклад k-means на embeddings відгуків.
why.en: Supervised learning learns from feature → label pairs. Without labels you look for structure in the data itself: clustering, for example k-means over review embeddings.

### Quiz: advanced

#### 1

uk: Позитивний клас становить 0,5% даних. Модель має ROC-AUC 0,95, але на практиці більшість її тривог хибні. Як це пояснити?
en: The positive class is 0.5% of the data. The model has a ROC-AUC of 0.95, but most of its alerts are false in practice. How do you explain this?

- [ ] uk: ROC-AUC порахований неправильно: на таких незбалансованих даних він завжди тримається дуже близько 0,5
  en: ROC-AUC must have been computed wrong: on data this imbalanced it always stays very close to 0.5
- [x] uk: ROC-AUC слабо реагує на false positives при великій кількості негативів; PR-крива і precision кажуть більше
  en: ROC-AUC barely reflects false positives when negatives dominate; the PR curve and precision tell more
- [ ] uk: Модель перенавчена, і ROC-AUC це вже показує
  en: The model is overfitted, and ROC-AUC already shows it
- [ ] uk: Потрібно рахувати accuracy, бо на відміну від ROC-AUC вона стійка до дисбалансу класів
  en: You should use accuracy instead, because unlike ROC-AUC it is robust to class imbalance

why.uk: False positive rate ділиться на величезну кількість негативів, тож навіть тисячі хибних тривог дають малий FPR. Precision показує, яка частка тривог справжня.
why.en: The false positive rate is divided by a huge number of negatives, so even thousands of false alarms give a small FPR. Precision shows what share of alerts are real.

#### 2

uk: Модель прогнозує відтік клієнтів наступного місяця. Дані випадково перемішали і розбили на train/test, і метрики чудові, а в продакшені значно гірші. Чому?
en: A model predicts next month's customer churn. The data was shuffled and split randomly, metrics look great, but production results are much worse. Why?

- [ ] uk: Модель занадто проста для продакшен-даних, які шумніші й різноманітніші за тренувальний набір
  en: The model is too simple for production data, which is noisier and more varied than the training set
- [ ] uk: У продакшені треба використовувати той самий `random_state`, інакше прогнози відрізнятимуться від тестових
  en: Production must use the same `random_state`, otherwise predictions differ from the ones measured on test
- [x] uk: Випадкове розбиття пустило «майбутнє» в train; для часових даних потрібен split за часом
  en: The random split leaked "future" data into train; time-dependent data needs a time-based split
- [ ] uk: Test set був занадто великим, тож метрики здавалися стабільнішими й оптимістичнішими, ніж насправді
  en: The test set was too large, which made the metrics look more stable and more optimistic than they really are

why.uk: Коли train містить пізніші за test дані, модель користується інформацією, недоступною на момент прогнозу. Валідація має імітувати реальний порядок подій.
why.en: When train contains data from after the test period, the model uses information that would not exist at prediction time. Validation must mimic the real order of events.

#### 3

uk: Класифікатор повертає ймовірність, а продукт має ухвалити рішення «так/ні». Як обрати поріг?
en: A classifier returns a probability, and the product must make a yes/no decision. How do you choose the threshold?

- [ ] uk: Завжди 0,5, бо для каліброваної моделі це математично правильний поріг для будь-якої задачі
  en: Always 0.5, because for a calibrated model it is the mathematically correct threshold for any task
- [ ] uk: Обрати поріг із найкращим F1 на test set, бо F1 уже врівноважує обидва типи помилок
  en: Pick the threshold that gives the best F1 on the test set, since F1 already balances both error types
- [ ] uk: Обрати поріг, при якому модель найчастіше каже «так»
  en: Pick the threshold at which the model says "yes" most often
- [x] uk: На validation set з урахуванням вартості обох типів помилок, а test лишити для фінальної перевірки
  en: On the validation set, weighing the cost of both error types; keep the test set for the final check

why.uk: Поріг — це бізнес-рішення про баланс precision і recall. Підбирати його на test означає знову підганяти модель під test.
why.en: The threshold is a business decision about the precision/recall trade-off. Picking it on the test set means tuning to the test set again.

#### 4

uk: Модель, що добре працювала на старті, за пів року помітно погіршилася, хоча код не змінювався. Що найімовірніше і що робити?
en: A model that worked well at launch got noticeably worse six months later, though the code did not change. What is most likely and what should you do?

- [x] uk: Data drift: змінився розподіл вхідних даних; моніторити розподіли й метрики на розмічених зразках, перенавчати
  en: Data drift: the input distribution shifted; monitor distributions and labeled-sample metrics, and retrain
- [ ] uk: Ваги моделі поступово деградують у продакшені через округлення float на кожному inference
  en: The model weights slowly degrade in production due to floating-point rounding on every inference
- [ ] uk: Модель продовжувала вчитися на продакшен-запитах і перенавчилася на них, як це буває після деплою
  en: The model kept learning from production requests and overfitted on them, as models do after deployment
- [ ] uk: Треба збільшити learning rate і продовжити навчання на старих даних, доки метрики на validation не відновляться
  en: Increase the learning rate and keep training on the old data until validation metrics recover

why.uk: Модель — це знімок світу на момент навчання. Користувачі, продукт і сезонність змінюються, тому якість треба вимірювати постійно, а не лише перед релізом.
why.en: A model is a snapshot of the world at training time. Users, product and seasonality change, so quality must be measured continuously, not only before release.

## Skill: llm-basics

uk: Основи LLM
en: LLM fundamentals
requires: ml-basics

### Description

uk: Основи NLP, токени й tokenization, word і sentence embeddings та векторні представлення, cosine similarity, transformer на рівні концепцій (self-attention, multi-head attention, encoder і decoder), pretraining та inference (autoregressive генерація), context window, sampling (temperature, top-p), hallucinations і різниця між pretraining та instruction tuning. Це ментальна модель, без якої промпти, RAG і агенти перетворюються на шаманство.
en: NLP fundamentals, tokens and tokenization, word and sentence embeddings and vector representations, cosine similarity, the transformer at concept level (self-attention, multi-head attention, encoder and decoder), pretraining and inference (autoregressive generation), the context window, sampling (temperature, top-p), hallucinations, and pretraining vs instruction tuning. This is the mental model without which prompts, RAG and agents turn into guesswork.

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
- uk: Реалізувати scaled dot-product attention на NumPy для 4 токенів (`softmax(Q @ K.T / sqrt(d)) @ V`) і перевірити, що ваги в кожному рядку в сумі дають 1.
  en: Implement scaled dot-product attention in NumPy for 4 tokens (`softmax(Q @ K.T / sqrt(d)) @ V`) and check that the weights in each row sum to 1.

### Project

uk: Міні-трансформер у NumPy і звіт про токенізацію: scaled dot-product та multi-head attention з causal mask, прогін через крихітну decoder-only модель із готовими вагами (наприклад, GPT-2 з Hugging Face) і перевірка, що logits збігаються з `transformers` до похибки float; порівняння щонайменше трьох токенізаторів на однаковому українському й англійському тексті (кількість токенів, вартість за актуальними цінами, вплив на context window); README з висновками про prefill/decode та про те, коли довжина промпту важить більше, ніж розмір моделі.
en: A mini transformer in NumPy plus a tokenization report: scaled dot-product and multi-head attention with a causal mask, a forward pass of a tiny decoder-only model with pretrained weights (e.g. GPT-2 from Hugging Face) checked to match `transformers` logits within float tolerance; a comparison of at least three tokenizers on the same Ukrainian and English text (token count, cost at current prices, effect on the context window); a README with conclusions on prefill/decode and on when prompt length matters more than model size.

### Quiz: basic

#### 1

uk: Чому LLM часто помиляється, коли рахує літери в слові?
en: Why do LLMs often get it wrong when counting letters in a word?

- [ ] uk: Бо моделі навчають лише на числах, а не на тексті
  en: Because models are trained only on numbers, not text
- [x] uk: Бо модель бачить токени (часто частини слів), а не окремі символи
  en: Because the model sees tokens (often word pieces), not individual characters
- [ ] uk: Бо context window занадто малий, щоб вмістити ціле слово по літерах
  en: Because the context window is too small to hold a whole word letter by letter
- [ ] uk: Бо temperature за замовчуванням додає випадкові літери в кожне прочитане слово
  en: Because the default temperature adds random letters to every word it reads

why.uk: Tokenizer розбиває текст на subword-токени, і модель працює з їхніми ідентифікаторами. Інформація про окремі літери всередині токена для неї непряма.
why.en: The tokenizer splits text into subword tokens, and the model works with their ids. Information about individual letters inside a token is only indirect.

#### 2

uk: Що робить параметр temperature під час генерації?
en: What does the temperature parameter do during generation?

- [ ] uk: Обмежує максимальну довжину відповіді: що вища temperature, то довшу відповідь може написати модель
  en: It limits the maximum response length, so a higher temperature lets the model write longer, fuller answers
- [ ] uk: Визначає, скільки документів модель читає з інтернету
  en: It sets how many documents the model reads from the internet
- [ ] uk: Змінює ваги моделі під час інференсу, «розігріваючи» шари, що відповідають за рідкісні слова
  en: It changes the model weights during inference, heating up the layers that produce rare words
- [x] uk: Масштабує logits перед softmax: низька робить розподіл різкішим, висока — пласкішим
  en: It scales the logits before softmax: low sharpens the distribution, high flattens it and adds variety

why.uk: Модель видає розподіл ймовірностей наступного токена. Temperature змінює його форму, а ваги моделі лишаються тими самими.
why.en: The model outputs a probability distribution over the next token. Temperature changes its shape; the model weights stay the same.

#### 3

uk: Що означає `top_p=0.9` (nucleus sampling)?
en: What does `top_p=0.9` (nucleus sampling) mean?

- [x] uk: Вибір лише з найменшого набору токенів, сумарна ймовірність яких сягає 0,9
  en: Sampling only from the smallest set of tokens whose cumulative probability reaches 0.9
- [ ] uk: Модель відкидає 10% найдовших токенів зі словника перед семплюванням
  en: The model drops the 10% longest tokens from the vocabulary before sampling
- [ ] uk: Генерація зупиняється, щойно ймовірність наступного токена падає нижче 0,9
  en: Generation stops as soon as the probability of the next token drops below 0.9
- [ ] uk: Завжди береться 90 найімовірніших токенів, хоч би яким пласким чи різким був розподіл
  en: The 90 most probable tokens are always kept, however flat or sharp the distribution is

why.uk: Top-p відсікає «довгий хвіст» малоймовірних токенів, а розмір набору адаптується: коли модель упевнена, кандидатів мало, коли ні — більше.
why.en: Top-p cuts off the long tail of unlikely tokens, and the set size adapts: few candidates when the model is confident, more when it is not.

#### 4

uk: Як на концептуальному рівні працює self-attention?
en: How does self-attention work at the concept level?

- [ ] uk: Кожен токен обробляється окремо тим самим шаром, а наприкінці результати просто конкатенуються
  en: Each token is processed independently by the same layer, and the results are concatenated at the end
- [ ] uk: Модель читає текст справа наліво, тож останні токени отримують найбільшу вагу в її памʼяті
  en: The model reads the text right to left, so the last tokens get the most weight in its memory
- [x] uk: Кожен токен отримує зважену суміш представлень інших токенів, а ваги залежать від схожості query і key
  en: Each token gets a weighted mix of other tokens' representations, with weights from query-key similarity
- [ ] uk: Модель шукає в словнику синоніми кожного токена
  en: The model looks up synonyms of each token in a dictionary

why.uk: Для кожного токена рахуються query, key і value. Схожість query з keys дає ваги, якими змішуються values, тож контекст впливає на представлення кожного слова.
why.en: Each token has a query, a key and a value. Query-key similarity gives the weights used to mix the values, so context shapes every word's representation.

#### 5

uk: Cosine similarity двох embeddings дорівнює 0,95. Що це означає?
en: The cosine similarity of two embeddings is 0.95. What does this mean?

- [ ] uk: Тексти збігаються на 95% символів, якщо порівнювати їх позиція за позицією після токенізації
  en: The texts share 95% of their characters, counted position by position after tokenization
- [ ] uk: Один текст на 95% довший за інший, якщо рахувати в токенах саме цієї embedding-моделі
  en: One text is 95% longer than the other, measured in the tokens of this particular embedding model
- [ ] uk: Модель на 95% упевнена, що обидва тексти фактично правдиві й узгоджені між собою
  en: The model is 95% confident that both texts are factually true and consistent with each other
- [x] uk: Вектори майже однаково спрямовані, тобто за цією моделлю тексти близькі за змістом
  en: The vectors point almost the same way, so for this model the texts are close in meaning

why.uk: Cosine similarity вимірює кут між векторами і не залежить від їхньої довжини. Близькість «за змістом» — це те, чого навчилася конкретна embedding-модель.
why.en: Cosine similarity measures the angle between vectors and ignores their length. "Close in meaning" is whatever the specific embedding model learned.

#### 6

uk: Що таке context window?
en: What is the context window?

- [ ] uk: Час, протягом якого модель памʼятає попередні діалоги з користувачем, доки вони не застаріють
  en: How long the model remembers past conversations with a user before those conversations expire
- [x] uk: Максимальна кількість токенів, яку модель обробляє за раз; поза нею модель нічого не памʼятає
  en: The maximum number of tokens the model processes at once; outside it the model remembers nothing
- [ ] uk: Кількість відповідей, які модель генерує паралельно
  en: The number of responses the model generates in parallel
- [ ] uk: Розмір навчального датасету моделі в токенах, який також обмежує, що вона може пригадати
  en: The size of the model's training dataset in tokens, which also caps what it can recall

why.uk: Модель не має памʼяті між запитами: усе, що вона «знає» про розмову, має бути в контексті. У ліміт зазвичай входять і вхідні токени, і згенеровані.
why.en: The model has no memory between requests: everything it "knows" about the conversation must be in the context. The limit usually covers both input and generated tokens.

#### 7

uk: Навіщо transformer використовує multi-head attention замість однієї attention?
en: Why does a transformer use multi-head attention instead of a single attention?

- [x] uk: Кожна head паралельно вчиться помічати різні звʼязки між токенами
  en: Each head learns to attend to different relations between tokens in parallel
- [ ] uk: Кожна head обробляє свій шматок context window, тож контекст стає довшим
  en: Each head handles its own slice of the context window, so the context gets longer
- [ ] uk: Heads голосують за наступний токен, і перемагає вибір більшості
  en: The heads vote on the next token, and the majority choice wins
- [ ] uk: Кілька heads потрібні лише під час навчання, а на inference лишається одна
  en: Several heads are needed only in training; inference keeps just one of them

why.uk: Кожна head має власні проєкції Q, K і V та може фокусуватися на іншому типі звʼязку (синтаксис, кореферентність, позиція). Їхні виходи конкатенуються і проєктуються назад у спільний простір.
why.en: Each head has its own Q, K and V projections and can focus on a different kind of relation (syntax, coreference, position). Their outputs are concatenated and projected back into a shared space.

#### 8

uk: Яка архітектура типова для моделей, що генерують текст (GPT, Llama), і яка — для класичних моделей sentence embeddings (BERT-подібних)?
en: Which architecture is typical for text-generating models (GPT, Llama), and which for classic sentence embedding models (BERT-like)?

- [ ] uk: Обидві — encoder-decoder, різниця лише в розмірі моделі
  en: Both are encoder-decoder; they differ only in model size
- [x] uk: Генеративні — decoder-only, embedding-моделі — encoder-only
  en: Generative ones are decoder-only, embedding ones encoder-only
- [ ] uk: Генеративні — encoder-only, embedding-моделі — decoder-only
  en: Generative ones are encoder-only, embedding ones decoder-only
- [ ] uk: Генеративні — encoder-decoder, embedding-моделі — рекурентні мережі
  en: Generative ones are encoder-decoder, embedding ones recurrent networks

why.uk: Decoder-only модель бачить лише попередні токени і генерує текст по одному токену. Encoder бачить увесь текст в обидва боки, тому добре стискає його зміст у вектор. Частина сучасних embedding-моделей побудована на decoder, але класичний BERT — encoder.
why.en: A decoder-only model sees only previous tokens and generates text one token at a time. An encoder sees the whole text in both directions, so it compresses meaning into a vector well. Some modern embedding models are decoder-based, but classic BERT is an encoder.

### Quiz: advanced

#### 1

uk: Асистент вигадує неіснуючі пункти внутрішньої політики компанії. Що найефективніше зменшить проблему?
en: An assistant makes up clauses of an internal company policy that do not exist. What reduces this most effectively?

- [ ] uk: Поставити `temperature=0`, бо hallucinations зʼявляються через випадковість семплювання і без неї зникають
  en: Set `temperature=0`, because hallucinations come from sampling randomness and vanish without it
- [ ] uk: Додати в system prompt фразу «не вигадуй», бо явні правила, записані там, модель виконує надійно й завжди
  en: Add "do not make things up" to the system prompt, since the model reliably follows explicit rules placed there
- [x] uk: Давати моделі релевантні фрагменти документів, дозволяти «не знаю» і перевіряти посилання на джерела
  en: Give the model relevant document excerpts, allow "I don't know", and verify source citations
- [ ] uk: Взяти модель із більшим context window, щоб вона памʼятала більше політики з навчання
  en: Use a model with a larger context window, so it can remember more of the policy from training

why.uk: Модель навчена продовжувати текст правдоподібно, а не перевіряти факти, і внутрішньої політики вона не бачила. Grounding на джерелах і перевірка відповіді працюють; `temperature=0` лише робить ту саму вигадку стабільною.
why.en: The model is trained to continue text plausibly, not to check facts, and it never saw the internal policy. Grounding in sources and verifying answers work; `temperature=0` only makes the same fabrication consistent.

#### 2

uk: Ви ставите питання base-моделі (без instruction tuning), а вона відповідає списком схожих питань. Чому?
en: You ask a base model (no instruction tuning) a question, and it replies with a list of similar questions. Why?

- [ ] uk: Base-моделі не вміють генерувати текст українською, тож повторюють шаблони з промпту
  en: Base models cannot generate text in Ukrainian, so they fall back to repeating patterns from the prompt
- [x] uk: Base-модель лише правдоподібно продовжує текст, а виконувати інструкції її вчить instruction tuning
  en: A base model only continues text plausibly; following instructions comes from instruction tuning
- [ ] uk: Context window base-моделі вміщує лише одне питання, тож рештою місця вона заповнює новими питаннями
  en: A base model's context window fits only one question, so it fills the remaining space with new ones
- [ ] uk: У base-моделі завжди висока фіксована temperature, яка штовхає її повторювати вхідний текст
  en: Base models always run at a high fixed temperature, which pushes them toward repeating the input

why.uk: Pretraining вчить передбачати наступний токен на великому корпусі, де після питання часто йде ще питання. Instruction tuning і навчання на вподобаннях роблять із моделі асистента.
why.en: Pretraining teaches next-token prediction on a large corpus, where a question is often followed by more questions. Instruction tuning and preference training turn the model into an assistant.

#### 3

uk: Команда переходить на нову embedding-модель і хоче використовувати її лише для нових документів. Що не так?
en: A team switches to a new embedding model and wants to use it only for new documents. What is wrong?

- [ ] uk: Нічого: усі embeddings однієї розмірності живуть в одному просторі й сумісні між собою
  en: Nothing: all embeddings of the same dimension share one space and are compatible with each other
- [ ] uk: Потрібно лише L2-нормалізувати старі вектори, щоб вони лягли на ту саму одиничну сферу, що й нові
  en: You only need to L2-normalize the old vectors so they land on the same unit sphere as the new ones
- [ ] uk: Нові embeddings точніші, тож старі документи просто трохи гірше ранжуватимуться, доки їх не оновлять
  en: New embeddings are more accurate, so old documents will just rank a bit worse until they are updated
- [x] uk: Вектори різних моделей живуть у різних просторах і не порівнюються; корпус треба переіндексувати повністю
  en: Vectors from different models live in different spaces and cannot be compared; re-embed the whole corpus

why.uk: Кожна модель вчить власний простір, і координати однієї нічого не означають для іншої, навіть за однакової розмірності. Міграцію планують як повну переіндексацію.
why.en: Each model learns its own space, and one model's coordinates mean nothing to another, even at the same dimension. Plan the migration as a full re-index.

#### 4

uk: Чому не варто просто класти всі документи компанії в контекст моделі з великим context window?
en: Why not just put all company documents into the context of a model with a large context window?

- [x] uk: Вартість і latency ростуть із кількістю токенів, а загублене в довгому контексті модель використовує гірше
  en: Cost and latency grow with token count, and models use information buried in long contexts worse
- [ ] uk: Моделі з великим context window не підтримують українську, бо long-context навчання йде лише англійською
  en: Models with a large context window do not support Ukrainian, since long-context training uses English only
- [ ] uk: Великий контекст вимикає можливість використовувати temperature, і відповіді втрачають різноманітність
  en: A large context disables the temperature setting, so the answers lose all of their variety
- [ ] uk: Великий контекст робить модель детермінованою, і вона дає однакову відповідь на різні питання
  en: A large context makes the model deterministic, so it returns the same answer to different questions

why.uk: У стандартній attention обчислення ростуть квадратично з довжиною послідовності, і за кожен токен платять. Тому зазвичай спершу знаходять релевантні фрагменти (retrieval), а не дають усе.
why.en: Standard attention compute grows quadratically with sequence length, and every token is billed. That is why you usually retrieve the relevant pieces first instead of sending everything.

#### 5

uk: Запит має prompt на 10 000 токенів і відповідь на 500 токенів. Чому генерація відповіді займає більшу частину часу, хоча токенів у ній у 20 разів менше?
en: A request has a 10,000-token prompt and a 500-token answer. Why does generating the answer take most of the time, though it has 20 times fewer tokens?

- [x] uk: Prompt обробляється паралельно за один прохід (prefill), а відповідь — по одному токену
  en: The prompt is processed in parallel in one pass (prefill), the answer one token at a time
- [ ] uk: Модель перечитує весь prompt з нуля для кожного токена відповіді, бо нічого не кешується
  en: The model re-reads the whole prompt from scratch for every answer token, as nothing is cached
- [ ] uk: Вихідні токени дорожчі, тому провайдер навмисно обмежує швидкість їх генерації
  en: Output tokens cost more, so the provider deliberately throttles how fast they are produced
- [ ] uk: Tokenizer відповіді працює повільніше, бо перевіряє кожне слово за словником
  en: The answer tokenizer is slower, because it checks every word against a dictionary

why.uk: Prefill рахує attention для всіх токенів prompt паралельно на GPU. Decode — autoregressive: кожен наступний токен залежить від попередніх, тому кроки йдуть послідовно. KV cache зберігає keys і values попередніх токенів, тож prompt не перераховується. Тому TTFT росте з довжиною prompt, а загальний час — здебільшого з кількістю вихідних токенів.
why.en: Prefill computes attention for all prompt tokens in parallel on the GPU. Decoding is autoregressive: each next token depends on the previous ones, so the steps run in sequence. The KV cache keeps the keys and values of earlier tokens, so the prompt is not recomputed. TTFT grows with prompt length, while total time mostly grows with the number of output tokens.

#### 6

uk: Той самий текст українською коштує через API помітно більше, ніж англійською, і швидше заповнює context window. Чому?
en: The same text in Ukrainian costs noticeably more through the API than in English and fills the context window faster. Why?

- [ ] uk: Провайдери ставлять вищу ціну за токен для мов, відмінних від англійської
  en: Providers charge a higher per-token price for languages other than English
- [x] uk: Tokenizer навчено здебільшого на англійській, тож українські слова діляться на більше токенів
  en: The tokenizer was trained mostly on English text, so Ukrainian words split into more tokens
- [ ] uk: Кирилиця займає в UTF-8 по два байти, а ціна й ліміти рахуються в байтах, а не в токенах
  en: Cyrillic takes two bytes per character in UTF-8, and price and limits are counted in bytes, not tokens
- [ ] uk: Модель спершу перекладає запит англійською, і токени цього перекладу теж тарифікуються
  en: The model first translates the request into English, and the tokens of that translation are billed too

why.uk: BPE-подібні tokenizers зливають у токени часті послідовності з навчального корпусу. Для мов, яких там менше, слово розпадається на більше шматків, тож ціна, latency і заповнення контексту для того самого змісту вищі. Це варто враховувати в бюджеті і перевіряти лічильником токенів конкретної моделі.
why.en: BPE-style tokenizers merge frequent sequences from the training corpus into tokens. For languages that are less represented there, a word splits into more pieces, so price, latency and context use are higher for the same content. Budget for it and check with the specific model's token counter.

## Skill: ai-system-design

uk: AI system design
en: AI system design
requires: backend-api, docker-ci, llm-basics

### Description

uk: Проєктування AI-систем end-to-end: вимоги й оцінка навантаження (запити, токени, бюджет), компоненти (API, черги й воркери, сховища, vector store, LLM gateway), multi-tenancy та ізоляція даних, model routing і оптимізація вартості, надійність і спостережуваність. Типові задачі: ChatGPT-подібний застосунок, enterprise RAG-платформа, multi-tenant AI-сервіс, AI gateway і фоновий ingestion pipeline. Інженер має не лише реалізувати свою частину, а й обґрунтувати архітектуру, її trade-offs і межі масштабування.
en: Designing AI systems end to end: requirements and load estimates (requests, tokens, budget), components (API, queues and workers, storage, vector store, LLM gateway), multi-tenancy and data isolation, model routing and cost optimisation, reliability and observability. Typical problems: a ChatGPT-like application, an enterprise RAG platform, a multi-tenant AI service, an AI gateway and a background ingestion pipeline. An engineer must not only build their part but also justify the architecture, its trade-offs and its scaling limits.

### Sources

- [System Design Primer](https://github.com/donnemartin/system-design-primer)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/)
- [Made With ML](https://madewithml.com/)
- [OpenAI API documentation](https://developers.openai.com/api/docs/)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

### Tasks

- uk: Спроєктувати ChatGPT-подібний застосунок: діаграма компонентів, зберігання розмов, стрімінг через SSE, керування контекстом довгих розмов; оцінити запити й токени за хвилину та місячну вартість для 10 000 активних користувачів.
  en: Design a ChatGPT-like application: a component diagram, conversation storage, SSE streaming and context management for long conversations; estimate requests and tokens per minute and the monthly cost for 10,000 active users.
- uk: Спроєктувати enterprise RAG-платформу: ingestion з різних джерел, фільтрація за ACL під час retrieval, оновлення й видалення документів, відповіді з джерелами та eval якості; накреслити послідовність обробки одного запиту.
  en: Design an enterprise RAG platform: ingestion from several sources, ACL filtering at retrieval time, document updates and deletion, answers with sources and quality evals; draw the sequence of handling one query.
- uk: Для multi-tenant AI-сервісу порівняти спільний індекс з фільтром `tenant_id` і окремі індекси на tenant (ізоляція, вартість, видалення даних, квоти) та записати рішення як ADR.
  en: For a multi-tenant AI service, compare a shared index with a `tenant_id` filter against a separate index per tenant (isolation, cost, data deletion, quotas) and record the decision as an ADR.
- uk: Спроєктувати AI gateway: єдиний API для LLM-викликів з централізованими ключами, routing, quotas на tenant, fallback, логуванням і обліком вартості; описати, як він стрімить відповіді і що відбувається, коли падає сам gateway.
  en: Design an AI gateway: one API for LLM calls with centralised keys, routing, per-tenant quotas, fallback, logging and cost tracking; describe how it streams responses and what happens when the gateway itself fails.
- uk: Реалізувати прототип фонового ingestion pipeline з чергою в Redis: статуси задач, retries з backoff, dead-letter queue і idempotent обробка; перевірити, що kill воркера посеред документа не дає дублікатів chunks.
  en: Build a prototype background ingestion pipeline with a Redis queue: job statuses, retries with backoff, a dead-letter queue and idempotent processing; check that killing a worker mid-document leaves no duplicate chunks.
- uk: Спроєктувати model routing для однієї фічі (мала модель за замовчуванням, велика для складних запитів) і на eval-наборі порахувати економію та зміну якості.
  en: Design model routing for one feature (a small model by default, a large one for hard requests) and measure the savings and the quality change on an eval set.
- uk: Побудувати cost model однієї системи (вартість запиту з токенів і цін, розподіл за фічами) і запропонувати три оптимізації з оцінкою економії кожної.
  en: Build a cost model for one system (cost per request from tokens and prices, split by feature) and propose three optimisations with the estimated savings of each.

### Project

uk: Architecture review власної AI-системи (наприклад, enterprise knowledge assistant): design doc англійською з вимогами, оцінкою навантаження й вартості, діаграмою компонентів і послідовністю основного запиту; ADR щонайменше для трьох ключових рішень (vector store, multi-tenancy, model routing) з розглянутими альтернативами; робочий каркас, що підтверджує ці рішення: LLM gateway з quotas на tenant, routing і fallback, фоновий ingestion через чергу, tracing від API до LLM і бази; окремий розділ про обмеження, точки відмови і що зміниться при навантаженні в 10 разів більшому.
en: An architecture review of your own AI system (for example, an enterprise knowledge assistant): a design doc in English with requirements, load and cost estimates, a component diagram and the sequence of the main request; ADRs for at least three key decisions (vector store, multi-tenancy, model routing) with the alternatives considered; a working skeleton that backs those decisions: an LLM gateway with per-tenant quotas, routing and fallback, background ingestion through a queue, and tracing from the API to the LLM and the database; and a section on limitations, failure points and what changes at 10 times the load.

### Quiz: basic

#### 1

uk: Користувач завантажує PDF на 300 сторінок для індексації. Як має відповісти API?
en: A user uploads a 300-page PDF for indexing. How should the API respond?

- [ ] uk: Обробити файл синхронно в запиті і повернути 200 лише після індексації, щоб клієнт знав, що все готово
  en: Process the file synchronously and return 200 only after indexing, so the client knows it is done
- [x] uk: Зберегти файл, поставити задачу в чергу і повернути 202 з id задачі для перевірки статусу
  en: Store the file, enqueue a job and return 202 with a job id the client can poll for status
- [ ] uk: Запустити індексацію через `BackgroundTasks` у тому ж процесі й одразу повернути 200
  en: Start indexing with `BackgroundTasks` in the same process and return 200 right away
- [ ] uk: Відхилити файл з кодом 413 і попросити розбити його на частини до 10 сторінок
  en: Reject the file with a 413 and ask the user to split it into parts of up to 10 pages

why.uk: Довга обробка не має тримати HTTP-запит: timeout, повтори клієнта і рестарт процесу зламають її. Черга з окремими воркерами переживає рестарти, робить retries і дає статус. `BackgroundTasks` губить задачу, якщо процес API перезапуститься.
why.en: Long processing must not hold the HTTP request: timeouts, client retries and process restarts break it. A queue with separate workers survives restarts, retries and reports status. `BackgroundTasks` loses the job if the API process restarts.

#### 2

uk: В enterprise RAG-платформі кожен документ має права доступу. Де їх застосовувати?
en: In an enterprise RAG platform every document has access permissions. Where should they be enforced?

- [ ] uk: У `system` prompt, перелічивши документи, які користувачу не можна цитувати
  en: In the `system` prompt, by listing the documents the user may not quote
- [x] uk: Під час retrieval: фільтр за ACL і tenant до того, як chunks потраплять у prompt
  en: At retrieval: filter by ACL and tenant before any chunk reaches the prompt
- [ ] uk: Після генерації, перевіряючи текст відповіді на згадки закритих документів
  en: After generation, by scanning the answer text for mentions of restricted documents
- [ ] uk: В окремій fine-tuned моделі для кожного відділу, яка знає лише свої документи
  en: In a separate fine-tuned model per department that knows only its own documents

why.uk: Те, що потрапило в контекст, модель може переказати, тому закриті chunks не мають туди потрапляти взагалі. Фільтр додається в коді шару доступу до даних з ідентичності користувача, а не з тексту запиту.
why.en: Whatever reaches the context the model can repeat, so restricted chunks must never get there. The filter is added in data access code from the user's identity, not from the query text.

#### 3

uk: У multi-tenant AI-сервісі нічний batch одного клієнта вичерпує весь rate limit провайдера, і решта клієнтів отримують 429. Що це виправить?
en: In a multi-tenant AI service one customer's nightly batch uses up the provider's whole rate limit, and other customers get 429s. What fixes this?

- [ ] uk: Додати воркерів API, щоб запити інших клієнтів оброблялися швидше
  en: Add more API workers so other customers' requests are processed faster
- [ ] uk: Повторювати 429 для всіх клієнтів з довшим backoff, доки batch не закінчиться
  en: Retry 429s for all customers with a longer backoff until the batch is over
- [x] uk: Квоти на tenant у gateway і окрема черга з низьким пріоритетом для batch
  en: Per-tenant quotas in the gateway and a separate low-priority queue for batch
- [ ] uk: Спільний кеш відповідей для всіх tenants, щоб зменшити кількість викликів
  en: A response cache shared by all tenants to cut the number of provider calls

why.uk: Це проблема noisy neighbour: спільний ресурс (rate limit провайдера) треба ділити явно. Квоти на tenant обмежують одного клієнта, а batch-задачі йдуть через окрему чергу, що бере лише вільну ємність. Спільний кеш між tenants ще й ризикує витоком даних.
why.en: This is the noisy neighbour problem: a shared resource (the provider's rate limit) must be split explicitly. Per-tenant quotas cap one customer, and batch jobs go through a separate queue that only uses spare capacity. A cache shared across tenants also risks leaking data.

#### 4

uk: Яку задачу розвʼязує AI gateway між сервісами компанії та LLM-провайдерами?
en: What problem does an AI gateway between a company's services and LLM providers solve?

- [ ] uk: Хостить open-source моделі, щоб сервіси не залежали від зовнішніх провайдерів
  en: It hosts open-source models so services stop depending on external providers
- [x] uk: Централізує ключі, routing, quotas, fallback, логи й облік вартості LLM-викликів
  en: It centralises keys, routing, quotas, fallback, logs and cost tracking of LLM calls
- [ ] uk: Замінює vector database, зберігаючи embeddings усіх запитів для повторного використання
  en: It replaces the vector database by storing the embeddings of all requests for reuse
- [ ] uk: Автоматично покращує prompts сервісів, переписуючи їх перед відправкою в модель
  en: It automatically improves the services' prompts by rewriting them before the model sees them

why.uk: Без gateway кожна команда тримає власні ключі, retries і облік вартості, і їх неможливо контролювати централізовано. Gateway дає одну точку для політик, квот, routing, fallback і спостережуваності.
why.en: Without a gateway each team keeps its own keys, retries and cost tracking, and none of it can be controlled centrally. A gateway gives one place for policies, quotas, routing, fallback and observability.

#### 5

uk: Оцінка навантаження: 50 запитів за секунду, кожен ~3 000 input і ~500 output токенів. Що перевірити першим?
en: Load estimate: 50 requests per second, each with ~3,000 input and ~500 output tokens. What should be checked first?

- [ ] uk: Кількість CPU-ядер API-сервера, бо підрахунок і обробка токенів навантажують процесор
  en: The API server's CPU cores, because counting and processing tokens is CPU-heavy
- [x] uk: Ліміти провайдера: ~10,5 млн токенів і 3 000 запитів за хвилину для вашого tier
  en: Provider limits: ~10.5M tokens and 3,000 requests per minute for your tier
- [ ] uk: Розмір пулу зʼєднань PostgreSQL, бо кожен запит записує щось у базу
  en: The PostgreSQL connection pool size, since every request writes to the database
- [ ] uk: Пропускну здатність мережі, бо 50 запитів за секунду перевантажать канал
  en: The network bandwidth, since 50 requests per second will saturate the link

why.uk: 50 × 60 = 3 000 запитів і 50 × 3 500 × 60 ≈ 10,5 млн токенів за хвилину. Для async-сервісу, що чекає на мережу, вузьке місце майже завжди — ліміти RPM і TPM провайдера та бюджет, а не CPU чи мережа.
why.en: 50 × 60 = 3,000 requests and 50 × 3,500 × 60 ≈ 10.5M tokens per minute. For an async service that waits on the network, the bottleneck is almost always the provider's RPM and TPM limits and the budget, not CPU or bandwidth.

#### 6

uk: Місячний рахунок за LLM подвоївся. З чого почати оптимізацію вартості?
en: The monthly LLM bill has doubled. Where should cost optimisation start?

- [ ] uk: Перевести всі фічі на найдешевшу модель провайдера і порівняти рахунок за місяць
  en: Move every feature to the provider's cheapest model and compare next month's bill
- [ ] uk: Зменшити `max_tokens` удвічі для всіх запитів, бо вихідні токени найдорожчі
  en: Halve `max_tokens` on all requests, since output tokens are the most expensive
- [x] uk: Розкласти вартість за фічами й tenants з token usage і знайти найбільші статті
  en: Break the cost down by feature and tenant from token usage and find the top items
- [ ] uk: Увімкнути semantic cache для всіх endpoints, щоб скоротити кількість викликів
  en: Turn on a semantic cache for every endpoint to cut the number of calls

why.uk: Без розкладу витрат оптимізація наосліп: зазвичай кілька фіч або клієнтів дають більшість вартості. Потім для них обирають заходи (routing, caching, обрізання контексту) і перевіряють на eval, що якість не впала.
why.en: Without a cost breakdown optimisation is blind: usually a few features or customers make up most of the spend. Then you pick measures for them (routing, caching, context trimming) and check on evals that quality did not drop.

### Quiz: advanced

#### 1

uk: Multi-tenant RAG-сервіс: кілька тисяч малих клієнтів і кілька великих з вимогами compliance. Як організувати зберігання векторів?
en: A multi-tenant RAG service: a few thousand small customers and several large ones with compliance requirements. How should vector storage be organised?

- [ ] uk: Окрема база даних для кожного клієнта, бо лише фізична ізоляція безпечна
  en: A separate database per customer, because only physical isolation is safe
- [ ] uk: Один спільний індекс для всіх, а tenant визначати з тексту запиту користувача
  en: One shared index for everyone, with the tenant inferred from the user's query text
- [x] uk: Спільний індекс з примусовим `tenant_id` для малих, окремі індекси для великих
  en: Shared index with an enforced `tenant_id` for small ones, own index for large ones
- [ ] uk: Окремий індекс на кожен документ, щоб видалення документа не зачіпало інших
  en: A separate index per document, so deleting a document never affects the others

why.uk: Тисячі окремих баз дорого обслуговувати, а спільний індекс без примусового фільтра — ризик витоку. Гібрид: фільтр `tenant_id`, який додає код шару доступу до даних, для малих клієнтів і окремі індекси або namespaces для великих — з простішим видаленням даних і власними квотами.
why.en: Thousands of separate databases are expensive to run, and a shared index without an enforced filter risks leaks. The hybrid: a `tenant_id` filter added by data access code for small customers, and separate indexes or namespaces for large ones, with simpler data deletion and their own quotas.

#### 2

uk: Усі LLM-виклики компанії пустили через новий AI gateway. Який ризик архітектура має закрити насамперед?
en: All of the company's LLM calls now go through a new AI gateway. Which risk must the architecture address first?

- [x] uk: Gateway став критичним шляхом: потрібні репліки, мала latency і стрімінг без буферизації
  en: The gateway is on the critical path: it needs replicas, low overhead and unbuffered streaming
- [ ] uk: Провайдери блокують трафік з одного IP, тож gateway треба розподілити між кількома регіонами
  en: Providers block traffic coming from a single IP, so the gateway must be spread across regions
- [ ] uk: Gateway подвоює вартість токенів, бо кожен запит тарифікується двічі
  en: The gateway doubles the token cost, because every request is billed twice
- [ ] uk: Сервіси втрачають structured output, бо gateway змінює формат відповідей провайдера
  en: Services lose structured output, because the gateway changes the provider's response format

why.uk: Збій або повільність gateway тепер ламає всі AI-фічі одразу. Потрібні кілька реплік, timeouts і health checks, мінімальна обробка на шляху запиту і прозорий стрімінг: буферизація всієї відповіді знищує TTFT.
why.en: A failing or slow gateway now breaks every AI feature at once. It needs several replicas, timeouts and health checks, minimal work on the request path and transparent streaming: buffering the whole reply destroys TTFT.

#### 3

uk: Воркер ingestion падає посеред документа, задача повторюється, і в індексі зʼявляються дублікати chunks. Яке рішення правильне?
en: An ingestion worker crashes mid-document, the job is retried, and duplicate chunks appear in the index. What is the right fix?

- [ ] uk: Вимкнути retries і відправляти невдалі задачі в dead-letter queue на ручний розбір
  en: Disable retries and send failed jobs to a dead-letter queue for manual review
- [x] uk: Детерміновані id chunks з upsert, щоб повтор перезаписував, а не додавав
  en: Deterministic chunk ids with upsert, so a retry overwrites instead of adding
- [ ] uk: Раз на добу запускати дедуплікацію індексу за схожістю embeddings
  en: Run a nightly deduplication job over the index based on embedding similarity
- [ ] uk: Збільшити timeout воркера, щоб великі документи встигали обробитися за одну спробу
  en: Raise the worker timeout so large documents always finish within one attempt

why.uk: Retries неминучі (рестарти, падіння), тож обробка має бути idempotent. Id chunk з документа, версії й номера разом з upsert або заміною chunks документа в одній транзакції роблять повтор безпечним. DLQ потрібна для задач, що падають постійно, а не замість retries.
why.en: Retries are inevitable (restarts, crashes), so processing must be idempotent. A chunk id built from document, version and index, with upsert or replacing the document's chunks in one transaction, makes a retry safe. A DLQ is for jobs that fail repeatedly, not a replacement for retries.

#### 4

uk: Пропонують model routing: LLM-класифікатор вирішує, чи відправити запит малій чи великій моделі. Коли це виправдано?
en: Model routing is proposed: an LLM classifier decides whether a request goes to a small or a large model. When is it worth it?

- [ ] uk: Завжди, бо мала модель дешевша, а класифікація запиту майже нічого не коштує
  en: Always, because the small model is cheaper and classifying a request costs almost nothing
- [ ] uk: Лише якщо обидві моделі від одного провайдера, інакше формати відповідей не збігатимуться
  en: Only if both models come from one provider; otherwise the response formats will not match
- [x] uk: Коли eval показує, що економія на малій моделі перекриває ціну й latency роутера
  en: When evals show the small-model savings outweigh the router's own cost and latency
- [ ] uk: Коли велика модель перевантажена, бо routing передусім розвантажує провайдера
  en: When the large model is overloaded, since routing mainly takes load off the provider

why.uk: Роутер додає виклик, latency і власні помилки: запит, відправлений не туди, втрачає якість. Routing окупається, лише коли велика частка запитів справді проходить поріг якості на малій моделі, що перевіряють на eval-наборі й моніторять у production.
why.en: The router adds a call, latency and its own errors: a misrouted request loses quality. Routing pays off only when a large share of requests really meets the quality bar on the small model, which you verify on an eval set and monitor in production.

## Skill: algorithms

uk: Алгоритми та live coding на Python
en: Algorithms and live coding in Python
requires: python

### Description

uk: Структури даних і складність: Big-O за часом і памʼяттю, вартість операцій `list`, `dict`, `set`, `deque`, `heapq`, `bisect` і `collections` (`Counter`, `defaultdict`, `OrderedDict`). Базові патерни задач: two pointers, sliding window, hashing, BFS/DFS по графах і сітках, binary search по відповіді, heap для top-k, інтервали та простий dynamic programming. Ідіоми Python, що економлять час на співбесіді (`enumerate`, `zip`, comprehensions, `sorted` з `key`, генератори). Як проходить live coding раунд: уточнити умову, розібрати приклади, вголос почати з brute force, потім оптимізувати й перевірити крайові випадки. AI-flavoured задачі: cosine top-k, простий токенізатор, LRU cache, rate limiter, streaming chunker.
en: Data structures and complexity: Big-O in time and memory, the cost of operations on `list`, `dict`, `set`, `deque`, `heapq`, `bisect` and `collections` (`Counter`, `defaultdict`, `OrderedDict`). Core problem patterns: two pointers, sliding window, hashing, BFS/DFS over graphs and grids, binary search on the answer, a heap for top-k, intervals and simple dynamic programming. Python idioms that save time in an interview (`enumerate`, `zip`, comprehensions, `sorted` with `key`, generators). How a live coding round runs: clarify the problem, work through examples, start aloud with brute force, then optimise and test edge cases. AI-flavoured problems: cosine top-k, a simple tokenizer, an LRU cache, a rate limiter, a streaming chunker.

### Sources

- [Python wiki: TimeComplexity](https://wiki.python.org/moin/TimeComplexity)
- [Python docs: heapq](https://docs.python.org/3/library/heapq.html)
- [Python docs: collections](https://docs.python.org/3/library/collections.html)
- [Python docs: bisect](https://docs.python.org/3/library/bisect.html)
- [NeetCode: Roadmap](https://neetcode.io/roadmap)
- [Tech Interview Handbook: Coding interview prep](https://www.techinterviewhandbook.org/coding-interview-prep/)

### Tasks

- uk: Розвʼязати по 5 задач на кожен патерн (two pointers, sliding window, hashing, BFS/DFS, binary search, heap, intervals, DP) і для кожної записати складність за часом і памʼяттю в docstring.
  en: Solve 5 problems for each pattern (two pointers, sliding window, hashing, BFS/DFS, binary search, heap, intervals, DP) and record the time and memory complexity of each in its docstring.
- uk: Реалізувати cosine top-k для 100 000 векторів двома способами (сортування всіх scores і `heapq.nlargest`), виміряти час через `timeit` і пояснити різницю O(n log n) проти O(n log k).
  en: Implement cosine top-k over 100,000 vectors in two ways (sorting all scores and `heapq.nlargest`), measure the time with `timeit` and explain the O(n log n) versus O(n log k) difference.
- uk: Реалізувати LRU cache з `get`/`put` за O(1) на `OrderedDict` і окремо на `dict` з двозвʼязним списком; покрити тестами витіснення та оновлення наявного ключа.
  en: Implement an LRU cache with O(1) `get`/`put` on `OrderedDict` and separately on a `dict` with a doubly linked list; cover eviction and updating an existing key with tests.
- uk: Реалізувати rate limiter (sliding window log на `deque` і token bucket) з інжектованим годинником, щоб тести не залежали від реального часу.
  en: Implement a rate limiter (a sliding window log on a `deque` and a token bucket) with an injected clock so that tests do not depend on real time.
- uk: Написати генератор, що розбиває потік тексту на чанки до N токенів з overlap, не тримаючи весь документ у памʼяті; перевірити на файлі 1 GB, що памʼять не росте.
  en: Write a generator that splits a stream of text into chunks of up to N tokens with overlap without holding the whole document in memory; check on a 1 GB file that memory does not grow.
- uk: Провести 3 сесії з таймером на 45 хвилин з невідомою задачею, коментуючи рішення вголос англійською, і записати, де саме зайшли в глухий кут.
  en: Run 3 timed 45-minute sessions on an unseen problem, narrating the solution aloud in English, and write down exactly where you got stuck.

### Project

uk: Репозиторій для підготовки до live coding: (1) 60+ розвʼязаних задач, згрупованих за патернами, кожна з pytest-тестами на крайові випадки (порожній вхід, один елемент, дублікати, великі дані) і нотаткою про складність; (2) окремий модуль AI-flavoured задач (cosine top-k, токенізатор, LRU cache, rate limiter, streaming chunker) з тестами і бенчмарком; (3) README з шаблоном відповіді на раунді (уточнення, приклади, brute force, оптимізація, тести) і таблицею патернів з ознаками, за якими їх впізнати; (4) 5 mock-сесій по 45 хвилин з письмовими ретро: час до першого робочого рішення, пропущені крайові випадки та що змінено в підготовці.
en: A live coding preparation repository: (1) 60+ solved problems grouped by pattern, each with pytest tests for edge cases (empty input, one element, duplicates, large data) and a complexity note; (2) a separate module of AI-flavoured problems (cosine top-k, a tokenizer, an LRU cache, a rate limiter, a streaming chunker) with tests and a benchmark; (3) a README with an answer template for the round (clarify, examples, brute force, optimise, test) and a pattern table with the signals that identify each one; (4) 5 timed 45-minute mock sessions with written retros: time to the first working solution, missed edge cases and what changed in the preparation.

### Quiz: basic

#### 1

uk: Яка середня складність перевірки `x in s`, якщо `s` — це `set`, і якщо це `list`?
en: What is the average complexity of `x in s` when `s` is a `set`, and when it is a `list`?

- [ ] uk: O(log n) для `set` і O(n) для `list`
  en: O(log n) for a `set` and O(n) for a `list`
- [x] uk: O(1) для `set` і O(n) для `list`
  en: O(1) for a `set` and O(n) for a `list`
- [ ] uk: O(1) для обох, бо Python кешує результати пошуку
  en: O(1) for both, because Python caches lookup results
- [ ] uk: O(n) для обох, бо обидва перебирають елементи
  en: O(n) for both, because both scan the elements

why.uk: `set` і `dict` — hash tables: пошук у середньому O(1). `list` перебирає елементи по черзі, тож у циклі `if x in lst` легко отримати O(n²).
why.en: `set` and `dict` are hash tables: lookup is O(1) on average. A `list` scans elements one by one, so `if x in lst` inside a loop easily becomes O(n²).

#### 2

uk: Треба знайти 10 найбільших елементів з 10 мільйонів. Що найкраще підходить?
en: You need the 10 largest elements out of 10 million. What fits best?

- [ ] uk: Відсортувати весь список і взяти останні 10 елементів
  en: Sort the whole list and take the last 10 elements
- [ ] uk: Десять разів викликати `max` і видаляти знайдений елемент
  en: Call `max` ten times, removing the found element each time
- [ ] uk: Побудувати `set` і взяти з нього перші 10 елементів
  en: Build a `set` and take its first 10 elements
- [x] uk: `heapq.nlargest(10, items)` з купою розміру k
  en: `heapq.nlargest(10, items)` with a heap of size k

why.uk: Купа розміру k дає O(n log k) і O(k) памʼяті. Повне сортування — O(n log n), а `max` з видаленням — це 10 проходів плюс зсуви списку. `set` не впорядкований за значенням.
why.en: A heap of size k gives O(n log k) and O(k) memory. A full sort is O(n log n), and `max` with removal is 10 passes plus list shifts. A `set` is not ordered by value.

#### 3

uk: Чому для черги в BFS використовують `collections.deque`, а не `list`?
en: Why use `collections.deque` rather than a `list` as the queue in BFS?

- [x] uk: `popleft()` у `deque` — O(1), а `list.pop(0)` — O(n)
  en: `deque.popleft()` is O(1), while `list.pop(0)` is O(n)
- [ ] uk: `deque` автоматично прибирає вже відвідані вершини
  en: A `deque` removes already visited nodes automatically
- [ ] uk: `list` не може зберігати кортежі координат сітки
  en: A `list` cannot store tuples of grid coordinates
- [ ] uk: `deque` сортує елементи за відстанню до старту
  en: A `deque` sorts elements by distance from the start

why.uk: Видалення з початку `list` зсуває всі елементи, тож BFS стає квадратичним. `deque` додає і видаляє з обох кінців за O(1). Відвідані вершини все одно треба тримати в окремому `set`.
why.en: Removing from the front of a `list` shifts every element, so BFS becomes quadratic. A `deque` appends and pops at both ends in O(1). Visited nodes still have to be kept in a separate `set`.

#### 4

uk: Яку ознаку в умові найчастіше закриває sliding window?
en: Which signal in a problem statement is most often solved with a sliding window?

- [ ] uk: Знайти шлях між двома вершинами графа
  en: Find a path between two nodes of a graph
- [ ] uk: Порахувати кількість способів скласти задану суму з набору монет
  en: Count the number of ways to make a given sum from a set of coins
- [x] uk: Найкращий неперервний підмасив або підрядок з умовою
  en: The best contiguous subarray or substring under a condition
- [ ] uk: Знайти елемент у відсортованому масиві
  en: Find an element in a sorted array

why.uk: Вікно рухає праву межу, а ліву зсуває, коли умова порушена, тож кожен елемент входить і виходить один раз: O(n) замість O(n²). Шлях у графі — BFS/DFS, кількість способів — DP, пошук у відсортованому — binary search.
why.en: The window advances the right edge and moves the left edge when the condition breaks, so each element enters and leaves once: O(n) instead of O(n²). A graph path is BFS/DFS, counting ways is DP, and a sorted lookup is binary search.

#### 5

uk: Як почати live coding раунд після того, як прочитали умову?
en: How do you start a live coding round after reading the problem?

- [ ] uk: Одразу писати оптимальне рішення, щоб встигнути з тестами
  en: Start writing the optimal solution right away to leave time for tests
- [x] uk: Уточнити вхід, обмеження й крайові випадки та пройти приклад
  en: Clarify the input, constraints and edge cases, and walk through an example
- [ ] uk: Мовчки подумати кілька хвилин, щоб не показати помилкових ідей
  en: Think silently for a few minutes so as not to show wrong ideas
- [ ] uk: Одразу спитати інтервʼюера, який алгоритм і складність він очікує
  en: Ask the interviewer up front which algorithm and complexity they expect

why.uk: Інтервʼюер оцінює і процес: уточнення розміру даних, дублікатів і порожнього входу часто підказує патерн і рятує від розвʼязання не тієї задачі. Далі — brute force вголос, оптимізація і тести.
why.en: The interviewer grades the process too: clarifying data size, duplicates and empty input often hints at the pattern and saves you from solving the wrong problem. Then comes brute force aloud, optimisation and tests.

#### 6

uk: Що дає `bisect.bisect_left(a, x)` для відсортованого списку `a`?
en: What does `bisect.bisect_left(a, x)` return for a sorted list `a`?

- [ ] uk: Індекс першого елемента, що строго більший за `x`, за O(n)
  en: The index of the first element strictly greater than `x`, in O(n)
- [ ] uk: `True`, якщо `x` є в списку, інакше `False`
  en: `True` if `x` is in the list, otherwise `False`
- [ ] uk: Новий відсортований список з уже вставленим `x`
  en: A new sorted list with `x` already inserted
- [x] uk: Позицію вставки `x` зліва від рівних, за O(log n)
  en: The insertion point of `x`, left of equal items, in O(log n)

why.uk: `bisect_left` — це binary search: повертає першу позицію, де `a[i] >= x`. `bisect_right` дає позицію після рівних, а `insort` вставляє, але сама вставка в `list` — O(n).
why.en: `bisect_left` is a binary search: it returns the first position where `a[i] >= x`. `bisect_right` gives the position after equal items, and `insort` inserts, but the insertion into a `list` itself is O(n).

### Quiz: advanced

#### 1

uk: На раунді ви за 10 хвилин написали brute force O(n²), а n до 10⁵. До кінця лишилося 25 хвилин. Що робити?
en: In the round you wrote an O(n²) brute force in 10 minutes, and n is up to 10⁵. 25 minutes are left. What do you do?

- [ ] uk: Здати brute force, бо працююче рішення важливіше за швидке
  en: Submit the brute force, since a working solution beats a fast one
- [ ] uk: Стерти його й одразу писати оптимізацію з нуля
  en: Delete it and immediately write the optimisation from scratch
- [x] uk: Назвати вузьке місце, запропонувати O(n log n) і переписати
  en: Name the bottleneck, propose O(n log n) and rewrite it
- [ ] uk: Додати кеш результатів, щоб повтори не рахувалися
  en: Add a result cache so that repeated work is skipped

why.uk: 10¹⁰ операцій не вкладуться в ліміт, тож brute force — лише опора для тестів. Сильний кандидат пояснює, яка частина квадратична (вкладений пошук), і замінює її на hash map, сортування чи heap, залишаючи brute force для звірки.
why.en: 10¹⁰ operations will not fit the limit, so the brute force is only a reference for tests. A strong candidate explains which part is quadratic (the nested search) and replaces it with a hash map, sorting or a heap, keeping the brute force to cross-check.

#### 2

uk: Rate limiter на `deque` з timestamp-ами проходить тести локально, але в production один API-ключ робить 50 000 запитів за вікно. Що погано в рішенні?
en: A rate limiter on a `deque` of timestamps passes tests locally, but in production one API key makes 50,000 requests per window. What is wrong with the design?

- [ ] uk: `deque` не потокобезпечний, тому лічильник іноді губить запити
  en: `deque` is not thread-safe, so the counter sometimes loses requests
- [x] uk: Памʼять і час очищення ростуть з лімітом; краще token bucket
  en: Memory and cleanup grow with the limit; a token bucket is better
- [ ] uk: Timestamp-и в секундах занадто грубі для вікна в одну хвилину
  en: Timestamps in seconds are too coarse for a one-minute window
- [ ] uk: Для кожного ключа треба окремий процес, щоб вікна не змішувалися
  en: Each key needs its own process so that windows do not mix

why.uk: Sliding window log зберігає кожен запит, тож на великий ліміт це 50 000 записів на ключ. Token bucket тримає два числа (токени й час оновлення) і дає O(1) памʼяті. У кількох процесах стан однаково треба виносити, наприклад у Redis.
why.en: A sliding window log stores every request, so a large limit means 50,000 entries per key. A token bucket keeps two numbers (tokens and last refill time) and uses O(1) memory. Across several processes the state has to move out anyway, for example into Redis.

#### 3

uk: Задача: знайти мінімальну місткість чанка, щоб документ з речень відомої довжини вмістився в k чанків без розриву речень. Який підхід найкращий?
en: Problem: find the minimal chunk capacity so that a document of sentences with known lengths fits into k chunks without splitting sentences. Which approach is best?

- [x] uk: Binary search по місткості з жадібною перевіркою за O(n)
  en: Binary search on the capacity with a greedy O(n) check
- [ ] uk: Перебрати всі способи розбиття і вибрати найкращий
  en: Enumerate every way to split and pick the best one
- [ ] uk: Відсортувати речення за довжиною і роздавати їх по черзі в k чанків
  en: Sort sentences by length and deal them out to the k chunks in turn
- [ ] uk: Взяти середню довжину речення, помножену на n/k
  en: Take the average sentence length multiplied by n/k

why.uk: Перевірка «чи вміщається в k чанків при місткості C» монотонна, тож binary search по C від max(довжина) до суми дає O(n log S). Сортування ламає порядок речень, а середнє не гарантує, що кожен чанк вміститься.
why.en: The check "does it fit into k chunks with capacity C" is monotonic, so a binary search on C from max(length) to the sum gives O(n log S). Sorting breaks the sentence order, and the average does not guarantee that each chunk fits.

#### 4

uk: Ви реалізували LRU cache на `dict` і `list` (`list.remove` при кожному `get`). Інтервʼюер питає про складність і production. Що відповісти?
en: You implemented an LRU cache with a `dict` and a `list` (`list.remove` on every `get`). The interviewer asks about complexity and production. What do you answer?

- [ ] uk: Усе O(1), бо `dict` дає O(1) пошук ключа
  en: Everything is O(1), because `dict` gives O(1) key lookup
- [ ] uk: Складність прийнятна, бо кеш зазвичай малий
  en: The complexity is fine because caches are usually small
- [ ] uk: Треба замінити `list` на `set`, щоб видалення стало O(1)
  en: Replace the `list` with a `set` so that removal becomes O(1)
- [x] uk: `get` — O(n) через `list.remove`; потрібен `OrderedDict`
  en: `get` is O(n) due to `list.remove`; an `OrderedDict` is needed

why.uk: Пошук у `dict` — O(1), але оновлення порядку через `list.remove` — O(n). `OrderedDict.move_to_end` і `popitem(last=False)` дають O(1), а для готового рішення є `functools.lru_cache`. `set` не зберігає порядок використання.
why.en: The `dict` lookup is O(1), but updating the order with `list.remove` is O(n). `OrderedDict.move_to_end` and `popitem(last=False)` give O(1), and `functools.lru_cache` is the ready-made option. A `set` does not keep the usage order.

## Skill: interview-prep

uk: Підготовка до співбесід AI Engineer
en: AI Engineer interview preparation
requires: ai-system-design

### Description

uk: Типовий цикл співбесід на AI Engineer: recruiter screen, live coding, питання з основ LLM і ML, AI system design, take-home, глибокий розбір власного проєкту та behavioral. Фреймворк відповіді на AI system design: вимоги й метрики успіху, простий baseline, дані, вибір retrieval і моделі, eval, latency і вартість, режими збоїв і rollout. Behavioral-історії за STAR з конкретними цифрами й власною роллю, подача переходу з Ruby backend в AI як переваги (production, дані, надійність). Гігієна take-home: time box, README з trade-offs, тести, чесний опис обмежень. Питання до роботодавця про AI-практики команди та порівняння офферів.
en: The typical AI Engineer interview loop: recruiter screen, live coding, LLM and ML fundamentals, AI system design, a take-home, a deep-dive into your own project, and behavioral. An answer framework for AI system design: requirements and success metrics, a simple baseline, data, retrieval and model choice, eval, latency and cost, failure modes and rollout. Behavioral stories in STAR form with concrete numbers and your own role, and presenting the move from Ruby backend to AI as a strength (production, data, reliability). Take-home hygiene: a time box, a README with trade-offs, tests, an honest account of limitations. Questions to ask the employer about the team's AI practices, and comparing offers.

### Sources

- [Tech Interview Handbook: Behavioral interviews](https://www.techinterviewhandbook.org/behavioral-interview/)
- [Tech Interview Handbook: System design](https://www.techinterviewhandbook.org/system-design/)
- [Tech Interview Handbook: Negotiation](https://www.techinterviewhandbook.org/negotiation/)
- [Chip Huyen: Introduction to Machine Learning Interviews](https://huyenchip.com/ml-interviews-book/)
- [Alexey Grigorev: AI Engineering Field Guide](https://github.com/alexeygrigorev/ai-engineering-field-guide)

### Tasks

- uk: Написати 6 STAR-історій з досвіду backend-розробки (складний інцидент, конфлікт, рішення з неповними даними, менторство, провал, вплив на бізнес) з цифрами й чітким «що зробив я».
  en: Write 6 STAR stories from your backend career (a hard incident, a conflict, a decision with incomplete data, mentoring, a failure, business impact) with numbers and a clear "what I did".
- uk: Для кожного портфоліо-проєкту підготувати 2-хвилинний pitch і 15-хвилинний deep-dive: архітектура, ключові trade-offs, метрики eval, що зробили б інакше.
  en: For each portfolio project, prepare a 2-minute pitch and a 15-minute deep-dive: architecture, key trade-offs, eval metrics, what you would do differently.
- uk: Провести 3 mock-сесії AI system design по 45 хвилин з таймером і оцінити кожну за рубрикою: вимоги, baseline, eval, вартість, збої, rollout.
  en: Run 3 timed 45-minute AI system design mocks and grade each against a rubric: requirements, baseline, eval, cost, failure modes, rollout.
- uk: Виконати один take-home з публічного прикладу за суворий time box 4 години: README з trade-offs і обмеженнями, тести, інструкція запуску однією командою.
  en: Do one take-home from a public example under a strict 4-hour time box: a README with trade-offs and limitations, tests, a one-command run.
- uk: Записати відео mock-інтервʼю англійською (питання з основ LLM і розбір проєкту), переглянути й виписати місця з нечіткими або надто довгими відповідями.
  en: Record a mock interview in English (LLM fundamentals and a project walkthrough), watch it back and list the answers that were unclear or too long.
- uk: Скласти список з 10 питань до роботодавця (eval, як міряють якість у production, доступ до даних, бюджет на inference) і таблицю для порівняння офферів.
  en: Compile 10 questions for the employer (eval, how quality is measured in production, data access, inference budget) and a table for comparing offers.

### Project

uk: Interview kit у репозиторії чи документі: (1) 6+ STAR-історій і pitch переходу з Ruby в AI на 1 хвилину; (2) deep-dive для кожного портфоліо-проєкту з діаграмою, trade-offs і цифрами eval, latency та вартості; (3) нотатки AI system design для 5 класичних задач (RAG над документами компанії, support agent, LLM gateway, витяг даних з документів, рекомендації з LLM) за єдиним фреймворком; (4) банк із 50+ питань з основ LLM, RAG, eval і агентів з короткими відповідями, і щонайменше 3 mock-інтервʼю з людьми з письмовим feedback та зафіксованим покращенням між першим і останнім.
en: An interview kit in a repository or document: (1) 6+ STAR stories and a 1-minute pitch of the move from Ruby to AI; (2) a deep-dive for every portfolio project with a diagram, trade-offs and eval, latency and cost numbers; (3) AI system design notes for 5 classic prompts (RAG over company documents, a support agent, an LLM gateway, document data extraction, recommendations with LLMs) following one framework; (4) a bank of 50+ questions on LLM fundamentals, RAG, eval and agents with short answers, and at least 3 mock interviews with people, with written feedback and a recorded improvement from the first to the last.

### Quiz: basic

#### 1

uk: З чого почати відповідь на AI system design задачу «зробіть асистента для підтримки»?
en: How do you start an answer to the AI system design prompt "build a support assistant"?

- [ ] uk: Обрати найкращу модель і vector DB, щоб задати рамки дизайну
  en: Pick the best model and vector DB to frame the design
- [x] uk: Уточнити користувачів, обсяги, метрики успіху та обмеження
  en: Clarify users, volumes, success metrics and constraints
- [ ] uk: Намалювати multi-agent архітектуру з окремими ролями
  en: Draw a multi-agent architecture with separate roles
- [ ] uk: Описати, як дотренувати модель на історії тікетів
  en: Describe how to fine-tune a model on the ticket history

why.uk: Без вимог не зрозуміло, що оптимізувати: частку автоматично закритих тікетів, точність, latency чи вартість. Вибір моделі, RAG чи fine-tuning випливає з них, а не навпаки.
why.en: Without requirements it is unclear what to optimise: the share of tickets resolved automatically, accuracy, latency or cost. The choice of model, RAG or fine-tuning follows from them, not the other way round.

#### 2

uk: Що означає R у STAR-історії і чому це важливо?
en: What does the R in a STAR story stand for, and why does it matter?

- [ ] uk: Role: яку посаду ви займали в команді на той момент
  en: Role: which position you held in the team at the time
- [ ] uk: Reason: чому компанія взагалі взялася за цей проєкт
  en: Reason: why the company took on the project at all
- [x] uk: Result: вимірюваний підсумок ваших дій
  en: Result: the measurable outcome of your actions
- [ ] uk: Risk: що могло піти не так і як ви це оцінили
  en: Risk: what could go wrong and how you assessed it

why.uk: Situation, Task, Action, Result. Результат з цифрами (latency впала з 800 до 200 мс, інцидентів стало менше вдвічі) робить історію перевірною, а Action має описувати саме ваші дії, а не команди.
why.en: Situation, Task, Action, Result. A result with numbers (latency dropped from 800 to 200 ms, incidents halved) makes the story verifiable, and Action should describe your own actions rather than the team's.

#### 3

uk: Як найкраще подати перехід з Ruby backend в AI Engineering на співбесіді?
en: How is the move from Ruby backend to AI Engineering best presented in an interview?

- [ ] uk: Не згадувати Ruby, щоб не виглядати не-Python розробником
  en: Avoid mentioning Ruby so as not to look like a non-Python developer
- [ ] uk: Наголосити, що мова не важлива, бо LLM пише код замість вас
  en: Stress that the language does not matter because the LLM writes the code
- [ ] uk: Вибачитися за брак досвіду і попросити розглянути вас на junior-позицію
  en: Apologise for the lack of experience and ask to be considered for a junior position
- [x] uk: Як перевагу: production, дані й надійність, підкріплені AI-проєктами
  en: As a strength: production, data and reliability, backed by AI projects

why.uk: Багато AI-систем ламаються саме на інженерії: черги, ретраї, бази, observability. Досвід Senior backend плюс портфоліо з eval і метриками показує, що ви доведете AI-фічу до production, а не лише до демо.
why.en: Many AI systems fail on the engineering: queues, retries, databases, observability. Senior backend experience plus a portfolio with evals and metrics shows you can take an AI feature to production, not just to a demo.

#### 4

uk: Take-home розраховано на 4 години, але ви бачите ще багато покращень. Що правильно?
en: A take-home is scoped at 4 hours, but you see many more improvements. What is right?

- [x] uk: Дотриматися time box і описати в README, що зробили б далі
  en: Keep the time box and describe in the README what you would do next
- [ ] uk: Працювати ще кілька днів, щоб здати максимально повне рішення
  en: Work a few more days to hand in the most complete solution
- [ ] uk: Здати якомога раніше без тестів, щоб показати швидкість
  en: Hand in as early as possible without tests to show speed
- [ ] uk: Додати кілька додаткових фреймворків, щоб показати широту ваших знань
  en: Add several extra frameworks to show the breadth of your knowledge

why.uk: Оцінюють судження: що ви обрали зробити за обмежений час, тести, зрозумілий запуск і чесні trade-offs. Розділ «що далі» показує, що ви бачите покращення, не ламаючи умову задачі.
why.en: The judgement is what is graded: what you chose to do within limited time, tests, an easy run and honest trade-offs. A "next steps" section shows you see the improvements without breaking the task's terms.

#### 5

uk: Яке питання до роботодавця найкраще показує, як команда працює з AI-фічами?
en: Which question to the employer best reveals how the team works on AI features?

- [ ] uk: Яку модель і якого провайдера ви використовуєте в production зараз?
  en: Which model and provider do you use in production right now?
- [ ] uk: Чи можна працювати віддалено кілька днів на тиждень?
  en: Can I work remotely a few days a week?
- [x] uk: Як ви вимірюєте якість AI-фічі перед релізом і після?
  en: How do you measure an AI feature's quality before and after release?
- [ ] uk: Скільки GPU компанія має в наявності для експериментів команди?
  en: How many GPUs does the company have available for team experiments?

why.uk: Відповідь показує зрілість: є eval-набори, online-метрики й процес регресій, чи якість оцінюють «на око». Назва моделі змінюється щокварталу й мало говорить про роботу.
why.en: The answer shows maturity: whether there are eval sets, online metrics and a regression process, or quality is judged by eye. The model name changes every quarter and says little about the work.

#### 6

uk: Інтервʼюер на deep-dive питає: «Чому ви обрали pgvector, а не окрему vector DB?». Яка відповідь найсильніша?
en: In a deep-dive the interviewer asks: "Why did you choose pgvector over a dedicated vector DB?". Which answer is strongest?

- [ ] uk: Так було в туторіалі, за яким я будував проєкт
  en: That is what the tutorial I followed used
- [ ] uk: pgvector найшвидший з усіх варіантів за будь-яких обсягів даних
  en: pgvector is the fastest of all the options at any data volume
- [ ] uk: Окремі vector DB вже застаріли і їх ніхто не використовує
  en: Dedicated vector DBs are outdated and no one uses them
- [x] uk: Обсяг і вимоги, чим заплатили й коли варто мігрувати
  en: The volume and requirements, the cost paid, and when to migrate

why.uk: Deep-dive перевіряє, чи рішення свідоме: контекст (мільйон векторів, транзакції з даними, одна база в інфраструктурі), ціна (менше можливостей масштабування) і поріг, коли ви б змінили вибір.
why.en: A deep-dive checks whether the decision was deliberate: the context (a million vectors, transactions with the data, one database in the stack), the cost (less room to scale) and the threshold at which you would change the choice.

### Quiz: advanced

#### 1

uk: На AI system design ви 30 хвилин з 45 описували ingestion і chunking, і не встигли до eval та вартості. Як треба було розподілити час?
en: In an AI system design round you spent 30 of 45 minutes on ingestion and chunking and never reached eval and cost. How should the time have been split?

- [ ] uk: Так само, бо якість даних визначає все інше в системі
  en: The same, since data quality determines everything else
- [x] uk: Спершу end-to-end ескіз, далі глибше там, де просить інтервʼюер
  en: An end-to-end sketch first, then depth where the interviewer asks
- [ ] uk: Почати з eval і вартості, а архітектуру описати наприкінці
  en: Start with eval and cost and describe the architecture at the end
- [ ] uk: Пропустити вимоги, щоб лишити достатньо часу на всі компоненти
  en: Skip the requirements to leave enough time to cover every component

why.uk: Рубрика зазвичай покриває весь цикл: вимоги, архітектура, eval, latency і вартість, збої, rollout. Короткий наскрізний дизайн за 10–15 хвилин дає інтервʼюеру вибрати, куди копати, і не лишає пустих розділів.
why.en: The rubric usually covers the whole cycle: requirements, architecture, eval, latency and cost, failure modes, rollout. A short end-to-end design in 10–15 minutes lets the interviewer choose where to dig and leaves no section empty.

#### 2

uk: Інтервʼюер питає: «Ваш RAG дав 92% на eval. Наскільки ви довіряєте цьому числу?». Яка відповідь показує Middle+ рівень?
en: The interviewer asks: "Your RAG scored 92% on eval. How much do you trust that number?". Which answer shows a Middle+ level?

- [ ] uk: Повністю, бо eval прогнали автоматично на всьому наборі
  en: Fully, because the eval ran automatically over the whole set
- [ ] uk: Не довіряю, бо LLM-as-judge принципово ненадійний метод
  en: I do not, because LLM-as-judge is fundamentally unreliable
- [x] uk: Розмір і походження набору, згода judge з людьми, похибка
  en: Set size and origin, judge-human agreement, a confidence interval
- [ ] uk: Довіряю, бо результат кращий, ніж у свіжих статтях і бенчмарках на цю тему
  en: I trust it because it beats the results reported in recent papers on the topic

why.uk: 92% на 50 синтетичних питаннях і на 500 реальних запитах — різні речі. Сильна відповідь називає, звідки набір, як judge звірено з людською розміткою, похибку і де число може не переноситися на production.
why.en: 92% on 50 synthetic questions and on 500 real queries are different things. A strong answer names where the set came from, how the judge was checked against human labels, the error margin and where the number may not carry over to production.

#### 3

uk: Два оффери: A платить на 15% більше, але AI-фіча там — демо без eval і даних; B — менше, але є eval-інфраструктура і production-трафік. Ви на старті кар'єри в AI. Як порівнювати?
en: Two offers: A pays 15% more, but its AI feature is a demo without eval or data; B pays less but has eval infrastructure and production traffic. You are early in your AI career. How do you compare?

- [ ] uk: Обрати A, бо зарплата — єдиний обʼєктивний критерій
  en: Choose A, since pay is the only objective criterion
- [ ] uk: Обрати той, де більше відомих AI-фреймворків у стеку
  en: Choose the one with more well-known AI frameworks in the stack
- [ ] uk: Відмовити обом і чекати офферу від компанії з гучнішою назвою
  en: Decline both and wait for an offer from a company with a bigger name
- [x] uk: Зважити гроші проти того, що дасть досвід для наступного кроку
  en: Weigh the money against what the experience gives next

why.uk: На початку зміни ролі досвід з реальними даними, eval і production часто вартує більше за різницю в зарплаті, бо визначає наступний оффер. Рішення варто прописати таблицею: гроші, задачі, ментори, ризики.
why.en: Early in a role change, experience with real data, evals and production is often worth more than the pay gap, because it shapes the next offer. Write the decision down as a table: money, work, mentors, risks.

#### 4

uk: На behavioral питанні «розкажіть про провал» ви маєте історію, де через ваш деплой впав production на 2 години. Як її подати?
en: For the behavioral question "tell me about a failure" you have a story where your deploy took production down for 2 hours. How do you present it?

- [x] uk: Чесно: ваша частка провини, відновлення, зміна в процесі
  en: Honestly: your share of the blame, the recovery, the process change
- [ ] uk: Обрати іншу історію, де провал був з вини іншої команди
  en: Pick another story where the failure was another team's fault
- [ ] uk: Розповісти коротко і швидко перейти до успішних проєктів
  en: Tell it briefly and move on quickly to successful projects
- [ ] uk: Пояснити, що інцидент стався через погані процеси в компанії
  en: Explain that the incident happened because of poor company processes

why.uk: Питання перевіряє ownership і навчання. Сильна відповідь бере відповідальність, показує дії під тиском і конкретну системну зміну (canary, feature flags, postmortem), а не перекладає провину.
why.en: The question tests ownership and learning. A strong answer takes responsibility, shows actions under pressure and a concrete systemic change (canary, feature flags, a postmortem) rather than shifting blame.
