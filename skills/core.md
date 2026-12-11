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
- uk: Перенести обробку після завантаження з `BackgroundTasks` у воркер Celery (або Taskiq чи arq, який зараз у maintenance mode) з Redis: retries з backoff, idempotency key, endpoint статусу задачі; показати, що після перезапуску API-процесу задача не губиться.
  en: Move post-upload processing from `BackgroundTasks` into a Celery (or Taskiq, or arq, which is now in maintenance mode) worker with Redis: retries with backoff, an idempotency key and a job status endpoint; show that the job is not lost when the API process restarts.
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

## Skill: api-design

uk: Дизайн API: REST, gRPC і GraphQL
en: API design: REST, gRPC and GraphQL
requires: backend-api

### Description

uk: Як спроєктувати контракт між сервісами й клієнтами і вибрати для нього стиль. REST: ресурси, семантика HTTP-методів і статус-кодів, cursor-пагінація, версіонування і deprecation, `Idempotency-Key`, асинхронні операції через 202 Accepted, помилки у форматі RFC 9457, ETag і optimistic concurrency. gRPC: protobuf і генерація коду, unary і streaming виклики, deadlines і cancellation, status codes, interceptors, еволюція схеми без breaking changes. GraphQL: схема і resolvers, проблема N+1 і DataLoader, mutations і помилки як типи, subscriptions, захист від дорогих запитів. А також SSE, WebSocket і webhooks з підписом. Для AI-систем це публічні API з довгими й дорогими операціями, внутрішні streaming-виклики моделей і BFF для фронтенду.
en: How to design the contract between services and clients and choose a style for it. REST: resources, HTTP method and status code semantics, cursor pagination, versioning and deprecation, `Idempotency-Key`, async operations through 202 Accepted, RFC 9457 errors, ETags and optimistic concurrency. gRPC: protobuf and code generation, unary and streaming calls, deadlines and cancellation, status codes, interceptors, schema evolution without breaking changes. GraphQL: schema and resolvers, the N+1 problem and DataLoader, mutations and errors as types, subscriptions, protection against expensive queries. Plus SSE, WebSocket and signed webhooks. In AI systems this means public APIs with long, expensive operations, internal streaming model calls and a BFF for the frontend.

### Sources

- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 9457: Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457)
- [Google Cloud API Design Guide](https://cloud.google.com/apis/design)
- [Microsoft REST API Guidelines](https://github.com/microsoft/api-guidelines)
- [Stripe: Idempotent requests](https://docs.stripe.com/api/idempotent_requests)
- [gRPC: Core concepts](https://grpc.io/docs/what-is-grpc/core-concepts/)
- [gRPC: Python basics tutorial](https://grpc.io/docs/languages/python/basics/)
- [gRPC: Deadlines](https://grpc.io/docs/guides/deadlines/)
- [Protocol Buffers: Language Guide (proto3)](https://protobuf.dev/programming-guides/proto3/)
- [Buf documentation](https://buf.build/docs/)
- [GraphQL: Learn](https://graphql.org/learn/)
- [Strawberry GraphQL](https://strawberry.rocks/docs)
- [Strawberry: DataLoaders](https://strawberry.rocks/docs/guides/dataloaders)
- [MDN: Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Standard Webhooks](https://www.standardwebhooks.com/)

### Tasks

- uk: Спроєктувати REST-ресурси для документів і колекцій спершу як OpenAPI-схему: іменники у множині, вкладеність не глибше одного рівня, 201 з `Location`, 204, 404, 409 і 422 там, де вони доречні.
  en: Design REST resources for documents and collections as an OpenAPI schema first: plural nouns, nesting no deeper than one level, and 201 with `Location`, 204, 404, 409 and 422 where they fit.
- uk: Реалізувати cursor-пагінацію (keyset) з непрозорим `next_cursor`, фільтрами і сортуванням; показати, що offset-пагінація дає дублікати й пропуски, коли під час гортання додаються рядки.
  en: Implement cursor (keyset) pagination with an opaque `next_cursor`, filters and sorting; show that offset pagination produces duplicates and gaps when rows are inserted while paging.
- uk: Додати заголовок `Idempotency-Key` до `POST /generations`: зберігати ключ, хеш запиту і відповідь; повтор повертає ту саму відповідь без нового LLM-виклику, а той самий ключ з іншим тілом дає 422.
  en: Add an `Idempotency-Key` header to `POST /generations`: store the key, a request hash and the response; a retry returns the same response without a new LLM call, and the same key with a different body gives a 422.
- uk: Зробити довгу операцію асинхронною: `POST` повертає 202 Accepted з `Location` на `/jobs/{id}`, а статус задачі віддається з підказкою інтервалу опитування (поле `poll_interval` у тілі; `Retry-After` на 200 — лише домовленість, а не семантика RFC 9110).
  en: Make a long operation async: `POST` returns 202 Accepted with a `Location` pointing at `/jobs/{id}`, and the job status is served with a polling-interval hint (a `poll_interval` body field; `Retry-After` on a 200 is only a convention, not RFC 9110 semantics).
- uk: Перевести помилки на RFC 9457 (`application/problem+json` з `type`, `title`, `status`, `detail`, `instance`) з request id і без внутрішніх деталей.
  en: Move errors to RFC 9457 (`application/problem+json` with `type`, `title`, `status`, `detail`, `instance`) with a request id and no internal details.
- uk: Додати `ETag` до `GET /documents/{id}`: `If-None-Match` дає 304, а `PATCH` з `If-Match` на застарілій версії дає 412 замість тихого перезапису.
  en: Add an `ETag` to `GET /documents/{id}`: `If-None-Match` gives a 304, and a `PATCH` with a stale `If-Match` gives a 412 instead of a silent overwrite.
- uk: Зробити breaking change у `/v2`, залишивши `/v1` робочим із заголовками `Deprecation` і `Sunset`, і записати правила, які зміни сумісні, а які ні.
  en: Make a breaking change in `/v2`, keep `/v1` working with `Deprecation` and `Sunset` headers, and write down which changes are compatible and which are not.
- uk: Описати `.proto` для `DocumentService` з unary `GetDocument` і server-streaming `Summarize`, що стрімить токени; згенерувати код через `grpcio-tools` і написати async-сервер (`grpc.aio`) і клієнт.
  en: Write a `.proto` for a `DocumentService` with a unary `GetDocument` and a server-streaming `Summarize` that streams tokens; generate code with `grpcio-tools` and write an async server (`grpc.aio`) and client.
- uk: Додати в gRPC deadlines і cancellation (сервер зупиняє LLM-виклик, коли клієнт скасував запит), мапінг доменних помилок на `NOT_FOUND`, `INVALID_ARGUMENT`, `RESOURCE_EXHAUSTED` і `UNAVAILABLE`, а також interceptor для auth metadata і логування.
  en: Add deadlines and cancellation to gRPC (the server stops the LLM call when the client cancels), map domain errors to `NOT_FOUND`, `INVALID_ARGUMENT`, `RESOURCE_EXHAUSTED` and `UNAVAILABLE`, and add an interceptor for auth metadata and logging.
- uk: Розвинути `.proto`: додати поле, видалити інше з `reserved`, і запустити `buf breaking` у CI так, щоб він ловив несумісну зміну.
  en: Evolve the `.proto`: add a field, remove another with `reserved`, and run `buf breaking` in CI so it catches an incompatible change.
- uk: Підняти GraphQL на Strawberry поруч із FastAPI з типами `Document`, `Chunk` і `Conversation`; показати N+1 у SQL-логах для вкладеного запиту і прибрати його через DataLoader.
  en: Serve GraphQL with Strawberry next to FastAPI with `Document`, `Chunk` and `Conversation` types; show the N+1 in the SQL logs for a nested query and remove it with a DataLoader.
- uk: Захистити GraphQL: обмеження глибини і складності запиту, вимкнена introspection у production, persisted queries; mutations з input types і помилками як union-типами результату.
  en: Protect GraphQL: query depth and complexity limits, introspection off in production, persisted queries; mutations with input types and errors as union result types.
- uk: Зробити GraphQL subscription, що стрімить токени відповіді через WebSocket, і порівняти її з тим самим стрімом через SSE за складністю клієнта, проксі й reconnect.
  en: Build a GraphQL subscription that streams answer tokens over WebSocket and compare it with the same stream over SSE on client complexity, proxies and reconnects.
- uk: Надсилати webhooks про завершення задач з HMAC-підписом і timestamp (Standard Webhooks) і retries з backoff; отримувач перевіряє підпис, відкидає старі timestamp і обробляє подію ідемпотентно за її id.
  en: Send job-completion webhooks with an HMAC signature and a timestamp (Standard Webhooks) and retries with backoff; the receiver verifies the signature, rejects old timestamps and handles the event idempotently by its id.
- uk: Реалізувати одну операцію (класифікацію документа) як REST, gRPC і GraphQL, виміряти latency і розмір payload і скласти таблицю, коли який стиль брати.
  en: Implement one operation (document classification) as REST, gRPC and GraphQL, measure latency and payload size, and write a table of when to pick each style.

### Project

uk: AI Document Service з трьома контрактами. Публічний REST API v1 спроєктований від OpenAPI-схеми: cursor-пагінація, `Idempotency-Key` для дорогих LLM-операцій, 202 Accepted з job-ресурсом і підписаними webhooks, помилки RFC 9457, ETag з optimistic concurrency, політика deprecation. Внутрішній gRPC-сервіс інференсу зі streaming-відповідями, deadlines і cancellation, а `buf breaking` у CI блокує несумісні зміни `.proto`. GraphQL BFF для фронтенду з DataLoader, лімітами складності і subscription для стріму відповіді. Contract tests перевіряють REST API за OpenAPI-схемою (Schemathesis), а README пояснює, чому кожен контракт отримав свій стиль.
en: An AI Document Service with three contracts. A public REST API v1 designed from an OpenAPI schema: cursor pagination, `Idempotency-Key` for expensive LLM operations, 202 Accepted with a job resource and signed webhooks, RFC 9457 errors, ETags with optimistic concurrency and a deprecation policy. An internal gRPC inference service with streaming responses, deadlines and cancellation, and `buf breaking` in CI blocks incompatible `.proto` changes. A GraphQL BFF for the frontend with DataLoader, complexity limits and a subscription for the answer stream. Contract tests check the REST API against its OpenAPI schema (Schemathesis), and the README explains why each contract got its style.

### Quiz: basic

#### 1

uk: Які HTTP-методи ідемпотентні за специфікацією?
en: Which HTTP methods are idempotent by the specification?

- [ ] uk: `GET`, `POST` і `PATCH`
  en: `GET`, `POST` and `PATCH`
- [x] uk: `GET`, `PUT` і `DELETE`
  en: `GET`, `PUT` and `DELETE`
- [ ] uk: Лише `GET`, бо решта методів змінюють стан
  en: Only `GET`, since every other method changes state
- [ ] uk: Усі методи, якщо сервер використовує транзакції
  en: All methods, as long as the server uses transactions

why.uk: Повтор `PUT` чи `DELETE` дає той самий стан, тому клієнти й проксі можуть їх безпечно повторювати. `POST` не ідемпотентний, тож для безпечних повторів йому потрібен `Idempotency-Key`.
why.en: Repeating a `PUT` or a `DELETE` leaves the same state, so clients and proxies may retry them safely. `POST` is not idempotent, so it needs an `Idempotency-Key` for safe retries.

#### 2

uk: Запит запускає генерацію, що триває кілька хвилин. Яку відповідь повернути одразу?
en: A request starts a generation that takes several minutes. What response should be returned right away?

- [ ] uk: 200 OK з порожнім тілом, а результат клієнт потім знайде сам
  en: 200 OK with an empty body, and the client finds the result later on its own
- [ ] uk: 201 Created з результатом, тримаючи зʼєднання відкритим до кінця генерації
  en: 201 Created with the result, keeping the connection open until generation ends
- [x] uk: 202 Accepted з `Location` на ресурс задачі, за яким клієнт стежить за статусом
  en: 202 Accepted with a `Location` pointing at a job resource where the client follows the status
- [ ] uk: 504 Gateway Timeout, щоб клієнт повторив запит пізніше
  en: 504 Gateway Timeout, so the client retries the request later

why.uk: 202 означає «прийнято, але ще не виконано». Статус задачі можна опитувати з підказкою інтервалу (`poll_interval`), отримати через webhook або стрімити через SSE.
why.en: 202 means "accepted but not done yet". The job status can be polled with an interval hint (`poll_interval`), delivered by a webhook or streamed over SSE.

#### 3

uk: Чим `PUT` відрізняється від `PATCH`?
en: How does `PUT` differ from `PATCH`?

- [x] uk: `PUT` замінює ресурс повністю переданим представленням, `PATCH` змінює лише вказані поля
  en: `PUT` replaces the resource with the full representation sent, `PATCH` changes only the given fields
- [ ] uk: `PUT` створює ресурси, а `PATCH` їх видаляє
  en: `PUT` creates resources and `PATCH` deletes them
- [ ] uk: `PATCH` завжди ідемпотентний, а `PUT` — ні
  en: `PATCH` is always idempotent and `PUT` is not
- [ ] uk: Різниці немає, це синоніми з різних версій HTTP
  en: There is no difference, they are synonyms from different HTTP versions

why.uk: Відсутнє в `PUT` поле означає, що його треба очистити, а в `PATCH` — що його не чіпають. `PATCH` не гарантує ідемпотентність, наприклад операція «додати елемент у список».
why.en: A field missing from a `PUT` means it should be cleared, while in a `PATCH` it means it is left alone. `PATCH` is not guaranteed idempotent, for example an "append to a list" operation.

#### 4

uk: Що лежить в основі gRPC?
en: What is gRPC built on?

- [ ] uk: HTTP/1.1 і JSON, як у REST, але з іншими URL
  en: HTTP/1.1 and JSON, like REST, but with different URLs
- [ ] uk: WebSocket і текстові повідомлення у форматі GraphQL
  en: WebSocket and text messages in GraphQL format
- [x] uk: HTTP/2 і бінарний protobuf з контрактом у `.proto`, з якого генерують клієнт і сервер
  en: HTTP/2 and binary protobuf with a `.proto` contract from which the client and server are generated
- [ ] uk: Власний TCP-протокол, який не проходить через жодні проксі
  en: A custom TCP protocol that cannot pass through any proxy

why.uk: Звідси сильні сторони (компактні повідомлення, streaming в обидва боки, строгий контракт) і обмеження: браузер не викликає gRPC напряму, потрібен gRPC-Web або проксі.
why.en: This gives its strengths (compact messages, streaming both ways, a strict contract) and its limits: a browser cannot call gRPC directly and needs gRPC-Web or a proxy.

#### 5

uk: Яку проблему насамперед розвʼязує GraphQL?
en: What problem does GraphQL mainly solve?

- [ ] uk: Робить запити швидшими за REST завдяки бінарному формату
  en: It makes requests faster than REST thanks to a binary format
- [x] uk: Клієнт одним запитом отримує саме ті поля й звʼязки, які йому потрібні, без over- і under-fetching
  en: A client gets exactly the fields and relations it needs in one request, without over- or under-fetching
- [ ] uk: Автоматично кешує всі відповіді на рівні HTTP
  en: It caches every response automatically at the HTTP level
- [ ] uk: Замінює базу даних, бо зберігає дані за схемою
  en: It replaces the database, since it stores data by schema

why.uk: Це зручно для фронтенду з багатьма повʼязаними сутностями. Ціна — складніше HTTP-кешування (один endpoint, зазвичай `POST`), N+1 у resolvers і потреба обмежувати дорогі запити.
why.en: This suits a frontend with many related entities. The cost is harder HTTP caching (one endpoint, usually `POST`), N+1 in resolvers and the need to limit expensive queries.

#### 6

uk: Як краще стрімити токени LLM-відповіді в браузер для звичайного чату?
en: What is the better way to stream LLM answer tokens to the browser in a regular chat?

- [ ] uk: WebSocket, бо SSE не працює через HTTP
  en: WebSocket, because SSE does not work over HTTP
- [ ] uk: gRPC server streaming напряму з браузера
  en: gRPC server streaming directly from the browser
- [ ] uk: Опитувати endpoint раз на 100 мс
  en: Poll an endpoint every 100 ms
- [x] uk: SSE: односпрямований стрім поверх звичайного HTTP, простий клієнт і стандартний reconnect
  en: SSE: a one-way stream over plain HTTP with a simple client and standard reconnects

why.uk: У чаті запит іде звичайним `POST`, а назад тече стрім — це якраз SSE. WebSocket потрібен, коли обидві сторони постійно шлють дані, як у голосових агентах.
why.en: In a chat the request is a plain `POST` and a stream flows back, which is exactly SSE. WebSocket is needed when both sides send data continuously, as in voice agents.

#### 7

uk: Користувач створює колекцію з назвою, яка вже зайнята (поле унікальне). Який статус-код повернути?
en: A user creates a collection with a name that is already taken (the field is unique). Which status code should be returned?

- [ ] uk: 400 Bad Request, бо запит неправильний
  en: 400 Bad Request, because the request is wrong
- [ ] uk: 500 Internal Server Error, бо БД кинула помилку unique constraint
  en: 500 Internal Server Error, because the database raised a unique constraint error
- [x] uk: 409 Conflict: запит коректний, але конфліктує з поточним станом ресурсу
  en: 409 Conflict: the request is valid but conflicts with the current state of the resource
- [ ] uk: 404 Not Found, бо нової колекції ще немає
  en: 404 Not Found, because the new collection does not exist yet

why.uk: 400 і 422 — про невалідний запит, 500 — про збій сервера. Помилку unique constraint з БД треба перехопити й перетворити на доменну помилку з 409.
why.en: 400 and 422 are about an invalid request, 500 about a server fault. A unique constraint error from the database should be caught and turned into a domain error with a 409.

### Quiz: advanced

#### 1

uk: Клієнт надіслав `POST /generations`, отримав timeout і повторив запит. Сервер обробив обидва, і користувач заплатив двічі. Як це виправити?
en: A client sent `POST /generations`, got a timeout and retried. The server processed both and the user paid twice. How do you fix this?

- [ ] uk: Заборонити клієнтам повторювати запити після timeout
  en: Forbid clients from retrying after a timeout
- [x] uk: `Idempotency-Key` від клієнта: сервер зберігає ключ і відповідь і на повтор повертає збережену відповідь
  en: A client-sent `Idempotency-Key`: the server stores the key and the response and returns the stored response on a retry
- [ ] uk: Замінити `POST` на `GET`, бо `GET` ідемпотентний
  en: Replace `POST` with `GET`, since `GET` is idempotent
- [ ] uk: Збільшити timeout клієнта, щоб повторів не було
  en: Raise the client timeout so retries never happen

why.uk: Timeout не означає, що запит не виконався, тому повтори неминучі. Ключ ще повʼязують з хешем тіла запиту, щоб той самий ключ з іншим тілом давав помилку, а не чужу відповідь.
why.en: A timeout does not mean the request did not run, so retries are unavoidable. The key is also tied to a hash of the request body, so the same key with a different body gives an error, not someone else's response.

#### 2

uk: Стрічка документів гортається через `?offset=N&limit=20`, а нові документи додаються постійно. Що не так і що краще?
en: A document feed is paged with `?offset=N&limit=20` while new documents keep arriving. What is wrong and what is better?

- [ ] uk: Нічого: offset-пагінація стабільна, якщо є індекс
  en: Nothing: offset pagination is stable as long as there is an index
- [ ] uk: Треба збільшити `limit` до 1000, щоб клієнт отримав усе за раз
  en: Raise `limit` to 1000 so the client gets everything at once
- [x] uk: Вставки зсувають сторінки, тож зʼявляються дублікати й пропуски, а великий `OFFSET` повільний. Краще keyset-пагінація з курсором
  en: Inserts shift the pages, producing duplicates and gaps, and a large `OFFSET` is slow. Keyset pagination with a cursor is better
- [ ] uk: Треба кешувати всі сторінки в Redis на першому запиті
  en: Cache every page in Redis on the first request

why.uk: Keyset-запит (`WHERE (created_at, id) < (:c, :i) ORDER BY ... LIMIT 20`) стабільний і використовує індекс на будь-якій глибині. Курсор роблять непрозорим, щоб можна було змінити його вміст.
why.en: A keyset query (`WHERE (created_at, id) < (:c, :i) ORDER BY ... LIMIT 20`) is stable and uses the index at any depth. The cursor is kept opaque so its contents can change.

#### 3

uk: GraphQL-запит повертає 50 документів з автором кожного, і в логах 51 SQL-запит. Як це виправити?
en: A GraphQL query returns 50 documents with each one's author, and the logs show 51 SQL queries. How do you fix it?

- [ ] uk: Перейти на REST, бо в GraphQL N+1 не виправляється
  en: Switch to REST, since N+1 cannot be fixed in GraphQL
- [ ] uk: Завжди завантажувати авторів у resolver документів, навіть коли їх не запитали
  en: Always load authors in the documents resolver, even when they were not requested
- [ ] uk: Кешувати кожного автора в Redis на 24 години
  en: Cache each author in Redis for 24 hours
- [x] uk: DataLoader: resolvers просять авторів за id, а loader збирає їх у пачку і робить один запит `WHERE id IN (...)`
  en: A DataLoader: resolvers ask for authors by id and the loader batches them into one `WHERE id IN (...)` query

why.uk: Resolver поля не знає про сусідні обʼєкти, тому N+1 — природна проблема GraphQL. DataLoader групує запити в межах одного request і кешує їх лише на цей request.
why.en: A field resolver does not know about sibling objects, so N+1 is a natural GraphQL problem. A DataLoader batches lookups within one request and caches them only for that request.

#### 4

uk: Публічний GraphQL endpoint впав від запиту з вкладеністю 15 рівнів (`documents { chunks { document { chunks ... } } }`). Що мало це запобігти?
en: A public GraphQL endpoint went down from a query nested 15 levels deep (`documents { chunks { document { chunks ... } } }`). What should have prevented it?

- [x] uk: Ліміти глибини і складності запиту, timeouts, а для власних клієнтів — persisted queries
  en: Query depth and complexity limits, timeouts, and persisted queries for first-party clients
- [ ] uk: Rate limit на кількість HTTP-запитів за хвилину
  en: A rate limit on HTTP requests per minute
- [ ] uk: Вимкнення HTTPS, щоб запити оброблялися швидше
  en: Turning off HTTPS so requests are processed faster
- [ ] uk: Більший сервер, бо GraphQL просто потребує більше памʼяті
  en: A bigger server, since GraphQL simply needs more memory

why.uk: Один GraphQL-запит може коштувати як тисячі REST-викликів, тому лічильник HTTP-запитів не захищає. Обмежують вартість самого запиту, а persisted queries дозволяють виконувати лише заздалегідь відомі запити.
why.en: One GraphQL query can cost as much as thousands of REST calls, so a counter of HTTP requests does not protect. The cost of the query itself is limited, and persisted queries allow only known queries to run.

#### 5

uk: У `.proto` видалили поле `string title = 3;`, а пізніше додали `int32 page_count = 3;`. Що станеться зі старими клієнтами?
en: In a `.proto`, the field `string title = 3;` was removed and later `int32 page_count = 3;` was added. What happens to old clients?

- [ ] uk: Нічого: protobuf зіставляє поля за назвою
  en: Nothing: protobuf matches fields by name
- [x] uk: Старі клієнти читатимуть поле 3 за старим типом і отримають зіпсовані дані або помилку декодування. Номер треба було позначити `reserved`
  en: Old clients read field 3 with the old type and get corrupted data or a decode error. The number should have been marked `reserved`
- [ ] uk: Сервер відмовиться стартувати, доки всі клієнти не оновляться
  en: The server refuses to start until every client upgrades
- [ ] uk: gRPC автоматично конвертує `string` в `int32`
  en: gRPC converts `string` into `int32` automatically

why.uk: У бінарному форматі поле ідентифікується номером, а не назвою. `reserved` для номерів і назв плюс `buf breaking` у CI не дають повторно використати номер.
why.en: In the binary format a field is identified by its number, not its name. `reserved` for numbers and names plus `buf breaking` in CI prevent a number from being reused.

#### 6

uk: Система має публічний API для партнерів, внутрішні виклики між Python-сервісами з високим RPS і streaming, і фронтенд, який збирає екран з багатьох сутностей. Який розподіл стилів розумний?
en: A system has a public API for partners, internal calls between Python services with high RPS and streaming, and a frontend that builds screens from many entities. Which split of styles makes sense?

- [ ] uk: GraphQL усюди, бо він найгнучкіший
  en: GraphQL everywhere, since it is the most flexible
- [ ] uk: gRPC усюди, бо він найшвидший, а партнери згенерують клієнти
  en: gRPC everywhere, since it is fastest and partners can generate clients
- [x] uk: REST з OpenAPI для партнерів, gRPC всередині, GraphQL або REST як BFF для фронтенду
  en: REST with OpenAPI for partners, gRPC internally, and GraphQL or REST as a BFF for the frontend
- [ ] uk: REST усюди, бо для внутрішніх викликів streaming не потрібен
  en: REST everywhere, since internal calls never need streaming

why.uk: Для партнерів важлива доступність з будь-якої мови і кешування, всередині — строгий контракт, швидкість і streaming, а фронтенду — гнучкі вибірки. Один стиль на все зазвичай оптимізує під одного клієнта коштом інших.
why.en: Partners need access from any language and caching, internal calls need a strict contract, speed and streaming, and the frontend needs flexible queries. One style for everything usually optimises for one client at the others' expense.

#### 7

uk: Два користувачі одночасно відкрили документ і зберегли зміни через `PATCH`. Зміни першого зникли. Як цього уникнути на рівні API?
en: Two users opened a document at the same time and saved changes with `PATCH`. The first user's changes vanished. How do you prevent this at the API level?

- [ ] uk: Блокувати документ на весь час, поки він відкритий у будь-кого
  en: Lock the document the whole time anyone has it open
- [ ] uk: Приймати лише останній запит і повертати 200 обом
  en: Accept only the last request and return 200 to both
- [ ] uk: Перейти з `PATCH` на `PUT`, бо `PUT` ідемпотентний
  en: Switch from `PATCH` to `PUT`, since `PUT` is idempotent
- [x] uk: Optimistic concurrency: `ETag` версії в `GET`, `If-Match` у `PATCH`, і 412, якщо версія вже змінилася
  en: Optimistic concurrency: a version `ETag` on `GET`, `If-Match` on `PATCH`, and a 412 if the version has changed

why.uk: Lost update не залежить від методу. Із `If-Match` другий клієнт дізнається про конфлікт і може перечитати документ і злити зміни, а довгих блокувань немає.
why.en: A lost update does not depend on the method. With `If-Match` the second client learns about the conflict and can re-read the document and merge, with no long-held locks.

## Skill: sql-postgres

uk: SQL, PostgreSQL та SQLAlchemy
en: SQL, PostgreSQL and SQLAlchemy
requires: python

### Description

uk: SQL і PostgreSQL (основи: JOIN-и різних типів, GROUP BY й агрегати, CTE, віконні функції; далі індекси, транзакції, JSONB), async SQLAlchemy 2.0 та міграції Alembic. PostgreSQL — типове сховище для метаданих, історії діалогів і, з pgvector, навіть для векторів, тож AI-інженер має розуміти, що відбувається під ORM.
en: SQL and PostgreSQL (core SQL: join types, GROUP BY and aggregates, CTEs, window functions; then indexes, transactions, JSONB), async SQLAlchemy 2.0 and Alembic migrations. PostgreSQL is the usual store for metadata, chat history and, with pgvector, even vectors, so an AI engineer has to understand what happens under the ORM.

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
- uk: Додати колонку `metadata JSONB` з GIN-індексом (в моделі змапити як `meta = mapped_column("metadata", JSONB)`, бо `metadata` зарезервовано в SQLAlchemy Declarative) і написати запит з оператором `@>`, що використовує цей індекс.
  en: Add a `metadata JSONB` column with a GIN index (map it in the model as `meta = mapped_column("metadata", JSONB)`, because `metadata` is reserved in SQLAlchemy Declarative) and write a query with the `@>` operator that uses it.
- uk: Знайти останній документ кожного користувача через CTE та `row_number() over (partition by user_id order by created_at desc)`, а також зібрати звіт «кількість документів на користувача» через `LEFT JOIN` і `GROUP BY ... HAVING`, що показує і користувачів без документів.
  en: Find each user's latest document with a CTE and `row_number() over (partition by user_id order by created_at desc)`, and build a "documents per user" report with `LEFT JOIN` and `GROUP BY ... HAVING` that also shows users with no documents.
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

#### 7

uk: Вам потрібен список усіх користувачів разом із кількістю їхніх документів, включно з тими, хто документів не має. Який варіант правильний?
en: You need a list of all users with their document counts, including users who have no documents. Which approach is right?

- [ ] uk: `INNER JOIN` документів із `GROUP BY user_id`, бо він повертає всі рядки лівої таблиці
  en: `INNER JOIN` to documents with `GROUP BY user_id`, since it returns every row of the left table
- [ ] uk: `INNER JOIN` з умовою `WHERE count(*) >= 0`, щоб лишилися й порожні групи
  en: `INNER JOIN` with `WHERE count(*) >= 0`, to keep the empty groups too
- [x] uk: `LEFT JOIN` документів і `count(d.id)` з `GROUP BY u.id`; користувачі без документів отримають 0
  en: `LEFT JOIN` to documents and `count(d.id)` with `GROUP BY u.id`; users without documents get 0
- [ ] uk: `CROSS JOIN` користувачів і документів, а потім фільтр за збігом `user_id` у `HAVING`
  en: `CROSS JOIN` users and documents, then filter on a matching `user_id` in `HAVING`

why.uk: `INNER JOIN` відкидає користувачів без збігу, а `LEFT JOIN` зберігає їх з NULL. `count(d.id)` не рахує NULL, тож дає 0, а `count(*)` дав би 1. `WHERE` фільтрує рядки до групування, `HAVING` — групи після агрегатів.
why.en: `INNER JOIN` drops users with no match, while `LEFT JOIN` keeps them with NULLs. `count(d.id)` ignores NULLs and gives 0, whereas `count(*)` would give 1. `WHERE` filters rows before grouping, `HAVING` filters groups after aggregates.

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

#### 5

uk: Треба показати кожен документ разом із кількістю документів того ж користувача й номером документа за датою. Чому тут краще віконна функція, ніж `GROUP BY` чи корельований підзапит?
en: You need each document shown together with the count of that user's documents and its rank by date. Why is a window function better here than `GROUP BY` or a correlated subquery?

- [ ] uk: Віконні функції завжди швидші за `GROUP BY`, бо їх не торкається planner і вони не потребують сортування
  en: Window functions are always faster than `GROUP BY`, since the planner does not touch them and they need no sorting
- [x] uk: Вони рахують агрегат чи ранг по партиції, не згортаючи рядки, тож один прохід замінює join із підзапитом на кожен рядок
  en: They compute an aggregate or rank per partition without collapsing rows, so one pass replaces a join or a per-row subquery
- [ ] uk: `GROUP BY` не може повернути агрегат разом зі звичайними колонками жодним способом, тож віконні функції — єдиний варіант
  en: `GROUP BY` cannot return an aggregate next to plain columns in any way, so window functions are the only option
- [ ] uk: Корельований підзапит неможливий у PostgreSQL, бо підзапит не може посилатися на зовнішній запит
  en: A correlated subquery is impossible in PostgreSQL, because a subquery cannot reference the outer query

why.uk: `GROUP BY` згортає рядки в групи, тож деталі втрачаються, якщо не робити join назад. Корельований підзапит працює, але може виконуватися для кожного рядка. Віконна функція `count(*) over (partition by user_id)` лишає всі рядки; швидкість усе одно перевіряють через `EXPLAIN`.
why.en: `GROUP BY` collapses rows into groups, so detail is lost unless you join back. A correlated subquery works but may run once per row. A window function like `count(*) over (partition by user_id)` keeps every row; you still verify speed with `EXPLAIN`.

## Skill: docker-ci

uk: Docker та CI
en: Docker and CI
requires: backend-api

### Description

uk: Docker-образи й контейнери, Docker Compose для локального оточення (API, worker, PostgreSQL з pgvector, Redis), фонові воркери та обробка через черги, health checks, structured logs, метрики й traces, timeouts і fallback для зовнішніх API, GitHub Actions для CI/CD, конфігурація через змінні середовища і робота із секретами. Так сервіс однаково запускається в колеги, в CI і в продакшені, а API-ключі до LLM-провайдерів не потрапляють у репозиторій.
en: Docker images and containers, Docker Compose for local environments (API, worker, PostgreSQL with pgvector, Redis), background workers and queue-based processing, health checks, structured logs, metrics and traces, timeouts and fallbacks for external APIs, GitHub Actions for CI/CD, configuration through environment variables, and secrets handling. This is how a service runs the same on a colleague's laptop, in CI and in production, and how LLM provider API keys stay out of the repository.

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
- uk: Додати структуровані JSON-логи з request id та endpoint метрик (latency, кількість токенів і вартість виклику LLM) або OpenTelemetry traces від API до LLM і БД, а також timeout, retry з backoff і fallback на випадок недоступності LLM API; перевірити це в CI тестом із замоканим збоєм провайдера.
  en: Add structured JSON logs with a request id and a metrics endpoint (latency, token counts and cost of each LLM call) or OpenTelemetry traces from the API to the LLM and the database, plus a timeout, retry with backoff and a fallback for when the LLM API is down; verify it in CI with a test that mocks a provider outage.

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
- [x] uk: Alpine має musl: для більшості популярних пакетів є musllinux wheels, але лишаються прогалини (частина ML/наукових стеків), відмінності musl від glibc і довші збірки
  en: Alpine uses musl: most popular packages ship musllinux wheels, but gaps remain (some ML/scientific stacks), musl behaves differently from glibc, and builds are slower

why.uk: Багато наукових і ML-пакетів насамперед орієнтовані на glibc, тож на Alpine трапляються збірки з сирців і дрібні відмінності в поведінці. Slim-образ трохи більший, зате збірки швидші й передбачуваніші; розмір зменшують через multi-stage.
why.en: Many scientific and ML packages primarily target glibc, so on Alpine you hit source builds and subtle behaviour differences. The slim image is a bit bigger, but builds are faster and more predictable; multi-stage builds keep the size down.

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

## Skill: messaging-event-driven

uk: Event-driven архітектура та черги повідомлень
en: Event-driven architecture and messaging
requires: backend-api, docker-ci

### Description

uk: Як сервіси спілкуються, коли синхронного REST-виклику недостатньо: commands проти events, черга проти pub/sub проти логу подій, гарантії доставки (at-most-once, at-least-once, «exactly-once» через idempotent consumers), порядок повідомлень, dead-letter queues, backpressure і еволюція схеми подій (CloudEvents). Основна практика — AWS SQS і SNS (standard і FIFO черги, visibility timeout, long polling, DLQ і redrive, fan-out SNS → SQS з filter policies) локально через LocalStack. Огляд альтернатив і коли їх брати: Apache Kafka (партиції, consumer groups, offsets, retention і replay), RabbitMQ (exchanges, routing keys, ack і prefetch), Amazon EventBridge, Google Pub/Sub, Azure Service Bus, NATS і Redis Streams. Патерни: transactional outbox, saga, competing consumers. Архітектура: моноліт, modular monolith і мікросервіси, коли ділити сервіси і чого це коштує. Для AI-систем це основа ingestion-пайплайнів, довгих LLM-задач і обробки з урахуванням rate limits провайдера.
en: How services talk when a synchronous REST call is not enough: commands versus events, a queue versus pub/sub versus an event log, delivery guarantees (at-most-once, at-least-once, "exactly-once" through idempotent consumers), message ordering, dead-letter queues, backpressure and event schema evolution (CloudEvents). The main practice is AWS SQS and SNS (standard and FIFO queues, visibility timeout, long polling, DLQ and redrive, SNS → SQS fan-out with filter policies), run locally through LocalStack. An overview of the alternatives and when to pick them: Apache Kafka (partitions, consumer groups, offsets, retention and replay), RabbitMQ (exchanges, routing keys, ack and prefetch), Amazon EventBridge, Google Pub/Sub, Azure Service Bus, NATS and Redis Streams. Patterns: transactional outbox, saga, competing consumers. Architecture: monolith, modular monolith and microservices, when to split services and what it costs. In AI systems this is the backbone of ingestion pipelines, long LLM jobs and processing that respects provider rate limits.

### Sources

- [Amazon SQS Developer Guide](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html)
- [Amazon SQS: Visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html)
- [Amazon SQS: Dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)
- [Amazon SNS: Fan-out to Amazon SQS queues](https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html)
- [Boto3: SQS reference](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/sqs.html)
- [LocalStack documentation](https://docs.localstack.cloud/)
- [Apache Kafka: Introduction](https://kafka.apache.org/intro)
- [RabbitMQ Tutorials](https://www.rabbitmq.com/tutorials)
- [Amazon EventBridge: What is EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html)
- [Martin Fowler: What do you mean by "Event-Driven"?](https://martinfowler.com/articles/201701-event-driven.html)
- [Martin Fowler: MonolithFirst](https://martinfowler.com/bliki/MonolithFirst.html)
- [microservices.io: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html)
- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html)
- [CloudEvents](https://cloudevents.io/)

### Tasks

- uk: Додати LocalStack у `compose.yaml`, створити standard-чергу SQS і DLQ з redrive policy (`maxReceiveCount=3`) скриптом на boto3 і змінити API так, щоб після завантаження документа він публікував подію `document.uploaded` у чергу замість виклику обробки.
  en: Add LocalStack to `compose.yaml`, create a standard SQS queue and a DLQ with a redrive policy (`maxReceiveCount=3`) from a boto3 script, and change the API so that after a document upload it publishes a `document.uploaded` event to the queue instead of calling the processing directly.
- uk: Написати consumer з long polling (`WaitTimeSeconds=20`), отриманням пачками до 10 повідомлень і видаленням лише після успішної обробки. Вбити consumer посеред обробки і показати, що повідомлення знову стає видимим після visibility timeout.
  en: Write a consumer with long polling (`WaitTimeSeconds=20`), batches of up to 10 messages and deletion only after successful processing. Kill the consumer mid-processing and show that the message becomes visible again after the visibility timeout.
- uk: Для довгих LLM-викликів продовжувати visibility timeout через `ChangeMessageVisibility` (heartbeat) і показати, що без нього повільна обробка дає дублікати в іншому consumer.
  en: For long LLM calls, extend the visibility timeout with `ChangeMessageVisibility` (a heartbeat) and show that without it slow processing produces duplicates in another consumer.
- uk: Зробити consumer ідемпотентним: таблиця оброблених event id з unique constraint, запис у неї і бізнес-ефект в одній транзакції. Надіслати ту саму подію двічі і показати, що ефект застосовано один раз.
  en: Make the consumer idempotent: a table of processed event ids with a unique constraint, written in the same transaction as the business effect. Send the same event twice and show the effect is applied once.
- uk: Надіслати poison message, що завжди падає, переконатися, що після 3 спроб воно потрапляє в DLQ, а після виправлення повернути повідомлення з DLQ у робочу чергу через `StartMessageMoveTask`.
  en: Send a poison message that always fails, confirm it lands in the DLQ after 3 attempts, and after the fix move it back to the main queue with `StartMessageMoveTask`.
- uk: Реалізувати transactional outbox: запис документа і рядка в `outbox` в одній транзакції, окремий relay публікує подію і позначає рядок відправленим. Показати, що падіння між commit і публікацією не губить подію.
  en: Implement a transactional outbox: the document row and an `outbox` row in one transaction, and a separate relay that publishes the event and marks the row as sent. Show that a crash between the commit and the publish does not lose the event.
- uk: Зробити fan-out: SNS topic `document-events` з двома підписаними SQS-чергами (індексація і summarization), raw message delivery і filter policy за типом події. Показати, що третій consumer додається без змін у producer.
  en: Build a fan-out: an SNS topic `document-events` with two subscribed SQS queues (indexing and summarization), raw message delivery and a filter policy on the event type. Show that a third consumer is added without changing the producer.
- uk: Створити FIFO-чергу з `MessageGroupId` = id документа і показати, що події одного документа обробляються по порядку, а різних документів — паралельно; перевірити content-based deduplication.
  en: Create a FIFO queue with `MessageGroupId` set to the document id and show that one document's events are processed in order while different documents run in parallel; check content-based deduplication.
- uk: Обмежити concurrency consumer під rate limit LLM-провайдера: на 429 відкладати повідомлення через visibility timeout з backoff, а не падати. Вивести `ApproximateNumberOfMessagesVisible` і `ApproximateAgeOfOldestMessage` як метрики для autoscaling воркерів.
  en: Limit the consumer's concurrency to the LLM provider's rate limit: on a 429, delay the message through the visibility timeout with backoff instead of failing. Expose `ApproximateNumberOfMessagesVisible` and `ApproximateAgeOfOldestMessage` as metrics for worker autoscaling.
- uk: Запустити Kafka-сумісний Redpanda в Compose: topic з 3 партиціями, ключ — id документа, consumer group з двох consumers. Показати розподіл партицій і rebalance при зупинці одного consumer, а потім скинути offsets і перечитати події, щоб перебудувати пошуковий індекс.
  en: Run the Kafka-compatible Redpanda in Compose: a topic with 3 partitions keyed by document id and a consumer group of two consumers. Show the partition assignment and the rebalance when one consumer stops, then reset the offsets and replay the events to rebuild the search index.
- uk: (Опційно) Зробити той самий fan-out на RabbitMQ: topic exchange з routing keys, manual ack і `prefetch_count`; порівняти з SNS + SQS за гарантіями, операційними витратами і масштабуванням.
  en: (Optional) Build the same fan-out on RabbitMQ: a topic exchange with routing keys, manual ack and `prefetch_count`; compare it with SNS + SQS on guarantees, operational cost and scaling.

### Project

uk: Event-driven ingestion документів: API (modular monolith) зберігає документ і подію через transactional outbox, relay публікує події в SNS, а окремі SQS-черги живлять consumers для парсингу, embeddings і summarization. Consumers ідемпотентні, мають DLQ з процедурою redrive, FIFO там, де важливий порядок, обмеження concurrency під rate limits LLM і heartbeat для довгих викликів. Trace id передається через message attributes від API до кожного consumer, глибина й вік черг видно в метриках. Усе запускається локально через LocalStack у Docker Compose, integration tests перевіряють дублікати, падіння consumer і poison messages. У README є ADR: чому SQS/SNS, а не Kafka чи RabbitMQ, і чому modular monolith, а не мікросервіси.
en: Event-driven document ingestion: the API (a modular monolith) stores the document and its event through a transactional outbox, a relay publishes events to SNS, and separate SQS queues feed consumers for parsing, embeddings and summarization. Consumers are idempotent, have a DLQ with a redrive procedure, use FIFO where order matters, cap concurrency to LLM rate limits and send heartbeats for long calls. A trace id travels in message attributes from the API to every consumer, and queue depth and age show up in metrics. Everything runs locally through LocalStack in Docker Compose, and integration tests cover duplicates, consumer crashes and poison messages. The README has an ADR: why SQS/SNS rather than Kafka or RabbitMQ, and why a modular monolith rather than microservices.

### Quiz: basic

#### 1

uk: Чим event відрізняється від command?
en: How does an event differ from a command?

- [ ] uk: Event завжди синхронний, а command завжди передається асинхронно через чергу
  en: An event is always synchronous, while a command always travels asynchronously through a queue
- [x] uk: Event повідомляє, що щось уже сталося, і не знає своїх отримувачів; command просить конкретного отримувача щось зробити
  en: An event states that something already happened and does not know its receivers; a command asks a specific receiver to do something
- [ ] uk: Різниці немає: це дві назви одного повідомлення в різних брокерах
  en: There is no difference: they are two names for the same message in different brokers
- [ ] uk: Command можна надіслати лише через REST, а event — лише через Kafka
  en: A command can only be sent over REST, and an event only through Kafka

why.uk: `document.uploaded` — event: producer не знає, хто його слухає, і нових consumers додають без змін у ньому. `summarize_document` — command з одним очікуваним виконавцем.
why.en: `document.uploaded` is an event: the producer does not know who listens, and new consumers are added without changing it. `summarize_document` is a command with one expected handler.

#### 2

uk: Яку гарантію доставки дає standard-черга SQS?
en: What delivery guarantee does a standard SQS queue give?

- [ ] uk: Exactly-once і строгий порядок FIFO для всіх повідомлень черги
  en: Exactly-once delivery and strict FIFO order for every message in the queue
- [ ] uk: At-most-once: повідомлення може загубитися, але ніколи не прийде двічі
  en: At-most-once: a message may be lost but never arrives twice
- [x] uk: At-least-once: повідомлення може прийти більше одного разу і не по порядку
  en: At-least-once: a message may arrive more than once and out of order
- [ ] uk: Exactly-once, якщо consumer видаляє повідомлення одразу після отримання
  en: Exactly-once, as long as the consumer deletes the message right after receiving it

why.uk: Тому consumers мають бути ідемпотентними. FIFO-черги дають порядок у межах `MessageGroupId` і дедуплікацію у 5-хвилинному вікні, але ціною нижчої пропускної здатності.
why.en: That is why consumers must be idempotent. FIFO queues give ordering within a `MessageGroupId` and deduplication in a 5-minute window, at the cost of lower throughput.

#### 3

uk: Consumer отримав повідомлення з SQS і впав, не видаливши його. Що станеться?
en: A consumer received a message from SQS and crashed without deleting it. What happens?

- [ ] uk: Повідомлення втрачено, бо SQS видаляє його в момент отримання
  en: The message is lost, because SQS deletes it on receipt
- [ ] uk: Повідомлення одразу переходить у DLQ без повторних спроб
  en: The message moves straight to the DLQ without further attempts
- [ ] uk: Черга блокується, доки цей самий consumer не перезапуститься
  en: The queue is blocked until the same consumer restarts
- [x] uk: Після visibility timeout повідомлення знову стане видимим і його отримає інший consumer
  en: After the visibility timeout the message becomes visible again and another consumer receives it

why.uk: Отримання лише ховає повідомлення на visibility timeout. Видалити його має consumer після успішної обробки, інакше воно повернеться в чергу, а після `maxReceiveCount` спроб піде в DLQ.
why.en: Receiving only hides the message for the visibility timeout. The consumer must delete it after successful processing, otherwise it returns to the queue and after `maxReceiveCount` attempts goes to the DLQ.

#### 4

uk: Навіщо потрібна dead-letter queue?
en: What is a dead-letter queue for?

- [x] uk: Щоб повідомлення, які раз у раз падають, не блокували обробку і їх можна було розібрати й повторити окремо
  en: So messages that keep failing do not block processing and can be inspected and retried separately
- [ ] uk: Щоб зберігати копію кожного успішно обробленого повідомлення для аудиту
  en: To keep a copy of every successfully processed message for auditing
- [ ] uk: Щоб пришвидшити доставку пріоритетних повідомлень в обхід основної черги
  en: To speed up delivery of priority messages by bypassing the main queue
- [ ] uk: Щоб автоматично видаляти повідомлення старші за 14 днів
  en: To delete messages older than 14 days automatically

why.uk: Без DLQ poison message повертається в чергу безкінечно і марнує ресурси. На глибину DLQ ставлять alert, а після виправлення повідомлення повертають через redrive.
why.en: Without a DLQ a poison message returns to the queue forever and wastes resources. An alert goes on the DLQ depth, and after the fix messages are moved back with a redrive.

#### 5

uk: Подію `document.uploaded` мають обробити два незалежні сервіси: індексація і summarization. Як це зробити на AWS?
en: The `document.uploaded` event must be handled by two independent services: indexing and summarization. How do you do it on AWS?

- [ ] uk: Одна SQS-черга, з якої читають обидва сервіси
  en: One SQS queue that both services read from
- [x] uk: SNS topic, на який підписано по одній SQS-черзі на кожен сервіс
  en: An SNS topic with one SQS queue per service subscribed to it
- [ ] uk: Producer надсилає подію прямо в HTTP endpoint кожного сервісу
  en: The producer sends the event straight to each service's HTTP endpoint
- [ ] uk: Одна FIFO-черга з двома `MessageGroupId`, по одному на кожен сервіс
  en: One FIFO queue with two `MessageGroupId` values, one per service

why.uk: З однієї черги кожне повідомлення отримає лише один consumer (competing consumers). Fan-out через SNS дає кожному сервісу власну копію, власні retries і власну DLQ.
why.en: From one queue each message goes to only one consumer (competing consumers). An SNS fan-out gives each service its own copy, its own retries and its own DLQ.

#### 6

uk: Чим Kafka принципово відрізняється від SQS?
en: How does Kafka fundamentally differ from SQS?

- [ ] uk: Kafka не гарантує збереження повідомлень і тримає їх лише в памʼяті брокера
  en: Kafka does not persist messages and keeps them only in the broker's memory
- [ ] uk: Kafka підтримує лише одного consumer на topic
  en: Kafka supports only one consumer per topic
- [x] uk: Kafka — це лог: повідомлення лишаються після читання, кожна consumer group веде свій offset і може перечитати події
  en: Kafka is a log: messages stay after reading, each consumer group tracks its own offset and can replay events
- [ ] uk: Kafka гарантує глобальний порядок повідомлень на весь topic
  en: Kafka guarantees a global message order across the whole topic

why.uk: Порядок у Kafka гарантується лише в межах партиції, тому ключ (наприклад, id документа) визначає, що йде по порядку. Retention і replay — головна причина брати Kafka замість черги.
why.en: Kafka guarantees order only within a partition, so the key (for example the document id) decides what stays in order. Retention and replay are the main reasons to pick Kafka over a queue.

#### 7

uk: Коли синхронний REST-виклик між сервісами кращий за асинхронне повідомлення?
en: When is a synchronous REST call between services better than an asynchronous message?

- [ ] uk: Коли обробка триває кілька хвилин і може впасти посередині
  en: When processing takes several minutes and may fail halfway
- [x] uk: Коли викликачу потрібна відповідь зараз, щоб продовжити, наприклад перевірка прав перед показом даних
  en: When the caller needs the answer now to continue, for example a permission check before showing data
- [ ] uk: Коли ту саму подію мають отримати кілька незалежних сервісів
  en: When several independent services must receive the same event
- [ ] uk: Коли сервіс-отримувач часто недоступний і навантаження має піки
  en: When the receiving service is often down and the load has spikes

why.uk: Черга розвʼязує часову залежність: отримувач може бути недоступний, навантаження вирівнюється. Але якщо результат потрібен для відповіді користувачу прямо зараз, асинхронність лише ускладнить потік.
why.en: A queue removes temporal coupling: the receiver may be down and load is smoothed out. But when the result is needed for the user's response right now, async only complicates the flow.

### Quiz: advanced

#### 1

uk: Сервіс записує документ у PostgreSQL, а потім публікує подію в SNS. Процес падає між commit і публікацією. Що це за проблема і як її вирішують?
en: A service writes a document to PostgreSQL and then publishes an event to SNS. The process crashes between the commit and the publish. What is the problem and how is it solved?

- [ ] uk: Проблеми немає: SNS сам повторить публікацію після перезапуску процесу
  en: There is no problem: SNS retries the publish itself after the process restarts
- [ ] uk: Спершу публікувати подію, а потім робити commit, тоді нічого не загубиться
  en: Publish the event first and commit afterwards, then nothing is lost
- [x] uk: Dual write: подія губиться. Рішення — transactional outbox: подія пишеться в ту саму транзакцію, а relay публікує її окремо
  en: A dual write: the event is lost. The fix is a transactional outbox: the event is written in the same transaction and a relay publishes it separately
- [ ] uk: Огорнути commit і публікацію в одну розподілену транзакцію через two-phase commit між PostgreSQL і SNS
  en: Wrap the commit and the publish in one distributed transaction with two-phase commit between PostgreSQL and SNS

why.uk: Зміна порядку лише міняє проблему: подія про документ, якого немає. SNS не підтримує 2PC. Outbox дає at-least-once публікацію, тому consumers все одно мають бути ідемпотентними.
why.en: Swapping the order only swaps the problem: an event about a document that does not exist. SNS does not support 2PC. An outbox gives at-least-once publishing, so consumers must still be idempotent.

#### 2

uk: Visibility timeout черги — 30 секунд, а виклик LLM у consumer триває до 2 хвилин. Що відбувається і як виправити?
en: The queue's visibility timeout is 30 seconds and the LLM call in the consumer takes up to 2 minutes. What happens and how do you fix it?

- [ ] uk: SQS сам продовжить timeout, бо бачить, що consumer ще працює
  en: SQS extends the timeout by itself because it sees the consumer is still working
- [x] uk: Повідомлення стає видимим посеред обробки і його бере інший consumer. Треба timeout більший за максимальну обробку або heartbeat через `ChangeMessageVisibility`
  en: The message becomes visible mid-processing and another consumer takes it. Set a timeout above the maximum processing time or send heartbeats with `ChangeMessageVisibility`
- [ ] uk: Повідомлення одразу йде в DLQ, бо обробка перевищила timeout
  en: The message goes straight to the DLQ because processing exceeded the timeout
- [ ] uk: Нічого не відбувається, бо timeout рахується лише після видалення повідомлення
  en: Nothing happens, because the timeout only starts counting after the message is deleted

why.uk: Це типове джерело подвійних LLM-викликів і подвійних витрат. Heartbeat краще за величезний timeout: якщо consumer справді впав, повідомлення повернеться швидко.
why.en: This is a common source of duplicate LLM calls and double spend. A heartbeat beats a huge timeout: if the consumer really died, the message comes back quickly.

#### 3

uk: Topic у Kafka має 6 партицій, а в consumer group запустили 10 consumers. Що буде?
en: A Kafka topic has 6 partitions and a consumer group runs 10 consumers. What happens?

- [ ] uk: Кожна партиція обробляється паралельно кількома consumers, тож пропускна здатність зросте в 10 разів
  en: Each partition is processed in parallel by several consumers, so throughput grows tenfold
- [ ] uk: Kafka автоматично створить ще 4 партиції під нових consumers
  en: Kafka automatically creates 4 more partitions for the new consumers
- [x] uk: 6 consumers отримають по партиції, а 4 простоюватимуть: паралелізм обмежений кількістю партицій
  en: 6 consumers get one partition each and 4 sit idle: parallelism is capped by the partition count
- [ ] uk: Consumer group не запуститься, доки consumers більше, ніж партицій
  en: The consumer group refuses to start while there are more consumers than partitions

why.uk: Одна партиція в групі читається одним consumer, щоб зберегти порядок. Кількість партицій планують наперед під пікову паралельність.
why.en: Within a group a partition is read by one consumer to keep order. The partition count is planned upfront for peak parallelism.

#### 4

uk: Команда з 4 інженерів починає новий AI-продукт і пропонує одразу 8 мікросервісів. Що розумніше?
en: A team of 4 engineers starts a new AI product and proposes 8 microservices from day one. What is wiser?

- [ ] uk: 8 мікросервісів, бо так система одразу масштабується і її легше змінювати
  en: 8 microservices, because the system then scales from day one and is easier to change
- [x] uk: Modular monolith з чіткими межами модулів, а окремі сервіси виносити, коли є реальна причина: інший профіль навантаження (GPU, LLM-воркери), незалежний деплой чи окрема команда
  en: A modular monolith with clear module boundaries, splitting out services when there is a real reason: a different load profile (GPU, LLM workers), independent deploys or a separate team
- [ ] uk: Один моноліт без меж між модулями, бо межі можна провести пізніше без зусиль
  en: One monolith without module boundaries, since boundaries can be drawn later with no effort
- [ ] uk: Serverless-функцію на кожен endpoint, бо це те саме, що мікросервіси, але дешевше
  en: A serverless function per endpoint, since it is the same as microservices but cheaper

why.uk: Мікросервіси коштують мережевих збоїв, розподілених транзакцій, окремого деплою й observability на кожен сервіс. Чіткі межі модулів дозволяють винести сервіс пізніше без переписування.
why.en: Microservices cost network failures, distributed transactions, and separate deploys and observability per service. Clear module boundaries let you extract a service later without a rewrite.

#### 5

uk: Після зміни embedding-моделі треба перебудувати індекс з усіх подій `document.*` за останні 60 днів. Який брокер для цього підходить?
en: After an embedding model change you must rebuild the index from all `document.*` events of the last 60 days. Which broker fits?

- [ ] uk: SQS, бо можна збільшити retention черги до 60 днів
  en: SQS, because the queue retention can be raised to 60 days
- [ ] uk: RabbitMQ, бо він зберігає всі повідомлення після ack
  en: RabbitMQ, because it keeps every message after the ack
- [ ] uk: SNS, бо він зберігає історію опублікованих повідомлень для нових підписників
  en: SNS, because it keeps a history of published messages for new subscribers
- [x] uk: Kafka (або Kinesis) з відповідним retention: нова consumer group перечитує події з потрібного offset
  en: Kafka (or Kinesis) with a matching retention: a new consumer group replays events from the right offset

why.uk: SQS тримає повідомлення максимум 14 днів і видаляє їх після обробки, RabbitMQ видаляє після ack, SNS не зберігає історію. Replay — сильна сторона логу, а для черг джерелом правди лишається БД.
why.en: SQS keeps messages for at most 14 days and deletes them after processing, RabbitMQ deletes them after the ack, and SNS keeps no history. Replay is the log's strength; with queues the database stays the source of truth.

#### 6

uk: Замовлення в AI-сервісі проходить кроки: списати кредити, запустити генерацію, надіслати результат. Генерація впала після списання. Як координувати такий процес між сервісами?
en: An order in an AI service goes through steps: charge credits, run the generation, deliver the result. The generation failed after the charge. How do you coordinate such a process across services?

- [ ] uk: Розподілена транзакція через two-phase commit між усіма сервісами
  en: A distributed transaction with two-phase commit across all services
- [x] uk: Saga: кожен крок — локальна транзакція, а при збої виконуються компенсуючі дії, наприклад повернення кредитів
  en: A saga: each step is a local transaction, and on failure compensating actions run, such as refunding the credits
- [ ] uk: Повторювати генерацію безкінечно, доки вона не пройде, бо кредити вже списано
  en: Retry the generation forever until it succeeds, since the credits are already charged
- [ ] uk: Нічого не робити: клієнт сам звернеться в підтримку
  en: Do nothing: the client will contact support on their own

why.uk: 2PC між сервісами і брокерами майже не застосовний. Saga буває хореографією (сервіси реагують на події) або оркестрацією (координатор, наприклад Temporal), і кожен крок має компенсацію.
why.en: 2PC across services and brokers is rarely practical. A saga is either choreographed (services react to events) or orchestrated (a coordinator such as Temporal), and every step has a compensation.

## Skill: ml-basics

uk: Основи Machine Learning
en: Machine learning basics
requires: python

### Description

uk: Supervised і unsupervised learning, classification і regression, features і labels, NumPy і Pandas, розбиття на train/validation/test, cross-validation, overfitting і underfitting, regularization, data leakage, data drift, loss functions і gradient descent, метрики (precision, recall, F1, confusion matrix, ROC-AUC), pipelines у scikit-learn, нейромережі та backpropagation на концептуальному рівні. Без цього неможливо чесно оцінити якість моделі, класифікатора чи навіть RAG-системи.
en: Supervised and unsupervised learning, classification and regression, features and labels, NumPy and Pandas, train/validation/test splits, cross-validation, overfitting and underfitting, regularization, data leakage, data drift, loss functions and gradient descent, metrics (precision, recall, F1, confusion matrix, ROC-AUC), scikit-learn pipelines, and neural networks and backpropagation at concept level. Without this you cannot honestly evaluate a model, a classifier or even a RAG system.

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

uk: Основи NLP, токени й tokenization, word і sentence embeddings та векторні представлення, cosine similarity, transformer на рівні концепцій (self-attention, multi-head attention, encoder і decoder), pretraining та inference (autoregressive генерація, prefill проти decode, KV cache, causal masking), context window, sampling (temperature, top-p), hallucinations і різниця між pretraining та instruction tuning. Це ментальна модель, без якої промпти, RAG і агенти перетворюються на шаманство.
en: NLP fundamentals, tokens and tokenization, word and sentence embeddings and vector representations, cosine similarity, the transformer at concept level (self-attention, multi-head attention, encoder and decoder), pretraining and inference (autoregressive generation, prefill vs decode, the KV cache, causal masking), the context window, sampling (temperature, top-p), hallucinations, and pretraining vs instruction tuning. This is the mental model without which prompts, RAG and agents turn into guesswork.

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

uk: Чим принципово відрізняється self-attention у моделі GPT/Llama (decoder-only) від класичного BERT-encoder?
en: What is the fundamental difference between self-attention in a GPT/Llama (decoder-only) model and in a classic BERT encoder?

- [ ] uk: У decoder-only увага рахується лише між першим і останнім токеном, а в encoder — між усіма парами
  en: In a decoder-only model attention is computed only between the first and the last token, while in an encoder it is between all pairs
- [ ] uk: Decoder-only моделі не використовують attention, а лише рекурентні шари, які читають токени зліва направо
  en: Decoder-only models do not use attention, only recurrent layers that read tokens left to right
- [x] uk: У decoder-only causal mask дозволяє токену бачити лише попередні токени, а encoder бачить увесь текст в обидва боки
  en: In a decoder-only model a causal mask lets a token see only earlier tokens, while an encoder sees the whole text in both directions
- [ ] uk: Encoder використовує causal mask, щоб генерувати текст по одному токену, а decoder-only бачить увесь текст одразу
  en: An encoder uses a causal mask to generate text one token at a time, while a decoder-only model sees the whole text at once

why.uk: Causal mask забороняє дивитися вперед, тож decoder-only модель можна навчати передбачати наступний токен і генерувати текст авторегресивно. Encoder (BERT) бачить контекст з обох боків. Це не привʼязує ролі жорстко: багато сучасних embedding-моделей побудовані на decoder-only LLM.
why.en: The causal mask forbids looking ahead, so a decoder-only model can be trained to predict the next token and generate text autoregressively. An encoder (BERT) sees context on both sides. The roles are not rigidly tied to the architecture: many modern embedding models are built on decoder-only LLMs.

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

uk: Структури даних і складність: Big-O за часом і памʼяттю, вартість операцій `list`, `dict`, `set`, `deque`, `heapq`, `bisect` і `collections` (`Counter`, `defaultdict`, `OrderedDict`). Базові патерни задач: two pointers, sliding window, hashing, BFS/DFS по графах і сітках, binary search по відповіді, heap для top-k, інтервали та простий dynamic programming. Патерни рівня Middle: stack (дужки, monotonic stack для «наступного більшого елемента»), звʼязні списки (reverse, fast/slow pointers), дерева (DFS, BFS по рівнях), prefix sums, backtracking (перестановки, підмножини), union-find і topological sort. Ідіоми Python, що економлять час на співбесіді (`enumerate`, `zip`, comprehensions, `sorted` з `key`, генератори). Як проходить live coding раунд: уточнити умову, розібрати приклади, вголос почати з brute force, потім оптимізувати й перевірити крайові випадки. AI-flavoured задачі: cosine top-k, простий токенізатор, LRU cache, rate limiter, streaming chunker.
en: Data structures and complexity: Big-O in time and memory, the cost of operations on `list`, `dict`, `set`, `deque`, `heapq`, `bisect` and `collections` (`Counter`, `defaultdict`, `OrderedDict`). Core problem patterns: two pointers, sliding window, hashing, BFS/DFS over graphs and grids, binary search on the answer, a heap for top-k, intervals and simple dynamic programming. Middle-level patterns: stack (brackets, a monotonic stack for "next greater element"), linked lists (reversal, fast/slow pointers), trees (DFS, level-order BFS), prefix sums, backtracking (permutations, subsets), union-find and topological sort. Python idioms that save time in an interview (`enumerate`, `zip`, comprehensions, `sorted` with `key`, generators). How a live coding round runs: clarify the problem, work through examples, start aloud with brute force, then optimise and test edge cases. AI-flavoured problems: cosine top-k, a simple tokenizer, an LRU cache, a rate limiter, a streaming chunker.

### Sources

- [Python wiki: TimeComplexity](https://wiki.python.org/moin/TimeComplexity)
- [Python docs: heapq](https://docs.python.org/3/library/heapq.html)
- [Python docs: collections](https://docs.python.org/3/library/collections.html)
- [Python docs: bisect](https://docs.python.org/3/library/bisect.html)
- [NeetCode: Roadmap](https://neetcode.io/roadmap)
- [Tech Interview Handbook: Coding interview prep](https://www.techinterviewhandbook.org/coding-interview-prep/)

### Tasks

- uk: Розвʼязати по 4–5 задач на кожен із 14 патернів (two pointers, sliding window, hashing, BFS/DFS, binary search, heap, intervals, DP, stack/monotonic stack, linked lists, trees, prefix sums, backtracking, union-find/topological sort), щоб разом вийшло щонайменше 60, і для кожної записати складність за часом і памʼяттю в docstring.
  en: Solve 4–5 problems for each of the 14 patterns (two pointers, sliding window, hashing, BFS/DFS, binary search, heap, intervals, DP, stack/monotonic stack, linked lists, trees, prefix sums, backtracking, union-find/topological sort) for at least 60 in total, and record the time and memory complexity of each in its docstring.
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

#### 7

uk: Дано масив чисел, треба для кожного елемента знайти найближчий елемент праворуч, що більший за нього, за O(n). Який підхід підходить?
en: Given an array of numbers, find for each element the nearest element to its right that is greater, in O(n). Which approach fits?

- [ ] uk: Два вкладені цикли: для кожного елемента шукати вправо, поки не знайдеться більший
  en: Two nested loops: for each element scan to the right until a greater one is found
- [ ] uk: Відсортувати масив і для кожного елемента взяти наступний за ним у відсортованому порядку
  en: Sort the array and for each element take the one after it in sorted order
- [x] uk: Monotonic stack: іти за індексами, а коли поточний елемент більший за вершину стеку, знімати її і записувати відповідь
  en: A monotonic stack: walk the indices, and when the current element is greater than the top, pop it and record the answer
- [ ] uk: Побудувати `heapq` з усіх елементів і по черзі діставати мінімум для кожної позиції
  en: Build a `heapq` of all elements and pop the minimum for each position in turn

why.uk: Кожен індекс заходить у стек і виходить із нього щонайбільше раз, тож загалом O(n). Вкладені цикли дають O(n²) у гіршому випадку, а сортування губить позиції елементів.
why.en: Each index is pushed and popped at most once, so the total is O(n). Nested loops are O(n²) in the worst case, and sorting loses the element positions.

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
requires: ai-system-design, algorithms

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

uk: На AI system design раунді в 45 хвилин ви 30 хвилин описували ingestion і chunking і не встигли до eval та вартості. Який розподіл часу був би кращим?
en: In a 45-minute AI system design round you spent 30 minutes on ingestion and chunking and never reached eval and cost. Which time split would have been better?

- [ ] uk: ~15 хв на ingestion і chunking, бо дані визначають якість, а решту часу порівну на eval і вартість
  en: ~15 min on ingestion and chunking, since data drives quality, and the rest split evenly between eval and cost
- [ ] uk: ~15 хв на eval і вартість одразу, а архітектуру описати за останні 10 хвилин
  en: ~15 min on eval and cost first, and describe the architecture in the last 10 minutes
- [x] uk: ~5–10 хв на вимоги, ~10 хв на high-level дизайн, ~15–20 хв на deep dive там, де цікавить інтервʼюера, ~5 хв на trade-offs, eval і вартість
  en: ~5–10 min on requirements, ~10 min on a high-level design, ~15–20 min on a deep dive where the interviewer is interested, ~5 min on trade-offs, eval and cost
- [ ] uk: ~2 хв на вимоги й увесь час на детальний дизайн одного компонента, щоб показати глибину
  en: ~2 min on requirements and all the rest on a detailed design of one component, to show depth

why.uk: Рубрика зазвичай покриває весь цикл: вимоги, архітектура, eval, latency і вартість, збої, rollout. Спершу короткі вимоги й наскрізний ескіз, потім глибина там, куди веде інтервʼюер, і наприкінці trade-offs; тоді не лишається порожніх розділів.
why.en: The rubric usually covers the whole cycle: requirements, architecture, eval, latency and cost, failure modes, rollout. Short requirements and an end-to-end sketch come first, then depth where the interviewer leads, and trade-offs at the end, so no section is left empty.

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

uk: Два оффери: A платить на 15% більше, але AI-фіча там — демо без eval і даних; B — менше, але є eval-інфраструктура і production-трафік. Як їх порівнювати?
en: Two offers: A pays 15% more, but its AI feature is a demo without eval or data; B pays less but has eval infrastructure and production traffic. How do you compare them?

- [ ] uk: Обрати A: різниця в 15% щороку накопичується, а досвід можна надолужити на наступному місці
  en: Choose A: the 15% gap compounds every year, and experience can be made up at the next job
- [x] uk: Порівняти за таблицею: гроші, реальні задачі й дані, ментори, ризики; зважити різницю в зарплаті проти досвіду з eval і production
  en: Compare with a table: money, real work and data, mentors, risks; weigh the pay gap against the eval and production experience
- [ ] uk: Обрати B завжди, бо production-досвід важливіший за гроші за будь-яких умов
  en: Always choose B, since production experience matters more than money under any conditions
- [ ] uk: Обрати той, де в стеку більше відомих AI-фреймворків, бо вони краще виглядають у резюме
  en: Choose the one with more well-known AI frameworks in the stack, since they look better on a CV

why.uk: Жодна відповідь не універсальна: рішення залежить від фінансових обмежень і того, що дасть наступний крок. Досвід з реальними даними, eval і production часто вартує більше за невелику різницю в зарплаті, бо визначає наступний оффер, але це варто прописати таблицею.
why.en: No answer is universal: the decision depends on your financial constraints and what the next step needs. Experience with real data, evals and production is often worth more than a small pay gap because it shapes the next offer, but write it down as a table.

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
