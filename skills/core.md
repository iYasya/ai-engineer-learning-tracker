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

- uk: Створити проєкт через `uv init`, додати `ruff`, `mypy` і `pytest` як dev-залежності (`uv add --dev ruff mypy pytest`), закомітити `uv.lock` і запускати код і тести через `uv run`. Runtime-залежності для задач цього рівня не потрібні: усе робиться на stdlib.
  en: Create a project with `uv init`, add `ruff`, `mypy` and `pytest` as dev dependencies (`uv add --dev ruff mypy pytest`), commit `uv.lock` and run the code and tests with `uv run`. The tasks at this level need no runtime dependencies: everything uses the standard library.
- uk: Описати доменну модель через `@dataclass(frozen=True, slots=True)` з `field(default_factory=...)` і переконатися, що `mypy --strict` не знаходить помилок.
  en: Model a domain object with `@dataclass(frozen=True, slots=True)` and `field(default_factory=...)`, and make `mypy --strict` pass.
- uk: Описати generic `Protocol` `Repository[T]` з `add`, `get`, `list`, написати дві реалізації без спільного базового класу (`InMemoryRepository` і `JsonFileRepository`) і один тест, параметризований обома; `mypy --strict` проходить.
  en: Define a generic `Protocol` `Repository[T]` with `add`, `get` and `list`, write two implementations with no shared base class (`InMemoryRepository` and `JsonFileRepository`) and one test parametrised over both; `mypy --strict` passes.
- uk: Написати decorator `retry(attempts=3, exceptions=(ValueError,))` з `functools.wraps` і `ParamSpec`; тести показують, що функція, яка падає двічі, повертає результат з третьої спроби, `__name__` збережено, а `reveal_type` у mypy показує оригінальну сигнатуру.
  en: Write a `retry(attempts=3, exceptions=(ValueError,))` decorator with `functools.wraps` and `ParamSpec`; tests show a function that fails twice succeeds on the third attempt and `__name__` is kept, and mypy's `reveal_type` shows the original signature.
- uk: Згенерувати скриптом лог-файл на ~1 GB, порахувати кількість рядків з `ERROR` через generator і через `f.readlines()` та вивести пікову памʼять обох варіантів (`tracemalloc.get_traced_memory()` або `/usr/bin/time -l`).
  en: Generate a ~1 GB log file with a script, count lines containing `ERROR` with a generator and with `f.readlines()`, and print the peak memory of both (`tracemalloc.get_traced_memory()` or `/usr/bin/time -l`).
- uk: Реалізувати context manager `timer(name)`, що логує час виконання блоку, двома способами (клас з `__enter__`/`__exit__` і `@contextmanager`); тести для обох перевіряють, що час логується і при винятку всередині блоку, а сам виняток не ковтається.
  en: Implement a `timer(name)` context manager that logs the block's duration, twice (a class with `__enter__`/`__exit__` and `@contextmanager`); tests for both check the time is logged even when the block raises and that the exception is not swallowed.
- uk: Побудувати ієрархію доменних винятків (`AppError` → `NotFound`, `ValidationFailed`), обгортати низькорівневі помилки через `raise ... from err` і перевірити, що traceback зберігає першопричину.
  en: Build a domain exception hierarchy (`AppError` → `NotFound`, `ValidationFailed`), wrap low-level errors with `raise ... from err`, and check that the traceback keeps the root cause.
- uk: Типізувати вкладену структуру (наприклад, конфіг з `TypedDict`, `Literal` і `dict[str, list[...]]`) так, щоб `mypy --strict` ловив опечатку в ключі та неприпустиме значення.
  en: Type a nested structure (for example, a config with `TypedDict`, `Literal` and `dict[str, list[...]]`) so that `mypy --strict` catches a typo in a key and an invalid value.

### Project

uk: CLI-аналізатор логів для файлу, згенерованого вашим скриптом із Task 5 (щонайменше 2 ГБ, рядки `<ISO-8601 timestamp> <LEVEL> <source>: <message>`, частина рядків зіпсована): (1) потоково читає файл через generators і за один прохід рахує записи за рівнями, зіпсовані рядки, top N джерел і першу та останню мітку часу; (2) видає статистику в JSON або CSV (`--format`, `--top`, `--output`) через спільний `Protocol` форматера з двома реалізаціями; (3) запускається як команда `log-analyzer` через entry point у `pyproject.toml` і повертає код 1 для відсутнього файлу та 2 для неправильних аргументів; (4) README фіксує пікову памʼять (`tracemalloc` або `/usr/bin/time -l`) для файлів 100 МБ і 2 ГБ, і вони відрізняються менш ніж у 2 рази; (5) код проходить `mypy --strict` і `ruff check`.
en: A log analyzer CLI for the file generated by your Task 5 script (at least 2 GB, lines `<ISO-8601 timestamp> <LEVEL> <source>: <message>`, some of them malformed): (1) it streams the file through generators and in one pass counts records per level, malformed lines, the top N sources and the first and last timestamp; (2) it outputs the stats as JSON or CSV (`--format`, `--top`, `--output`) through a shared formatter `Protocol` with two implementations; (3) it runs as the `log-analyzer` command via an entry point in `pyproject.toml` and returns exit code 1 for a missing file and 2 for bad arguments; (4) the README records peak memory (`tracemalloc` or `/usr/bin/time -l`) for a 100 MB and a 2 GB file, which differ by less than 2×; (5) the code passes `mypy --strict` and `ruff check`.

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

#### 9

uk: Клас оголошено як `@dataclass class Cart: items: list[str] = []`. Що станеться?
en: A class is declared as `@dataclass class Cart: items: list[str] = []`. What happens?

- [ ] uk: Усі екземпляри мовчки ділитимуть один список, як зі звичайним default-аргументом
  en: All instances silently share one list, just like a plain default argument
- [ ] uk: `@dataclass` сам загорне `[]` у `default_factory`, тож кожен екземпляр отримає новий список
  en: `@dataclass` wraps `[]` in a `default_factory` itself, so every instance gets a new list
- [x] uk: `ValueError` ще під час створення класу; потрібно `field(default_factory=list)`
  en: A `ValueError` at class creation; you need `field(default_factory=list)`
- [ ] uk: Помилку знайде лише mypy, а під час виконання клас працює без змін
  en: Only mypy reports it; at runtime the class works unchanged

why.uk: `dataclasses` відмовляється приймати `list`, `dict` чи `set` як default саме для того, щоб не повторити пастку спільного змінюваного значення. `default_factory` викликається окремо для кожного екземпляра.
why.en: `dataclasses` refuses a `list`, `dict` or `set` as a default precisely to avoid the shared mutable value trap. `default_factory` is called separately for every instance.

#### 10

uk: `it = map(str, [1, 2, 3])`, далі `a = list(it)` і `b = list(it)`. Чому дорівнює `b`?
en: `it = map(str, [1, 2, 3])`, then `a = list(it)` and `b = list(it)`. What is `b`?

- [x] `[]`
- [ ] `['1', '2', '3']`
- [ ] uk: `StopIteration` піднімається назовні з другого виклику `list`
  en: `StopIteration` propagates out of the second `list` call
- [ ] uk: `TypeError`, бо обʼєкт `map` не можна передати в `list` двічі
  en: `TypeError`, because a `map` object cannot be passed to `list` twice

why.uk: `map`, `filter`, `zip` і generators — це iterators: їх можна пройти лише один раз, після чого вони порожні. `list` сам обробляє `StopIteration` і просто повертає порожній список.
why.en: `map`, `filter`, `zip` and generators are iterators: they can be consumed only once and are empty afterwards. `list` handles `StopIteration` itself and simply returns an empty list.

#### 11

uk: `a = [[1], [2]]`, `b = a.copy()`, потім `b[0].append(9)`. Чому дорівнює `a`?
en: `a = [[1], [2]]`, `b = a.copy()`, then `b[0].append(9)`. What is `a`?

- [ ] `[[1], [2]]`
- [ ] `[[1], [2], [9]]`
- [ ] uk: `AttributeError`, бо `copy()` повертає незмінну копію списку
  en: `AttributeError`, because `copy()` returns an immutable copy of the list
- [x] `[[1, 9], [2]]`

why.uk: `copy()` робить shallow copy: новий зовнішній список, але ті самі вкладені обʼєкти. Для незалежної копії вкладених структур потрібен `copy.deepcopy`.
why.en: `copy()` makes a shallow copy: a new outer list holding the same inner objects. An independent copy of nested structures needs `copy.deepcopy`.

#### 12

uk: `class A`, `class B(A)`, `class C(A)`, `class D(B, C)`; кожен метод `hello` друкує імʼя класу і викликає `super().hello()` (крім `A`). У якому порядку буде друк для `D().hello()`?
en: `class A`, `class B(A)`, `class C(A)`, `class D(B, C)`; each `hello` method prints its class name and calls `super().hello()` (except in `A`). In what order does `D().hello()` print?

- [ ] `D B A C A`
- [x] `D B C A`
- [ ] `D B A`
- [ ] `D C B A`

why.uk: `super()` іде не до «батька», а до наступного класу в MRO екземпляра, а MRO для `D` — `D, B, C, A, object`. Тому `B` передає виклик у `C`, а `A` виконується лише раз.
why.en: `super()` goes not to "the parent" but to the next class in the instance's MRO, and the MRO of `D` is `D, B, C, A, object`. So `B` hands the call to `C`, and `A` runs only once.

#### 13

uk: Блок має вигляд `try: data = load() except OSError: ... else: process(data) finally: close()`. Коли виконається `process(data)`?
en: A block reads `try: data = load() except OSError: ... else: process(data) finally: close()`. When does `process(data)` run?

- [ ] uk: Завжди, після `except`, але перед `finally`
  en: Always, after `except` but before `finally`
- [ ] uk: Лише тоді, коли `except` перехопив `OSError`
  en: Only when `except` has caught an `OSError`
- [x] uk: Лише якщо `load()` не підняв винятку
  en: Only if `load()` raised no exception
- [ ] uk: Після `finally`, коли ресурс уже закрито
  en: After `finally`, once the resource is closed

why.uk: `else` виконується, лише якщо в `try` не було винятку, а `finally` — завжди. Код в `else` не потрапляє під `except`, тож його власні помилки `OSError` не будуть випадково перехоплені.
why.en: `else` runs only when `try` raised nothing, while `finally` always runs. Code in `else` is not covered by `except`, so its own `OSError` is not caught by accident.

#### 14

uk: Функцію оголошено як `def first[T](xs: list[T]) -> T` (синтаксис Python 3.12+). Який тип mypy виведе для `first([1, 2, 3])`?
en: A function is declared as `def first[T](xs: list[T]) -> T` (Python 3.12+ syntax). What type does mypy infer for `first([1, 2, 3])`?

- [ ] `object`
- [ ] `Any`
- [ ] `T`
- [x] `int`

why.uk: `T` — це type variable: checker звʼязує його з типом аргументу (`list[int]`) і підставляє той самий тип у результат. Саме так generics зберігають звʼязок між входом і виходом, на відміну від `Any`.
why.en: `T` is a type variable: the checker binds it to the argument's type (`list[int]`) and substitutes the same type in the result. That is how generics keep the link between input and output, unlike `Any`.

#### 15

uk: У проєкті з `pyproject.toml` і `uv.lock` ви запускаєте `uv run pytest`. Що робить uv?
en: In a project with `pyproject.toml` and `uv.lock` you run `uv run pytest`. What does uv do?

- [x] uk: Синхронізує `.venv` проєкту з lock-файлом і запускає `pytest` у цьому оточенні
  en: Syncs the project's `.venv` with the lock file and runs `pytest` in that environment
- [ ] uk: Ставить `pytest` у системний Python, бо `uv run` не працює з virtual environments
  en: Installs `pytest` into the system Python, because `uv run` does not use virtual environments
- [ ] uk: Запускає `pytest`, лише якщо `.venv` попередньо активовано через `source .venv/bin/activate`
  en: Runs `pytest` only if `.venv` was activated beforehand with `source .venv/bin/activate`
- [ ] uk: Оновлює всі залежності до найновіших версій і перезаписує `uv.lock` перед запуском
  en: Upgrades every dependency to the latest version and rewrites `uv.lock` before running

why.uk: `uv run` перевіряє, що lock-файл актуальний, а оточення йому відповідає, і виконує команду в `.venv` без ручної активації. Оновлення версій відбувається лише явно, через `uv lock --upgrade`.
why.en: `uv run` checks that the lock file is up to date and that the environment matches it, then runs the command in `.venv` without manual activation. Versions change only explicitly, with `uv lock --upgrade`.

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

#### 7

uk: Сервіс тримає в памʼяті мільйони дрібних обʼєктів-dataclass. Що дасть `@dataclass(slots=True)` і чим за це доведеться заплатити?
en: A service keeps millions of small dataclass objects in memory. What does `@dataclass(slots=True)` give, and what is the cost?

- [ ] uk: Обʼєкти стануть незмінними і hashable, але їх більше не можна буде серіалізувати через `pickle` чи `copy`
  en: The objects become immutable and hashable, but can no longer be serialized with `pickle` or cloned with `copy`
- [ ] uk: Атрибути зберігатимуться в C-масиві поза heap, тож GC перестане їх обходити, але сповільниться доступ
  en: Attributes are stored in a C array off the heap, so the GC skips them, but attribute access gets slower
- [x] uk: Менше памʼяті на екземпляр без `__dict__`, але нові атрибути додати не можна, і ламається `cached_property`
  en: Less memory per instance with no `__dict__`, but you cannot add new attributes and `cached_property` breaks
- [ ] uk: Пришвидшиться створення обʼєктів, але клас більше не можна успадковувати й використовувати з `Protocol`
  en: Object creation gets faster, but the class can no longer be subclassed or used with a `Protocol`

why.uk: `__slots__` замінює словник атрибутів на фіксовані слоти, що помітно зменшує памʼять на мільйонах екземплярів. Ціна — немає `__dict__`, тож динамічні атрибути й `functools.cached_property` (він пише саме в `__dict__`) не працюють.
why.en: `__slots__` replaces the attribute dict with fixed slots, which noticeably cuts memory across millions of instances. The cost is no `__dict__`, so dynamic attributes and `functools.cached_property` (which writes into `__dict__`) do not work.

#### 8

uk: Код перевіряє плагіни через `isinstance(obj, Exporter)`, де `Exporter` — `@runtime_checkable Protocol` з методом `export(self, data: bytes) -> str`. Яке обмеження треба розуміти?
en: Code checks plugins with `isinstance(obj, Exporter)`, where `Exporter` is a `@runtime_checkable Protocol` with `export(self, data: bytes) -> str`. Which limitation must you understand?

- [x] uk: `isinstance` перевіряє лише наявність методу `export`, а не його сигнатуру чи типи
  en: `isinstance` only checks that an `export` method exists, not its signature or types
- [ ] uk: `isinstance` з `Protocol` вимагає явного успадкування, інакше завжди повертає `False`
  en: `isinstance` with a `Protocol` needs explicit inheritance, otherwise it always returns `False`
- [ ] uk: `isinstance` викликає `export` з тестовими даними, тож перевірка має побічні ефекти
  en: `isinstance` calls `export` with sample data, so the check has side effects
- [ ] uk: `runtime_checkable` повністю перевіряє анотації, але працює лише під `mypy --strict`
  en: `runtime_checkable` fully checks annotations, but only works under `mypy --strict`

why.uk: Runtime-перевірка `Protocol` дивиться лише на наявність атрибутів, тож обʼєкт з `export(self)` без аргументів теж пройде. Сигнатури перевіряє тільки статичний type checker, а на межі з плагінами варто додати власну валідацію.
why.en: A runtime `Protocol` check only looks at which attributes exist, so an object with an argument-less `export(self)` passes too. Signatures are checked only by a static type checker; at a plugin boundary add your own validation.

#### 9

uk: Функція `def mean(xs: list[float]) -> float` отримує `ids: list[int]`, і mypy повідомляє про помилку, хоча `int` можна передати там, де чекають `float`. Яке рішення правильне?
en: A function `def mean(xs: list[float]) -> float` receives `ids: list[int]`, and mypy reports an error, although an `int` is accepted where a `float` is expected. What is the right fix?

- [ ] uk: Додати `# type: ignore`, бо це хибне спрацювання mypy, яке виправлять у новій версії
  en: Add `# type: ignore`, since this is a mypy false positive that a newer version will fix
- [ ] uk: Перетворювати аргумент через `[float(x) for x in ids]` у кожному місці виклику
  en: Convert the argument with `[float(x) for x in ids]` at every call site
- [ ] uk: Замінити анотацію на `list[Any]`, бо generics у Python не підтримують підтипи
  en: Change the annotation to `list[Any]`, because Python generics do not support subtypes
- [x] uk: Приймати `Sequence[float]`: функція лише читає, а `Sequence` коваріантна
  en: Accept `Sequence[float]`: the function only reads, and `Sequence` is covariant

why.uk: `list` інваріантний: якби `list[int]` був `list[float]`, функція могла б додати туди `1.5` і зламати список викликача. Read-only `Sequence` коваріантна, тому приймати найвужчий потрібний інтерфейс — і безпечно, і гнучко.
why.en: `list` is invariant: if `list[int]` were a `list[float]`, the function could append `1.5` and corrupt the caller's list. The read-only `Sequence` is covariant, so accepting the narrowest interface you need is both safe and flexible.

#### 10

uk: Worker обробляє батч: будує список із 10 млн дрібних обʼєктів, рахує результат і видаляє список. RSS процесу після цього майже не падає. Що відбувається і що робити?
en: A worker processes a batch: it builds a list of 10M small objects, computes a result and deletes the list. The process RSS barely drops afterwards. What is going on and what do you do?

- [ ] uk: Обʼєкти ще не звільнено, бо reference counting спрацьовує лише після виклику `gc.collect()`; викликати його після батчу
  en: The objects are not freed yet, because reference counting only kicks in after `gc.collect()`; call it after each batch
- [x] uk: Памʼять вільна для повторного використання, але allocator не віддає її ОС; обробляти батчі потоком або в subprocess
  en: The memory is free for reuse, but the allocator keeps it from the OS; stream batches or run each in a subprocess
- [ ] uk: Це відомий витік памʼяті в CPython, і його виправляє лише перехід на PyPy або на free-threaded збірку
  en: This is a known memory leak in CPython, and only switching to PyPy or to the free-threaded build fixes it
- [ ] uk: Обʼєкти потрапили в найстаршу generation GC, яку збирають лише при виході; викликати `gc.freeze()`
  en: The objects reached the GC's oldest generation, collected only at exit; call `gc.freeze()`

why.uk: Reference counting звільняє обʼєкти одразу, але pymalloc повертає арени ОС лише повністю порожніми, а фрагментація тримає їх зайнятими. Пікову памʼять зменшують потоковою обробкою або окремим процесом на батч, памʼять якого зникає з його завершенням.
why.en: Reference counting frees the objects at once, but pymalloc returns arenas to the OS only when fully empty, and fragmentation keeps them in use. Peak memory is cut by streaming or by a separate process per batch, whose memory goes away when it exits.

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

- uk: Запустити локально `httpbin` (`docker run -p 8080:8080 mccutchen/go-httpbin`), завантажити 50 разів `http://localhost:8080/delay/1` через `httpx.AsyncClient` і `asyncio.gather` та послідовно і вивести час обох варіантів.
  en: Run `httpbin` locally (`docker run -p 8080:8080 mccutchen/go-httpbin`), fetch `http://localhost:8080/delay/1` 50 times with `httpx.AsyncClient` and `asyncio.gather` and sequentially, and print the time of both.
- uk: Обмежити кількість одночасних запитів через `asyncio.Semaphore` і показати в логах, що в польоті не більше N запитів.
  en: Limit concurrent requests with `asyncio.Semaphore` and show in the logs that no more than N are in flight.
- uk: Обгорнути кожен запит в `asyncio.timeout(2)` і додати retry (3 спроби, exponential backoff з jitter); на локальному httpbin запити до `/delay/5` і `/status/503` мають у логах показати номер спроби й затримку перед нею, а потім фінальну помилку.
  en: Wrap each request in `asyncio.timeout(2)` and add retry (3 attempts, exponential backoff with jitter); against local httpbin, requests to `/delay/5` and `/status/503` must log each attempt number and its delay, then the final failure.
- uk: Переписати збір результатів на `asyncio.TaskGroup`, показати, що помилка однієї task скасовує решту, і обробити `ExceptionGroup` через `except*`.
  en: Rewrite result collection with `asyncio.TaskGroup`, show that one failing task cancels the rest, and handle the `ExceptionGroup` with `except*`.
- uk: Запустити 10 викликів `time.sleep(1)` через `asyncio.to_thread` і 4 обчислення суми простих чисел до 2 000 000 через `ProcessPoolExecutor` і `loop.run_in_executor`, поряд з корутиною-heartbeat, що друкує тік кожні 100 мс; вивести таблицю `variant | wall_time | heartbeat_ticks` для inline-виклику і винесеного.
  en: Run 10 `time.sleep(1)` calls via `asyncio.to_thread` and 4 sum-of-primes-up-to-2,000,000 computations via `ProcessPoolExecutor` and `loop.run_in_executor`, alongside a heartbeat coroutine ticking every 100 ms; print `variant | wall_time | heartbeat_ticks` for inline versus offloaded.
- uk: Увімкнути debug mode asyncio і зловити попередження про coroutine, яку не await-нули, та про повільний callback.
  en: Enable asyncio debug mode and catch the warnings for a never-awaited coroutine and a slow callback.

### Project

uk: Асинхронний HTTP-клієнт на `httpx2` і `asyncio`: (1) приймає список URL і виконує запити паралельно з лімітом одночасних запитів; (2) кожна спроба має timeout, а timeouts, 5xx і помилки транспорту повторюються з exponential backoff та jitter (4xx не повторюється); (3) помилка одного URL не валить батч, і клієнт повертає по одному результату на кожен URL у порядку вхідного списку; (4) збирає статистику часу (p50/p95, кількість успішних і невдалих запитів, retries); (5) щонайменше 15 unit tests на `pytest` не ходять у мережу (`httpx2.MockTransport`), а демо-скрипт проганяє 50 URL проти локального go-httpbin із Task 1 (`/delay/1`, `/delay/5`, `/status/503`) і друкує статистику; (6) код проходить `ruff` і `mypy --strict` і опублікований на GitHub.
en: An async HTTP client on `httpx2` and `asyncio`: (1) it takes a list of URLs and runs the requests in parallel with a concurrency limit; (2) every attempt has a timeout, and timeouts, 5xx and transport errors are retried with exponential backoff and jitter (4xx is not retried); (3) one failing URL does not fail the batch, and the client returns one result per URL in input order; (4) it collects timing stats (p50/p95, success and failure counts, retries); (5) at least 15 `pytest` unit tests never touch the network (`httpx2.MockTransport`), and a demo script runs 50 URLs against the local go-httpbin from Task 1 (`/delay/1`, `/delay/5`, `/status/503`) and prints the stats; (6) the code passes `ruff` and `mypy --strict` and is published on GitHub.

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

#### 7

uk: Усередині `async def handler()` код викликає `asyncio.run(fetch())`. Що станеться?
en: Inside `async def handler()` the code calls `asyncio.run(fetch())`. What happens?

- [ ] uk: `fetch()` виконається у вкладеному event loop, а зовнішній чекатиме на результат
  en: `fetch()` runs in a nested event loop while the outer one waits for the result
- [x] uk: `RuntimeError`: `asyncio.run` не можна викликати з уже запущеного event loop
  en: `RuntimeError`: `asyncio.run` cannot be called from a running event loop
- [ ] uk: `fetch()` стане окремою task на поточному loop, як після `create_task`
  en: `fetch()` becomes a separate task on the current loop, as with `create_task`
- [ ] uk: Код спрацює, але `asyncio.run` поверне coroutine замість результату
  en: It works, but `asyncio.run` returns a coroutine instead of the result

why.uk: `asyncio.run` створює новий event loop і призначений для точки входу програми. Усередині coroutine достатньо `await fetch()`.
why.en: `asyncio.run` creates a new event loop and is meant for the program's entry point. Inside a coroutine you simply `await fetch()`.

#### 8

uk: Coroutines `a()` і `b()` кожна чекає на мережу ~1 с. Скільки триватиме `await a(); await b()` порівняно з `await asyncio.gather(a(), b())`?
en: Coroutines `a()` and `b()` each wait ~1 s on the network. How long does `await a(); await b()` take compared with `await asyncio.gather(a(), b())`?

- [ ] uk: Обидва ~1 с, бо event loop сам перекриває будь-які два `await`, що йдуть поспіль
  en: Both ~1 s, because the event loop overlaps any two consecutive `await`s by itself
- [ ] uk: Обидва ~2 с, бо asyncio виконує coroutines в одному потоці по черзі
  en: Both ~2 s, because asyncio runs coroutines one by one on a single thread
- [ ] uk: Перший ~1 с, другий ~2 с, бо `gather` додає накладні витрати на tasks
  en: The first ~1 s, the second ~2 s, because `gather` adds task overhead
- [x] uk: Перший ~2 с, другий ~1 с, бо `gather` запускає обидві як tasks одночасно
  en: The first ~2 s, the second ~1 s, because `gather` runs both as tasks at once

why.uk: `await` чекає на завершення coroutine, перш ніж рядок піде далі, тож послідовні `await` додають час. `gather` загортає coroutines у tasks, і їхні очікування на мережу перекриваються.
why.en: `await` waits for the coroutine to finish before moving on, so sequential awaits add up. `gather` wraps the coroutines in tasks, and their network waits overlap.

#### 9

uk: Coroutine робить `t = asyncio.create_task(work())`, потім синхронно `print("x")`, потім `await other()`. Коли `work()` почне виконуватися?
en: A coroutine does `t = asyncio.create_task(work())`, then a synchronous `print("x")`, then `await other()`. When does `work()` start running?

- [x] uk: Коли поточна coroutine віддасть керування loop, тобто не раніше за `await`
  en: Once the current coroutine yields to the loop, so no earlier than the `await`
- [ ] uk: Миттєво всередині `create_task`, ще до того, як виконається `print("x")`
  en: Immediately inside `create_task`, before `print("x")` gets a chance to run
- [ ] uk: В окремому потоці паралельно з `print("x")`, бо task — це легкий thread ОС
  en: On a separate thread in parallel with `print("x")`, since a task is a light OS thread
- [ ] uk: Лише коли хтось виконає `await t`, до того task просто чекає
  en: Only when someone does `await t`; until then the task just waits

why.uk: `create_task` лише планує task на event loop. Вона отримає керування, коли поточна coroutine дійде до `await`, що справді призупиняє її, і не потребує, щоб на неї саму чекали.
why.en: `create_task` only schedules the task on the event loop. It gets control when the current coroutine reaches an `await` that actually suspends it, and it does not need to be awaited itself to run.

#### 10

uk: Код: `async with asyncio.timeout(5): await call_llm()`. Відповідь не прийшла за 5 секунд. Що станеться?
en: Code: `async with asyncio.timeout(5): await call_llm()`. No response arrives within 5 seconds. What happens?

- [ ] uk: `call_llm()` працюватиме у фоні далі, а блок одразу поверне `None`
  en: `call_llm()` keeps running in the background and the block returns `None`
- [ ] uk: Event loop примусово перерве потік, у якому виконується `call_llm()`
  en: The event loop forcibly interrupts the thread that runs `call_llm()`
- [x] uk: `call_llm()` буде скасовано, а з блоку вийде `TimeoutError`
  en: `call_llm()` is cancelled and a `TimeoutError` leaves the block
- [ ] uk: Блок чекатиме далі, а `TimeoutError` лише запишеться в лог
  en: The block keeps waiting and a `TimeoutError` is only logged

why.uk: Після дедлайну `asyncio.timeout` скасовує поточну task (`CancelledError` на найближчому `await`), а на виході з блоку перетворює скасування на вбудований `TimeoutError`.
why.en: At the deadline `asyncio.timeout` cancels the current task (`CancelledError` at the next `await`), and on leaving the block it turns the cancellation into the built-in `TimeoutError`.

#### 11

uk: Усередині `async with asyncio.TaskGroup() as tg:` одна task піднімає `ValueError`. Код навколо має `except ValueError:`. Чи спрацює він?
en: Inside `async with asyncio.TaskGroup() as tg:` one task raises `ValueError`. The surrounding code has `except ValueError:`. Does it catch it?

- [ ] uk: Так, `TaskGroup` прокидає перший виняток як є, а всі інші tasks у групі скасовує
  en: Yes, `TaskGroup` re-raises the first exception as is and cancels the other tasks
- [ ] uk: Так, але лише якщо в групі впала рівно одна task, а інакше потрібен `except*`
  en: Yes, but only if exactly one task in the group failed; otherwise `except*` is needed
- [ ] uk: Ні, `TaskGroup` ковтає винятки tasks і лише пише їх у лог event loop
  en: No, `TaskGroup` swallows task exceptions and only writes them to the loop's log
- [x] uk: Ні, помилка приходить у `ExceptionGroup`, тож потрібен `except* ValueError`
  en: No, errors arrive wrapped in an `ExceptionGroup`, so `except* ValueError` is needed

why.uk: `TaskGroup` завжди піднімає `ExceptionGroup`, навіть якщо впала одна task. `except*` вибирає з групи винятки потрібного типу.
why.en: A `TaskGroup` always raises an `ExceptionGroup`, even when only one task failed. `except*` picks the matching exceptions out of the group.

#### 12

uk: В async-сервісі треба викликати синхронний SDK, який робить блокуючий HTTP-запит. Як це зробити, не зупиняючи event loop?
en: An async service must call a synchronous SDK that makes a blocking HTTP request. How do you do it without stalling the event loop?

- [ ] uk: Обгорнути виклик в `async def` — тоді він сам стане неблокуючим для loop
  en: Wrap the call in an `async def` so that it becomes non-blocking for the loop by itself
- [x] uk: `await asyncio.to_thread(sdk.call, args)`, щоб виклик ішов в окремому потоці
  en: `await asyncio.to_thread(sdk.call, args)`, so the call runs on a separate thread
- [ ] uk: Викликати SDK через `asyncio.create_task(sdk.call(args))` без `await`
  en: Call the SDK through `asyncio.create_task(sdk.call(args))` without `await`
- [ ] uk: Поставити `await asyncio.sleep(0)` перед викликом SDK, щоб віддати керування
  en: Put `await asyncio.sleep(0)` before the SDK call to yield control

why.uk: Слово `async` не робить код неблокуючим: синхронний виклик однаково займе потік event loop. `to_thread` виконує його в thread pool, а coroutine чекає на результат, не блокуючи інші tasks.
why.en: The `async` keyword does not make code non-blocking: a synchronous call still occupies the event loop's thread. `to_thread` runs it in a thread pool while the coroutine awaits the result without blocking other tasks.

#### 13

uk: Дві coroutines виконують `v = self.count; await save(v + 1); self.count = v + 1`. Чому лічильник іноді «губить» інкременти, хоча потік один?
en: Two coroutines run `v = self.count; await save(v + 1); self.count = v + 1`. Why does the counter sometimes "lose" increments, even though there is only one thread?

- [ ] uk: Через GIL, який перемикає coroutines посеред присвоєння атрибута
  en: Because of the GIL, which switches coroutines in the middle of an assignment
- [ ] uk: Це неможливо: в одному потоці race conditions не виникають узагалі
  en: It cannot happen: race conditions do not occur on one thread
- [x] uk: На `await` loop перемикається, і обидві читають те саме `count`
  en: At `await` the loop switches, and both read the same `count`
- [ ] uk: `save` виконується в thread pool, тож запис іде паралельно
  en: `save` runs in a thread pool, so the write happens in parallel

why.uk: Між читанням і записом стоїть `await`, де інша coroutine може прочитати старе значення. Такі секції захищають `asyncio.Lock` або прибирають `await` між читанням і записом.
why.en: There is an `await` between the read and the write, where another coroutine can read the old value. Protect such sections with an `asyncio.Lock` or remove the `await` between the read and the write.

#### 14

uk: Ви запускаєте 20 запитів і хочете показувати кожен результат, щойно він готовий. Що для цього підходить?
en: You launch 20 requests and want to show each result as soon as it is ready. What fits this?

- [x] `for next_done in asyncio.as_completed(tasks): result = await next_done`
- [ ] uk: `results = await asyncio.gather(*tasks)`, бо він віддає результати в порядку готовності
  en: `results = await asyncio.gather(*tasks)`, since it returns results in completion order
- [ ] uk: `for t in tasks: result = await t`, бо `await` повертає першу готову task
  en: `for t in tasks: result = await t`, because `await` returns the first ready task
- [ ] uk: `asyncio.Semaphore(1)` навколо кожного запиту, щоб вони завершувалися по черзі
  en: `asyncio.Semaphore(1)` around each request so they finish one by one

why.uk: `as_completed` віддає awaitables у порядку завершення. `gather` чекає на всі й повертає результати в порядку аргументів, а не готовності.
why.en: `as_completed` yields awaitables in completion order. `gather` waits for all of them and returns results in argument order, not completion order.

#### 15

uk: Що робить `task.cancel()` з task, яка зараз чекає на `await client.get(url)`?
en: What does `task.cancel()` do to a task that is currently waiting on `await client.get(url)`?

- [ ] uk: Миттєво знищує task разом зі стеком, і блоки `finally` в ній не виконуються
  en: Destroys the task with its whole stack at once, so its `finally` blocks never run
- [ ] uk: Позначає task скасованою, але вона доходить до кінця і лише потім зупиняється
  en: Marks the task as cancelled, but it runs to completion and only then stops
- [ ] uk: Перериває потік ОС, у якому зараз виконується HTTP-запит цієї task
  en: Interrupts the OS thread that is currently running this task's HTTP request
- [x] uk: Кидає `CancelledError` у task на цьому `await`, і `finally` прибирає ресурси
  en: Throws `CancelledError` into the task at that `await`, so `finally` can clean up

why.uk: Скасування в asyncio кооперативне: це виняток усередині coroutine на точці очікування. Тому `try/finally` і `async with` закривають зʼєднання, а після очищення `CancelledError` треба прокинути далі.
why.en: Cancellation in asyncio is cooperative: it is an exception inside the coroutine at its suspension point. So `try/finally` and `async with` close connections, and after cleanup the `CancelledError` must propagate.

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

#### 6

uk: Виклик LLM має до 3 спроб з timeout 10 с кожна, а клієнт сервісу чекає щонайбільше 8 с. Як правильно побудувати timeouts?
en: An LLM call has up to 3 attempts with a 10 s timeout each, while the service's client waits at most 8 s. How should the timeouts be designed?

- [ ] uk: Лишити 10 с на спробу: retry важливіший за дедлайн клієнта, бо так більше відповідей дійдуть
  en: Keep 10 s per attempt: retries matter more than the client deadline, since more responses get through
- [ ] uk: Прибрати timeouts зовсім і покладатися на те, що клієнт сам закриє зʼєднання за 8 с
  en: Remove the timeouts and rely on the client closing the connection after 8 s by itself
- [x] uk: Загальний `asyncio.timeout` на всі спроби в межах 8 с, а всередині коротший timeout на кожну
  en: An overall `asyncio.timeout` across all attempts within 8 s, with a shorter one per attempt inside
- [ ] uk: Запускати всі 3 спроби одночасно через `gather` і брати першу відповідь
  en: Run all 3 attempts at once with `gather` and take the first response

why.uk: Timeout на спробу без загального дедлайну дає до 30 с роботи, яку клієнт уже покинув. Загальний бюджет обмежує всю операцію, а timeout на спробу лишає місце для retry. Без timeouts зависле зʼєднання тримає ресурси, навіть коли клієнт пішов.
why.en: A per-attempt timeout without an overall deadline allows up to 30 s of work the client has already abandoned. The overall budget bounds the whole operation, and the per-attempt timeout leaves room for a retry. Without timeouts a hung connection holds resources even after the client leaves.

#### 7

uk: Треба обробити 500 000 документів через API з лімітом 20 одночасних запитів. Код створює task на кожен документ і обмежує їх `Semaphore(20)`. Яка вада і що краще?
en: You must process 500,000 documents through an API limited to 20 concurrent requests. The code creates a task per document and limits them with `Semaphore(20)`. What is the flaw and what is better?

- [ ] uk: Вади немає: semaphore гарантує, що в памʼяті одночасно існує не більше 20 tasks
  en: No flaw: the semaphore guarantees that at most 20 tasks exist in memory at once
- [x] uk: Пів мільйона tasks одразу займають памʼять; краще N workers, що беруть документи з черги
  en: Half a million tasks take memory at once; N workers pulling from a queue are better
- [ ] uk: Semaphore у asyncio обмежує лише threads, тож запитів однаково буде 500 000 одночасно в польоті
  en: An asyncio semaphore only limits threads, so there will still be 500,000 requests in flight at once
- [ ] uk: Треба замінити semaphore на `asyncio.Lock`, бо він швидший при великій кількості tasks
  en: Replace the semaphore with an `asyncio.Lock`, because it is faster with many tasks

why.uk: Semaphore обмежує лише роботу всередині блоку, а всі 500 000 tasks і їхні coroutines створюються одразу. Фіксований пул workers з обмеженою чергою тримає памʼять сталою й природно дає backpressure.
why.en: A semaphore limits only the work inside the block, while all 500,000 tasks and their coroutines are created up front. A fixed pool of workers with a bounded queue keeps memory constant and naturally applies backpressure.

#### 8

uk: Запис у БД обгорнули в `await asyncio.shield(save(order))`, щоб скасування обробника його не перервало. Що `shield` гарантує насправді?
en: A database write is wrapped in `await asyncio.shield(save(order))` so that cancelling the handler does not interrupt it. What does `shield` actually guarantee?

- [ ] uk: Обробник більше не можна скасувати, доки `save` не завершиться повністю
  en: The handler can no longer be cancelled at all until the `save` call has fully completed
- [ ] uk: `save` гарантовано завершиться навіть під час shutdown процесу
  en: `save` is guaranteed to finish even if the whole process is shutting down
- [ ] uk: `save` виконується в окремому потоці, тож `CancelledError` до нього не дійде
  en: `save` runs on a separate thread, so a `CancelledError` can never reach it
- [x] uk: Скасування обробника не скасує `save`, але сам обробник отримає `CancelledError`
  en: Cancelling the handler leaves `save` running, but the handler still gets `CancelledError`

why.uk: `shield` захищає лише внутрішню task від скасування ззовні; той, хто чекає, все одно отримує `CancelledError`. Під час shutdown `asyncio.run` скасовує всі task, що лишилися, тож критичну роботу краще віддати в чергу або дочекатися її явно.
why.en: `shield` only protects the inner task from outside cancellation; the awaiter still gets `CancelledError`. On shutdown `asyncio.run` cancels all remaining tasks, so critical work belongs in a queue or must be awaited explicitly.

#### 9

uk: Async-сервіс викликає блокуючий драйвер через `asyncio.to_thread` у 200 одночасних запитах, кожен виклик триває ~1 с. Latency росте до кількох секунд. Чому?
en: An async service calls a blocking driver through `asyncio.to_thread` in 200 concurrent requests, each call taking ~1 s. Latency grows to several seconds. Why?

- [ ] uk: `to_thread` створює новий потік ОС на кожен виклик, і їх створення займає секунди
  en: `to_thread` creates a new OS thread per call, and creating all of them takes seconds
- [ ] uk: Потоки з `to_thread` тримають GIL увесь час очікування на мережу
  en: Threads from `to_thread` hold the GIL for the whole network wait
- [x] uk: Default executor має обмежену кількість workers, і решта викликів стоять у черзі
  en: The default executor has a capped number of workers, and the other calls queue up
- [ ] uk: `to_thread` виконує виклики по одному, бо event loop має лише один потік
  en: `to_thread` runs calls one at a time, because the event loop has only one thread

why.uk: `to_thread` використовує default `ThreadPoolExecutor` з `min(32, os.process_cpu_count() + 4)` workers (до Python 3.13 — `os.cpu_count()`), тож надлишок викликів чекає в черзі. Краще async-драйвер, а якщо його немає — свідомо розмірений власний executor.
why.en: `to_thread` uses the default `ThreadPoolExecutor` with `min(32, os.process_cpu_count() + 4)` workers (`os.cpu_count()` before Python 3.13), so excess calls wait in a queue. An async driver is better; failing that, a deliberately sized executor of your own.

#### 10

uk: В async-сервісі latency усіх ендпоінтів періодично стрибає до секунд, хоча CPU майже вільний, а зовнішні API відповідають швидко. Яка найімовірніша причина і як її знайти?
en: In an async service the latency of every endpoint periodically jumps to seconds, although the CPU is mostly idle and external APIs respond quickly. What is the likely cause and how do you find it?

- [ ] uk: Забагато tasks на loop; треба знизити ліміт semaphore і частіше перезапускати сервіс
  en: Too many tasks on the loop; lower the semaphore limit and restart the service more often
- [x] uk: Блокуючий виклик на loop; знайти через debug mode asyncio або вимір лагу loop
  en: A blocking call on the loop; find it with asyncio debug mode or by measuring loop lag
- [ ] uk: Збирач сміття зупиняє loop; вимкнути його через `gc.disable()` у продакшені
  en: The garbage collector stops the loop; turn it off with `gc.disable()` in production
- [ ] uk: Мало ядер для event loop; запустити його в кількох потоках одного процесу
  en: Too few cores for the event loop; run it on several threads in one process

why.uk: Синхронний I/O (драйвер, `requests`, читання файлу) в coroutine зупиняє всі запити, не навантажуючи CPU. Debug mode логує callbacks, довші за `slow_callback_duration` (100 мс), а метрика лагу loop показує, коли він не встигає.
why.en: Synchronous I/O (a driver, `requests`, a file read) in a coroutine stops every request without loading the CPU. Debug mode logs callbacks longer than `slow_callback_duration` (100 ms), and a loop-lag metric shows when the loop falls behind.

## Skill: testing

uk: Тестування з pytest
en: Testing with pytest
requires: python, backend-api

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

- uk: Написати функцію `parse_duration("1h30m") -> int` (секунди) і тест з `@pytest.mark.parametrize` на 6+ граничних випадків (порожній рядок, `0s`, лише хвилини, великі значення, невідома одиниця, відʼємне значення), де некоректні входи перевіряються через `pytest.raises(ValueError)`.
  en: Write `parse_duration("1h30m") -> int` (seconds) and a `@pytest.mark.parametrize` test with 6+ edge cases (empty string, `0s`, minutes only, large values, unknown unit, negative value), with invalid inputs checked via `pytest.raises(ValueError)`.
- uk: Винести спільні fixtures у `conftest.py`, зробити fixture з `yield`, що друкує setup/teardown, і запустити `pytest --setup-show` з `scope="function"` і `scope="session"`, показавши, що в першому випадку setup виконується для кожного тесту, а в другому — один раз.
  en: Move shared fixtures to `conftest.py`, write a `yield` fixture that prints setup/teardown, and run `pytest --setup-show` with `scope="function"` and `scope="session"`, showing setup runs per test in the first case and once in the second.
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

uk: Набір тестів для Document Management API з проєкту рівня 3 скілу backend-api (scaffold підключає його як path dependency): (1) щонайменше 25 тестів; (2) unit tests для services і security з autospecced repositories і storage (`create_autospec`, `AsyncMock`); (3) integration tests на справжньому PostgreSQL у контейнері Testcontainers з rollback після кожного тесту; (4) набір проходить з вимкненою мережею (`pytest-socket`, для integration tests дозволено лише localhost); (5) branch coverage пакета `document_api` не нижче 80% (`fail_under = 80`).
en: A test suite for the Document Management API from the backend-api level 3 project (the scaffold installs it as a path dependency): (1) at least 25 tests; (2) unit tests for services and security with autospecced repositories and storage (`create_autospec`, `AsyncMock`); (3) integration tests on a real PostgreSQL in a Testcontainers container with a rollback after each test; (4) the suite passes with networking disabled (`pytest-socket`, localhost only for the integration tests); (5) branch coverage of `document_api` is at least 80% (`fail_under = 80`).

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

#### 7

uk: Тест: `with pytest.raises(ValueError): parse("x"); assert cache == {}`. `parse` піднімає `ValueError`. Що з `assert`?
en: A test: `with pytest.raises(ValueError): parse("x"); assert cache == {}`. `parse` raises `ValueError`. What about the `assert`?

- [ ] uk: Він виконається після перехоплення винятку і перевірить кеш
  en: It runs after the exception is caught and checks the cache
- [x] uk: Він не виконається: блок завершується на рядку з винятком
  en: It never runs: the block ends at the line that raises
- [ ] uk: pytest позначить тест проваленим, бо `assert` у блоці заборонено
  en: pytest marks the test failed, because `assert` in the block is forbidden
- [ ] uk: Він виконається лише тоді, коли виняток не збігся за типом
  en: It runs only when the exception does not match the type

why.uk: Виняток виходить із блоку `with` одразу, тож решта рядків у ньому пропускаються мовчки. Перевірки після винятку пишуть уже поза блоком `pytest.raises`.
why.en: The exception leaves the `with` block immediately, so the remaining lines in it are silently skipped. Assertions after the exception belong outside the `pytest.raises` block.

#### 8

uk: Тест `assert total(0.1, 0.2) == 0.3` падає, хоча функція просто додає числа. Як правильно перевірити результат?
en: The test `assert total(0.1, 0.2) == 0.3` fails, although the function just adds the numbers. What is the right way to check the result?

- [ ] uk: `assert str(total(0.1, 0.2)) == "0.3"`, бо рядки порівнюються точно
  en: `assert str(total(0.1, 0.2)) == "0.3"`, since strings compare exactly
- [ ] uk: `assert int(total(0.1, 0.2)) == 0`, щоб позбутися дробової частини
  en: `assert int(total(0.1, 0.2)) == 0` to get rid of the fractional part
- [ ] uk: Позначити тест `xfail`, бо float у Python поводиться непередбачувано
  en: Mark the test `xfail`, since floats in Python behave unpredictably
- [x] uk: `assert total(0.1, 0.2) == pytest.approx(0.3)` з допуском похибки
  en: `assert total(0.1, 0.2) == pytest.approx(0.3)` with a tolerance

why.uk: `0.1 + 0.2` у двійковому float дає `0.30000000000000004`. `pytest.approx` порівнює з відносним допуском (за замовчуванням `1e-6`) і працює також зі списками та словниками чисел.
why.en: `0.1 + 0.2` in binary floating point is `0.30000000000000004`. `pytest.approx` compares with a relative tolerance (`1e-6` by default) and also works with lists and dicts of numbers.

#### 9

uk: Тест викликає `monkeypatch.setenv("API_KEY", "test")`. Що буде зі змінною після тесту?
en: A test calls `monkeypatch.setenv("API_KEY", "test")`. What happens to the variable after the test?

- [x] uk: pytest автоматично відновить попереднє значення або видалить змінну
  en: pytest automatically restores the previous value or removes the variable
- [ ] uk: Вона лишиться `"test"` до кінця запуску, тож скидати її треба вручну
  en: It stays `"test"` until the whole run ends, so you must reset it by hand
- [ ] uk: Вона запишеться в `.env` проєкту і діятиме при наступних запусках
  en: It is written to the project's `.env` and applies to later runs
- [ ] uk: Вона діє лише в дочірніх процесах, а не в самому процесі тесту
  en: It applies only to child processes, not to the test process itself

why.uk: `monkeypatch` записує кожну зміну (env, атрибути, `sys.path`) і відкочує її на teardown. Пряме `os.environ[...] = ...` у тесті протікає в наступні тести.
why.en: `monkeypatch` records every change (env, attributes, `sys.path`) and undoes it at teardown. A direct `os.environ[...] = ...` in a test leaks into later tests.

#### 10

uk: Функція пише звіт у файл за переданим шляхом. Як найпростіше дати тесту місце для запису?
en: A function writes a report to a file at a given path. What is the simplest way to give the test a place to write?

- [ ] uk: Писати в `/tmp/report.csv`, бо ця тека однаково очищується після перезавантаження
  en: Write to `/tmp/report.csv`, since that folder is cleared on reboot anyway
- [ ] uk: Писати в робочу теку проєкту і видаляти файл наприкінці тесту
  en: Write to the project's working folder and delete the file at the end of the test
- [x] uk: Fixture `tmp_path`: окрема тимчасова тека для кожного тесту як `pathlib.Path`
  en: The `tmp_path` fixture: a separate temporary folder per test as a `pathlib.Path`
- [ ] uk: Fixture `capsys`, бо вона перехоплює все, що код пише у файли
  en: The `capsys` fixture, because it captures everything the code writes to files

why.uk: `tmp_path` дає унікальну теку на кожен тест, тож паралельні запуски й повтори не конфліктують, а pytest сам прибирає старі теки. `capsys` перехоплює лише stdout і stderr.
why.en: `tmp_path` gives a unique folder per test, so parallel runs and reruns do not collide, and pytest cleans up old folders itself. `capsys` captures only stdout and stderr.

#### 11

uk: Чому в pytest пишуть звичайний `assert result == expected`, а не `self.assertEqual` як в `unittest`?
en: Why does pytest use a plain `assert result == expected` rather than `self.assertEqual` as in `unittest`?

- [ ] uk: `assertEqual` у pytest не підтримується і піднімає `AttributeError`
  en: `assertEqual` is not supported in pytest and raises `AttributeError`
- [ ] uk: Звичайний `assert` швидший, бо pytest вимикає його при запуску з `-O`
  en: A plain `assert` is faster, because pytest disables it when run with `-O`
- [ ] uk: Так pytest може запускати тести паралельно без спільного `self`
  en: That way pytest can run tests in parallel without a shared `self`
- [x] uk: pytest переписує `assert` і показує при падінні значення обох сторін
  en: pytest rewrites `assert` and shows the values of both sides on failure

why.uk: pytest під час імпорту тестових модулів переписує `assert`, тож у звіті видно проміжні значення й diff для колекцій. Окремі методи на кожен тип порівняння стають непотрібними.
why.en: pytest rewrites `assert` statements when importing test modules, so the report shows intermediate values and diffs for collections. Separate methods for every kind of comparison become unnecessary.

#### 12

uk: Тест retry-логіки задає `client.get.side_effect = [TimeoutError(), {"ok": True}]`. Як поводитиметься мок?
en: A retry test sets `client.get.side_effect = [TimeoutError(), {"ok": True}]`. How does the mock behave?

- [ ] uk: Кожен виклик повертає весь список, і код під тестом сам має розібрати його
  en: Every call returns the whole list, and the code under test must unpack it itself
- [x] uk: Перший виклик піднімає `TimeoutError`, другий повертає `{"ok": True}`
  en: The first call raises `TimeoutError`, the second returns `{"ok": True}`
- [ ] uk: Мок випадково обирає елемент списку на кожному виклику
  en: The mock picks a random list item on every call
- [ ] uk: Перший виклик повертає обʼєкт `TimeoutError`, не піднімаючи його
  en: The first call returns the `TimeoutError` object without raising it

why.uk: Ітерабельний `side_effect` віддає по елементу на виклик, а винятки (класи чи екземпляри) піднімає. Після вичерпання списку наступний виклик дасть `StopIteration`.
why.en: An iterable `side_effect` yields one item per call and raises the exceptions (classes or instances). Once the list is exhausted, the next call raises `StopIteration`.

#### 13

uk: У тесті async-сервісу залежність підмінили на `MagicMock()`, а код робить `await repo.load()`. Що станеться?
en: In a test of an async service, a dependency is replaced with `MagicMock()`, and the code does `await repo.load()`. What happens?

- [ ] uk: `MagicMock` сам розпізнає `await` і поверне інший `MagicMock`
  en: `MagicMock` recognizes the `await` by itself and returns another `MagicMock`
- [ ] uk: Тест зависне, бо мок ніколи не завершить очікування
  en: The test hangs, because the mock never finishes the await
- [x] uk: `TypeError`, бо результат виклику `MagicMock` не є awaitable
  en: `TypeError`, because a `MagicMock` call result is not awaitable
- [ ] uk: `await` поверне `None`, а тест мовчки пройде далі
  en: The `await` returns `None` and the test silently goes on

why.uk: Для async-методів потрібен `AsyncMock`: його виклик повертає coroutine, а `return_value` стає результатом `await`. `patch` з `autospec` або `spec` справжнього класу підставляє `AsyncMock` для `async def` методів сам.
why.en: Async methods need an `AsyncMock`: calling it returns a coroutine, and `return_value` becomes the result of `await`. `patch` with `autospec`, or a `spec` of the real class, uses `AsyncMock` for `async def` methods automatically.

#### 14

uk: Тест позначено `@pytest.mark.xfail(reason="bug #42")`, а баг уже виправили, і тест проходить. Що покаже pytest за замовчуванням?
en: A test is marked `@pytest.mark.xfail(reason="bug #42")`, the bug has been fixed, and the test now passes. What does pytest report by default?

- [ ] uk: Тест буде пропущено, бо `xfail` вимикає його виконання
  en: The test is skipped, because `xfail` disables running it
- [ ] uk: Увесь запуск упаде, бо тест порушив очікування, задане `xfail`
  en: The whole run fails, because the test broke the expectation set by `xfail`
- [ ] uk: `xfail`, бо результат визначає лише позначка, а не запуск
  en: `xfail`, because the marker alone decides the outcome, not the run
- [x] uk: `XPASS` без падіння запуску; з `strict=True` це стане помилкою
  en: `XPASS` without failing the run; with `strict=True` it becomes a failure

why.uk: На відміну від `skip`, `xfail` запускає тест і чекає падіння. Несподіваний успіх за замовчуванням лише позначається `XPASS`, тому `strict=True` (або `strict_xfail` у конфігу) нагадує прибрати застарілу позначку.
why.en: Unlike `skip`, `xfail` runs the test and expects it to fail. An unexpected pass is only reported as `XPASS` by default, so `strict=True` (or `strict_xfail` in the config) reminds you to remove the stale marker.

#### 15

uk: Fixture `db` має scope `function`. Тест просить `db` і `user`, а fixture `user` теж залежить від `db`. Скільки обʼєктів `db` створиться для цього тесту?
en: The `db` fixture has `function` scope. A test requests `db` and `user`, and the `user` fixture also depends on `db`. How many `db` objects are created for this test?

- [x] uk: Один: у межах scope pytest кешує fixture і віддає той самий обʼєкт
  en: One: within its scope pytest caches the fixture and hands out the same object
- [ ] uk: Два: окремо для тесту й для `user`, бо кожен запит створює нову копію
  en: Two: one for the test and one for `user`, since every request makes a new copy
- [ ] uk: Жодного: pytest видасть помилку, бо fixture не можна просити двічі
  en: None: pytest raises an error, because a fixture cannot be requested twice
- [ ] uk: Залежить від порядку аргументів: `db` першим дає один, `user` першим — два
  en: It depends on argument order: `db` first gives one, `user` first gives two

why.uk: pytest будує граф залежностей і створює кожну fixture один раз на її scope. Тому тест і `user` працюють з тим самим `db`, а дані, створені в `user`, видно в тесті.
why.en: pytest builds a dependency graph and creates each fixture once per its scope. So the test and `user` share the same `db`, and data created in `user` is visible in the test.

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

#### 6

uk: Після рефакторингу без зміни поведінки впали 40 тестів: усі перевіряли `assert_called_once_with` на внутрішніх helper-функціях. Що це каже про набір тестів?
en: After a refactoring that did not change behaviour, 40 tests failed: all of them checked `assert_called_once_with` on internal helper functions. What does this say about the suite?

- [ ] uk: Це нормально: тести мають падати на будь-яку зміну коду, інакше вони нічого не ловлять
  en: That is fine: tests should fail on any code change, otherwise they catch nothing
- [ ] uk: Треба замінити `assert_called_once_with` на `assert_called_with`, щоб тести були менш суворими
  en: Replace `assert_called_once_with` with `assert_called_with` to make the tests less strict
- [x] uk: Тести привʼязані до реалізації; краще перевіряти поведінку, а мокати лише зовнішні межі
  en: Tests are coupled to the implementation; check behaviour and mock only outer boundaries
- [ ] uk: Проблема в `autospec=True`: без нього моки не залежали б від сигнатур helper-функцій
  en: The issue is `autospec=True`: without it the mocks would not depend on helper signatures

why.uk: Тест, що перевіряє, які внутрішні функції викликано, фіксує реалізацію, а не результат, тож ламається на кожному рефакторингу й не ловить реальних помилок. Моки доречні на межах (мережа, час, зовнішні API), а решту перевіряють за результатом або станом.
why.en: A test that checks which internal functions were called pins the implementation, not the result, so it breaks on every refactoring and misses real bugs. Mocks belong at the boundaries (network, time, external APIs); the rest is checked by output or state.

#### 7

uk: Набір проходить послідовно, але з `pytest -n auto` (pytest-xdist) integration tests падають випадково. Що найімовірніше і як виправити?
en: The suite passes sequentially, but with `pytest -n auto` (pytest-xdist) the integration tests fail at random. What is most likely and how do you fix it?

- [ ] uk: xdist запускає тести в потоках, і GIL ламає їх; треба замінити його на `--forked`
  en: xdist runs tests in threads and the GIL breaks them; replace it with the `--forked` mode
- [ ] uk: xdist не підтримує fixtures зі scope `session`, тож їх треба перенести в кожен тест
  en: xdist does not support `session`-scoped fixtures, so move them into every single test
- [ ] uk: Паралельні тести завжди нестабільні; варто додати повтори через `pytest-rerunfailures`
  en: Parallel tests are always flaky by nature; add automatic reruns with `pytest-rerunfailures`
- [x] uk: Workers ділять одну БД чи файли; дати кожному власний ресурс через fixture `worker_id`
  en: Workers share one database or files; give each its own resource via the `worker_id` fixture

why.uk: xdist запускає кілька процесів, і кожен виконує fixtures зі scope `session` окремо, але зовнішні ресурси (БД, порти, файли) у них спільні. Окрема база чи префікс на кожен `worker_id` повертає ізоляцію.
why.en: xdist runs several processes, each executing `session`-scoped fixtures separately, but external resources (databases, ports, files) are shared. A separate database or prefix per `worker_id` restores isolation.

#### 8

uk: CI вимагає `--cov-fail-under=90`, coverage 93%, але баги в логіці регулярно проходять. Як перевірити, чи тести справді щось перевіряють?
en: CI enforces `--cov-fail-under=90`, coverage is 93%, yet logic bugs regularly slip through. How do you check whether the tests actually verify anything?

- [x] uk: Mutation testing (`mutmut`): вносить дрібні зміни в код і дивиться, чи впадуть тести
  en: Mutation testing (`mutmut`): it makes small code changes and checks whether tests fail
- [ ] uk: Підняти поріг до 100%, бо саме решта 7% непокритого коду і містить ці баги в логіці
  en: Raise the threshold to 100%, since the remaining 7% of uncovered code holds those bugs
- [ ] uk: Увімкнути `--cov-branch`, бо branch coverage гарантує, що результати кожної гілки перевірено
  en: Enable `--cov-branch`, because branch coverage guarantees that every branch's result is checked
- [ ] uk: Рахувати кількість `assert` на тест і вимагати щонайменше три в кожному
  en: Count the `assert`s per test and require at least three in each one

why.uk: Coverage показує лише виконаний код. Mutation testing змінює, скажімо, `>` на `>=`, і якщо жоден тест не впав, мутант «вижив» — отже, цю поведінку ніхто не перевіряє. Ціна — довгий запуск, тому його ганяють на критичних модулях або за розкладом.
why.en: Coverage shows only executed code. Mutation testing changes, say, `>` to `>=`, and if no test fails the mutant "survived", meaning nobody checks that behaviour. The cost is a long run, so it is used on critical modules or on a schedule.

#### 9

uk: Ви тестуєте chunker тексту для RAG з overlap між чанками. Приклади вручну проходять, але в продакшені трапляються втрачені символи на межах. Що найкраще знайде такі випадки?
en: You are testing a RAG text chunker with overlap between chunks. Hand-written examples pass, but in production characters get lost at chunk boundaries. What finds such cases best?

- [ ] uk: Snapshot-тест на одному великому реальному документі, щоб зафіксувати поточний вивід
  en: A snapshot test on one large real document to freeze the chunker's current output
- [ ] uk: Більше прикладів у `parametrize`, скопійованих з продакшн-логів за останній місяць
  en: More examples in `parametrize`, copied from the last month of production logs
- [ ] uk: Integration test зі справжньою vector DB, що перевіряє якість пошуку по чанках
  en: An integration test with a real vector DB that checks retrieval quality over the chunks
- [x] uk: Property-based тест (Hypothesis): чанки без overlap відтворюють вихідний текст
  en: A property-based test (Hypothesis): chunks minus overlap rebuild the input text

why.uk: Hypothesis генерує сотні входів, зокрема крайові (порожні рядки, Unicode, точні межі), і перевіряє властивості, а не конкретні виходи. Знайдений збій він зводить (shrinking) до мінімального прикладу. Snapshot лише фіксує поточну поведінку разом з її багами.
why.en: Hypothesis generates hundreds of inputs, including edge cases (empty strings, Unicode, exact boundaries), and checks properties rather than specific outputs. It shrinks a found failure to a minimal example. A snapshot only freezes the current behaviour, bugs included.

#### 10

uk: Код перевіряє, чи прострочений токен, через `datetime.now(UTC)`. Тести на межу «рівно 1 година» інколи падають. Яке рішення найнадійніше?
en: Code checks whether a token has expired with `datetime.now(UTC)`. Tests at the "exactly 1 hour" boundary sometimes fail. What is the most reliable fix?

- [ ] uk: Додати в тест допуск у кілька секунд навколо межі, щоб врахувати повільний CI
  en: Add a tolerance of a few seconds around the boundary in the test to allow for slow CI
- [x] uk: Передавати годинник як залежність (або `now` як параметр) і задавати час у тесті явно
  en: Pass a clock in as a dependency (or `now` as a parameter) and set the time explicitly in the test
- [ ] uk: Запускати ці тести лише вночі, коли CI-машини найменш навантажені
  en: Run these tests only at night, when the CI machines are least loaded
- [ ] uk: Замінити `datetime.now(UTC)` на `time.monotonic()`, бо він не залежить від годинника системи
  en: Replace `datetime.now(UTC)` with `time.monotonic()`, since it does not depend on the system clock

why.uk: Між створенням токена і перевіркою минає реальний час, тож тест на точну межу залежить від швидкості машини. Явний годинник робить час частиною входу, і межу можна перевірити детерміновано; `freezegun` чи `time-machine` — запасний варіант для коду, який не змінити. `monotonic` не дає календарного часу для expiry.
why.en: Real time passes between creating the token and checking it, so an exact-boundary test depends on machine speed. An explicit clock makes time part of the input, so the boundary is tested deterministically; `freezegun` or `time-machine` are a fallback for code you cannot change. `monotonic` gives no calendar time for expiry.

## Skill: backend-api

uk: FastAPI та Pydantic
en: FastAPI and Pydantic
requires: async-python, sql-postgres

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
- uk: Додати в `DocumentCreate` `field_validator` (title не порожній після `strip()`) і `model_validator` (`published_at` обовʼязковий, якщо `status="published"`); тести перевіряють 422 і правильний `loc` у тілі для кожного порушення.
  en: Add to `DocumentCreate` a `field_validator` (title non-empty after `strip()`) and a `model_validator` (`published_at` required when `status="published"`); tests check the 422 and the correct `loc` in the body for each violation.
- uk: Зробити залежності `get_session` (з `yield`) і `get_current_user` через `Depends` та підмінити їх у тестах через `app.dependency_overrides`.
  en: Write `get_session` (with `yield`) and `get_current_user` dependencies via `Depends`, and replace them in tests with `app.dependency_overrides`.
- uk: Створити виняток `DocumentNotFound` і `exception_handler`, що повертає 404 з тілом `{"error": {"code": "document_not_found", "message": "..."}}`; тест на `GET /documents/{неіснуючий id}` перевіряє статус і тіло.
  en: Create a `DocumentNotFound` exception and an `exception_handler` returning a 404 with body `{"error": {"code": "document_not_found", "message": "..."}}`; a test on `GET /documents/{missing id}` checks the status and body.
- uk: Після `POST /documents/upload` запускати через `BackgroundTasks` обробку, що рахує `sha256` і кількість слів і ставить `status="processed"`; спільний `httpx.AsyncClient` створювати в `lifespan` і закривати при shutdown (лог-рядок); тест показує, що одразу після відповіді `status="pending"`, а після завершення задачі — `processed`.
  en: After `POST /documents/upload`, run a `BackgroundTasks` job that computes `sha256` and the word count and sets `status="processed"`; create the shared `httpx.AsyncClient` in `lifespan` and close it on shutdown (log line); a test shows `status="pending"` right after the response and `processed` once the task finishes.
- uk: Налаштувати OpenAPI: tags, приклади запитів, коди відповідей для помилок, і перевірити результат у `/docs`.
  en: Tune the OpenAPI schema (tags, request examples, error response codes) and check the result in `/docs`.
- uk: Реалізувати `POST /auth/register` і `POST /auth/token` (OAuth2 password flow) з хешуванням через `pwdlib` (Argon2) і JWT через `PyJWT`, захистити endpoints документів `get_current_user`; тести: без токена — 401, з валідним — 200, з простроченим — 401.
  en: Implement `POST /auth/register` and `POST /auth/token` (OAuth2 password flow) with `pwdlib` (Argon2) hashing and `PyJWT` tokens, and protect the document endpoints with `get_current_user`; tests: no token gives 401, a valid one 200, an expired one 401.
- uk: Додати HTTP middleware, що присвоює кожному запиту `X-Request-ID` і пише структурований лог з методом, шляхом, статусом і тривалістю.
  en: Add an HTTP middleware that assigns every request an `X-Request-ID` and writes a structured log line with method, path, status and duration.
- uk: Перенести обробку після завантаження з `BackgroundTasks` у Celery-воркер з Redis (`acks_late=True`, `autoretry_for` з backoff, idempotency key = id документа) і додати `GET /jobs/{id}`; вбити воркер посеред задачі (`docker kill`) і показати, що після перезапуску задачу виконано рівно один раз; задати `broker_transport_options={"visibility_timeout": 30}`, інакше повторна доставка чекає типову 1 год.
  en: Move post-upload processing from `BackgroundTasks` into a Celery worker with Redis (`acks_late=True`, `autoretry_for` with backoff, idempotency key = document id) and add `GET /jobs/{id}`; kill the worker mid-task (`docker kill`) and show the job completes exactly once after restart; set `broker_transport_options={"visibility_timeout": 30}`, otherwise redelivery waits the default 1 h.
- uk: Реалізувати обробку документа як Temporal workflow з activities `parse`, `embed` і `summarize`, вбити воркер посеред виконання і показати, що після перезапуску workflow продовжується з незавершеної activity, а не з початку.
  en: Implement document processing as a Temporal workflow with `parse`, `embed` and `summarize` activities, kill the worker mid-run and show that after a restart the workflow continues from the unfinished activity, not from the start.

### Project

uk: Document Management API на FastAPI: (1) реєстрація й логін (OAuth2 password flow, `pwdlib` Argon2, `PyJWT`); (2) завантаження документів з лімітом розміру, метадані в PostgreSQL через async SQLAlchemy з міграціями Alembic, CRUD з перевіркою власника (чужий документ дає 404); (3) фонова обробка після завантаження (`BackgroundTasks`: `sha256`, кількість слів, `status` з `pending` у `processed`); (4) структура модулів routers / services / repositories, OpenAPI-документація з tags і кодами помилок, єдиний формат помилок `{"error": {"code", "message"}}` без витоку внутрішніх деталей; (5) JSON-логи з `X-Request-ID` і конфігурація через змінні середовища (`pydantic-settings`); (6) тести (з `dependency_overrides`) проходять без зовнішніх сервісів, а `docker compose up -d db`, `uv run alembic upgrade head` і `uv run uvicorn --factory document_api.main:create_app` запускають API на PostgreSQL.
en: A Document Management API on FastAPI: (1) sign-up and login (OAuth2 password flow, `pwdlib` Argon2, `PyJWT`); (2) document upload with a size limit, metadata in PostgreSQL through async SQLAlchemy with Alembic migrations, and CRUD with an ownership check (another user's document is a 404); (3) background processing after upload (`BackgroundTasks`: `sha256`, word count, `status` from `pending` to `processed`); (4) a routers / services / repositories module structure, OpenAPI docs with tags and error responses, and a single error format `{"error": {"code", "message"}}` that leaks no internals; (5) JSON logs with an `X-Request-ID` and configuration through environment variables (`pydantic-settings`); (6) the tests (with `dependency_overrides`) pass without external services, and `docker compose up -d db`, `uv run alembic upgrade head` and `uv run uvicorn --factory document_api.main:create_app` start the API against PostgreSQL.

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

#### 8

uk: Endpoint оголошено як `@app.get("/documents/{doc_id}")` з `def read(doc_id: int, limit: int = 10)`. Звідки FastAPI візьме `limit`?
en: An endpoint is declared as `@app.get("/documents/{doc_id}")` with `def read(doc_id: int, limit: int = 10)`. Where does FastAPI take `limit` from?

- [x] uk: З query string, наприклад `?limit=5`, бо його немає в шляху
  en: From the query string, e.g. `?limit=5`, since it is not in the path
- [ ] uk: З JSON-тіла запиту, бо параметр має значення за замовчуванням
  en: From the JSON request body, because the parameter has a default
- [ ] uk: Із заголовка `Limit`, бо прості типи читаються з headers
  en: From a `Limit` header, since simple types are read from headers
- [ ] uk: Нізвідки: параметри поза шляхом треба оголошувати через `Depends`
  en: Nowhere: parameters outside the path must be declared with `Depends`

why.uk: Параметр з імʼям із шляху стає path parameter, простий тип поза шляхом — query parameter, а Pydantic-модель — тілом. Headers і cookies оголошують явно через `Header()` і `Cookie()`.
why.en: A parameter named in the path is a path parameter, a simple type outside the path is a query parameter, and a Pydantic model is the body. Headers and cookies are declared explicitly with `Header()` and `Cookie()`.

#### 9

uk: І `get_current_user`, і `get_tenant` залежать від `get_session`, а endpoint залежить від обох. Скільки разів `get_session` виконається за один запит?
en: Both `get_current_user` and `get_tenant` depend on `get_session`, and the endpoint depends on both. How many times does `get_session` run per request?

- [ ] uk: Двічі, по разу для кожної залежності, тож вони отримають різні сесії
  en: Twice, once per dependency, so they get different sessions
- [x] uk: Один раз: FastAPI кешує результат залежності в межах запиту
  en: Once: FastAPI caches a dependency's result within one request
- [ ] uk: Один раз на весь час роботи застосунку, як singleton
  en: Once for the whole application lifetime, like a singleton
- [ ] uk: Жодного разу, бо вкладені залежності не підтримуються
  en: Never, because nested dependencies are not supported

why.uk: Спільна залежність обчислюється один раз на запит і передається всім, хто її просить, тож обидві отримають ту саму сесію. Вимкнути це можна через `Depends(get_session, use_cache=False)`.
why.en: A shared dependency is computed once per request and handed to everyone who asks for it, so both get the same session. You can turn this off with `Depends(get_session, use_cache=False)`.

#### 10

uk: Сервіс викликає зовнішній LLM API через `httpx.AsyncClient`. Де його створювати, щоб перевикористовувати зʼєднання?
en: A service calls an external LLM API through `httpx.AsyncClient`. Where should it be created so that connections are reused?

- [ ] uk: У кожному обробнику через `async with httpx.AsyncClient()`, бо так зʼєднання не протікають
  en: In every handler with `async with httpx.AsyncClient()`, so no connections leak
- [ ] uk: На рівні модуля під час імпорту, і закривати його не потрібно взагалі
  en: At module level on import, with no need to ever close it
- [ ] uk: У middleware, яке створює новий клієнт для кожного запиту
  en: In a middleware that creates a new client for every request
- [x] uk: У `lifespan`: створити до `yield`, закрити після, а тримати в `app.state`
  en: In `lifespan`: create it before `yield`, close it after, keep it in `app.state`

why.uk: `lifespan` виконується один раз на старті й зупинці, тож клієнт із пулом зʼєднань живе весь час роботи процесу і коректно закривається. Новий клієнт на кожен запит щоразу відкриває нові TCP- і TLS-зʼєднання.
why.en: `lifespan` runs once at startup and shutdown, so a client with its connection pool lives as long as the process and is closed cleanly. A new client per request opens fresh TCP and TLS connections every time.

#### 11

uk: У моделі `Period` є поля `start` і `end`, і треба перевірити, що `end` пізніше за `start`. Що вжити в Pydantic v2?
en: A `Period` model has `start` and `end` fields, and you must check that `end` is after `start`. What should you use in Pydantic v2?

- [ ] uk: `Field(gt="start")` на полі `end`, бо `gt` приймає імʼя іншого поля
  en: `Field(gt="start")` on `end`, since `gt` accepts another field's name
- [ ] uk: `ConfigDict(strict=True)`, бо strict mode перевіряє порядок дат
  en: `ConfigDict(strict=True)`, because strict mode checks date order
- [x] uk: `@model_validator(mode="after")`, що бачить уже провалідовану модель
  en: `@model_validator(mode="after")`, which sees the already validated model
- [ ] uk: Декоратор `@validator` з Pydantic v1, бо у v2 крос-польових перевірок немає
  en: The Pydantic v1 `@validator` decorator, as v2 has no cross-field checks

why.uk: Валідатор з `mode="after"` отримує готовий екземпляр з усіма полями, тож перевірка кількох полів пишеться просто, а помилка з нього у FastAPI теж дає 422. `@validator` у v2 застарів, а `gt` порівнює лише з константою.
why.en: A `mode="after"` validator receives the finished instance with every field, so a multi-field check reads naturally, and an error from it also becomes a 422 in FastAPI. `@validator` is deprecated in v2, and `gt` compares only with a constant.

#### 12

uk: LLM повернула JSON-рядок, який має відповідати моделі `Answer`. Як у Pydantic v2 розібрати й перевірити його?
en: An LLM returned a JSON string that should match the `Answer` model. How do you parse and validate it in Pydantic v2?

- [ ] uk: `Answer.model_construct(**json.loads(raw))`, бо це найшвидший і найнадійніший спосіб
  en: `Answer.model_construct(**json.loads(raw))`, as it is the fastest and safest way
- [x] uk: `Answer.model_validate_json(raw)`, що кидає `ValidationError` у разі невідповідності
  en: `Answer.model_validate_json(raw)`, which raises `ValidationError` on a mismatch
- [ ] uk: `Answer.model_dump_json(raw)`, що перетворює рядок на модель
  en: `Answer.model_dump_json(raw)`, which turns the string into a model
- [ ] uk: `Answer.parse_raw(raw)`, бо це рекомендований метод парсингу в Pydantic v2
  en: `Answer.parse_raw(raw)`, since it is the recommended parsing method in Pydantic v2

why.uk: `model_validate_json` парсить і валідує за один крок. `model_construct` пропускає валідацію, `model_dump_json` серіалізує модель у JSON, а `parse_raw` — застарілий API v1.
why.en: `model_validate_json` parses and validates in one step. `model_construct` skips validation, `model_dump_json` serialises a model to JSON, and `parse_raw` is the deprecated v1 API.

#### 13

uk: Конфігурацію описано як `class Settings(BaseSettings)` з pydantic-settings, і поле `database_url: str` не має значення за замовчуванням. Що буде, якщо змінну середовища `DATABASE_URL` не задано?
en: Configuration is a `class Settings(BaseSettings)` from pydantic-settings, and the field `database_url: str` has no default. What happens if the `DATABASE_URL` environment variable is not set?

- [ ] uk: Поле отримає порожній рядок, і помилка зʼявиться лише під час першого запиту до БД
  en: The field gets an empty string, and the error shows up only on the first DB query
- [ ] uk: pydantic-settings попросить ввести значення в терміналі
  en: pydantic-settings prompts for the value in the terminal
- [ ] uk: Поле стане `None`, бо змінні середовища завжди необовʼязкові
  en: The field becomes `None`, because environment variables are always optional
- [x] uk: Створення `Settings()` кине `ValidationError`, і застосунок не стартує
  en: Creating `Settings()` raises a `ValidationError` and the app fails to start

why.uk: `BaseSettings` валідує змінні середовища так само, як звичайна модель, тож відсутнє обовʼязкове поле — це помилка. Так конфігурацію перевіряють на старті (fail fast), а не посеред роботи.
why.en: `BaseSettings` validates environment variables like any model, so a missing required field is an error. Configuration is checked at startup (fail fast), not in the middle of serving traffic.

#### 14

uk: Після входу сервер видає JWT. Чи можна покласти в його payload API-ключ користувача до зовнішнього сервісу?
en: After login the server issues a JWT. Can the user's API key for an external service go into its payload?

- [ ] uk: Так, бо JWT зашифрований секретом сервера, і клієнт ніяк не може його прочитати
  en: Yes, because the JWT is encrypted with the server secret and the client cannot read it
- [x] uk: Ні: payload лише закодований base64url і підписаний, прочитати його може будь-хто
  en: No: the payload is only base64url-encoded and signed, so anyone can read it
- [ ] uk: Так, якщо термін дії токена не перевищує 15 хвилин
  en: Yes, as long as the token expires within 15 minutes
- [ ] uk: Ні, бо JWT не може містити жодних полів, крім `sub` і `exp`
  en: No, because a JWT cannot hold any fields other than `sub` and `exp`

why.uk: Підпис (наприклад HS256) гарантує лише, що payload не змінено. У токен кладуть ідентифікатор і claims на кшталт `sub` і `exp`, а секрети зберігають на сервері.
why.en: The signature (e.g. HS256) only guarantees the payload was not changed. A token carries an identifier and claims such as `sub` and `exp`, while secrets stay on the server.

#### 15

uk: Як зберігати паролі користувачів?
en: How should user passwords be stored?

- [ ] uk: Зашифрованими AES-ключем із конфігурації, щоб за потреби їх розшифрувати
  en: Encrypted with an AES key from config, so they can be decrypted when needed
- [ ] uk: Як `sha256(password)`, бо це криптографічна хеш-функція
  en: As `sha256(password)`, since it is a cryptographic hash function
- [x] uk: Повільним хешем із сіллю, як Argon2 або bcrypt, і перевіряти через verify
  en: With a slow salted hash such as Argon2 or bcrypt, checked with verify
- [ ] uk: Відкритим текстом у колонці з обмеженим доступом
  en: As plain text in a column with restricted access

why.uk: Швидкі хеші на кшталт SHA-256 дозволяють перебирати мільярди паролів на секунду на GPU, а шифрування падає разом із ключем. Повільний хеш із сіллю робить перебір дорогим, а перевірку роблять функцією verify бібліотеки, а не порівнянням рядків.
why.en: Fast hashes such as SHA-256 let attackers try billions of passwords per second on a GPU, and encryption falls together with its key. A slow salted hash makes brute force expensive, and checks use the library's verify function, not string comparison.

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

#### 5

uk: Воркер Celery з `acks_late=True` надіслав користувачу лист і впав до підтвердження задачі. Після рестарту задача виконалася знову, і лист прийшов двічі. Як правильно це розвʼязати?
en: A Celery worker with `acks_late=True` sent a user an email and crashed before acknowledging the task. After a restart the task ran again and the email arrived twice. What is the right fix?

- [ ] uk: Вимкнути `acks_late`, і тоді кожна задача гарантовано виконається рівно один раз, не двічі
  en: Turn off `acks_late`; then every task is guaranteed to run exactly once, never twice
- [ ] uk: Вимкнути retries, бо саме вони дублюють задачі після падіння воркера
  en: Turn off retries, since they are what duplicates tasks after a worker crash
- [x] uk: Прийняти at-least-once і зробити задачу ідемпотентною: ключ і запис про виконані кроки
  en: Accept at-least-once and make the task idempotent: a key plus a record of done steps
- [ ] uk: Перейти з Redis на RabbitMQ, бо RabbitMQ гарантує exactly-once
  en: Move from Redis to RabbitMQ, because RabbitMQ guarantees exactly-once

why.uk: Без `acks_late` задача підтверджується до виконання і при падінні просто губиться — це at-most-once. Exactly-once доставки черги не дають, тож дублікати прибирає ідемпотентність самої задачі.
why.en: Without `acks_late` the task is acknowledged before it runs and is simply lost on a crash, which is at-most-once. Queues do not give exactly-once delivery, so the task's own idempotency removes duplicates.

#### 6

uk: У Temporal workflow розробник прямо викликає LLM API і `datetime.now()`. Чому це помилка?
en: In a Temporal workflow a developer calls the LLM API and `datetime.now()` directly. Why is this a mistake?

- [ ] uk: Temporal забороняє мережу лише з міркувань безпеки, а результат був би той самий
  en: Temporal bans network access only for security reasons; the result would be the same
- [x] uk: Workflow відновлюється replay-ем історії і має бути детермінованим; I/O — в activities
  en: A workflow recovers by replaying history and must be deterministic; I/O goes in activities
- [ ] uk: Workflow виконується в одному потоці, і мережевий виклик заблокує всі інші workflows
  en: Workflows run on one thread, so a network call would block every other workflow
- [ ] uk: Це не помилка: Temporal автоматично кешує всі виклики всередині workflow між запусками
  en: It is not a mistake: Temporal automatically caches every call inside a workflow between runs

why.uk: Після падіння воркер заново виконує код workflow і звіряє його із записаною історією, тож інша відповідь LLM чи інший час ламають replay. Activities виконуються з retries, а їхні результати записуються в історію; для часу є `workflow.now()`.
why.en: After a crash the worker re-runs the workflow code and checks it against the recorded history, so a different LLM answer or time breaks the replay. Activities run with retries and their results are recorded in history; for time there is `workflow.now()`.

#### 7

uk: Сервіс видає stateless JWT зі строком дії 30 днів. Користувач повідомив, що його токен викрадено. Яке обмеження цього дизайну і як його зазвичай обходять?
en: A service issues stateless JWTs valid for 30 days. A user reports that their token was stolen. What is the limit of this design and how is it usually handled?

- [x] uk: JWT не відкликати до `exp` без стану на сервері; беруть короткі access і refresh tokens
  en: A JWT cannot be revoked before `exp` without server state; use short access plus refresh tokens
- [ ] uk: Достатньо змінити пароль користувача, і всі його видані JWT одразу стануть невалідними
  en: Changing the user's password is enough, and all their issued JWTs become invalid at once
- [ ] uk: Треба перейти з HS256 на RS256, бо асиметричні токени можна відкликати
  en: Switch from HS256 to RS256, since asymmetric tokens can be revoked
- [ ] uk: Видалити cookie в браузері користувача, і викрадений токен одразу перестане працювати
  en: Delete the cookie in the user's browser, and the stolen token stops working right away

why.uk: Підпис перевіряють без звернення до БД, тож сервер не знає про викрадення. Короткий access token обмежує шкоду, refresh tokens зберігають на сервері й можуть відкликати, а інший варіант — denylist за `jti`.
why.en: The signature is checked without a DB lookup, so the server cannot know about the theft. A short-lived access token limits the damage, refresh tokens are stored server-side and can be revoked, and another option is a denylist by `jti`.

#### 8

uk: LLM-провайдер почав віддавати 429, і всі 40 воркерів одразу повторюють кожен запит без паузи. Що не так і як правильно?
en: The LLM provider starts returning 429, and all 40 workers immediately retry every request with no pause. What is wrong and what is right?

- [ ] uk: Нічого: що швидше кожен повтор, то раніше запит нарешті пройде крізь ліміт
  en: Nothing: the faster each retry happens, the sooner the request gets through
- [ ] uk: Повторювати будь-яку помилку, включно з 400 і 422, до 20 разів без пауз
  en: Retry every error, including 400 and 422, up to 20 times with no delay
- [ ] uk: Перемкнути всі воркери на інший API-ключ того самого акаунта, щоб розподілити ліміт
  en: Switch every worker to another API key of the same account to spread load
- [x] uk: Retry storm: потрібні backoff з jitter і повтор лише 429, 5xx і timeouts
  en: A retry storm: use backoff with jitter and retry only 429, 5xx and timeouts

why.uk: Миттєві повтори від усіх воркерів лише подовжують перевантаження. Backoff із jitter розносить повтори в часі, `Retry-After` підказує паузу, 400 чи 422 повтор не виправить, а ліміти зазвичай рахують на акаунт, а не на ключ.
why.en: Instant retries from every worker only prolong the overload. Backoff with jitter spreads retries over time, `Retry-After` suggests the pause, a retry will not fix a 400 or 422, and limits are usually counted per account, not per key.

#### 9

uk: Structured output від LLM іноді не проходить валідацію Pydantic-моделі, і endpoint віддає 500. Яка стратегія найкраща?
en: Structured output from an LLM sometimes fails validation against the Pydantic model, and the endpoint returns a 500. What is the best strategy?

- [ ] uk: Змінити тип відповіді на `dict[str, Any]`, щоб валідація більше не падала
  en: Change the response type to `dict[str, Any]` so validation never fails again
- [x] uk: Ловити `ValidationError` і повторити з помилкою в prompt, обмеживши спроби
  en: Catch `ValidationError` and retry with the error in the prompt, capping attempts
- [ ] uk: Вимкнути валідацію через `model_construct`, бо LLM зазвичай повертає правильні поля
  en: Skip validation with `model_construct`, since the LLM usually returns the right fields
- [ ] uk: Повторювати запит до LLM без змін, доки відповідь не пройде валідацію
  en: Repeat the LLM call unchanged until the response passes validation

why.uk: Помилка валідації — корисний сигнал для моделі, тож повтор із нею часто вдається, а ліміт спроб тримає під контролем latency і вартість. Ослаблена схема лише переносить збій далі в код; де можливо, вмикають structured outputs провайдера.
why.en: The validation error is a useful signal for the model, so a retry with it often succeeds, and a cap on attempts keeps latency and cost under control. A loosened schema only pushes the failure further into the code; where possible, enable the provider's structured outputs.

#### 10

uk: `GET /documents/{id}` вимагає валідний токен, але повертає будь-який документ за id. Як правильно закрити цю діру?
en: `GET /documents/{id}` requires a valid token but returns any document by id. What is the right way to close this hole?

- [ ] uk: Перейти з цілих id на UUID, бо чужі UUID неможливо ні вгадати, ні перебрати
  en: Switch from integer ids to UUIDs, since nobody can guess another user's UUID
- [ ] uk: Перевіряти власника на фронтенді й не показувати користувачу посилань на чужі документи
  en: Check ownership in the frontend and never show links to other users' documents
- [x] uk: Фільтрувати за власником у запиті сервісу (`owner_id = user.id`) і віддавати 404
  en: Filter by owner in the service query (`owner_id = user.id`) and return a 404
- [ ] uk: Додати rate limit на endpoint, щоб ніхто не міг перебрати багато чужих id
  en: Add a rate limit on the endpoint so nobody can enumerate many foreign ids

why.uk: Автентифікація не дорівнює авторизації: власника перевіряє сервер на кожен запит, найнадійніше — у самому запиті до БД. UUID і rate limit лише ускладнюють перебір, а 404 замість 403 не розкриває, що документ існує.
why.en: Authentication is not authorization: the server checks ownership on every request, most reliably in the DB query itself. UUIDs and rate limits only make guessing harder, and a 404 instead of a 403 does not reveal that the document exists.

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

- uk: Написати `openapi.yaml` для `/documents`, `/collections` і `/collections/{id}/documents` (CRUD, іменники у множині, вкладеність ≤ 1 рівня, 201 з `Location`, 204, 404, 409, 422 де доречно) так, щоб `npx @redocly/cli lint openapi.yaml` проходив без помилок.
  en: Write `openapi.yaml` for `/documents`, `/collections` and `/collections/{id}/documents` (CRUD, plural nouns, nesting ≤ 1 level, 201 with `Location`, 204, 404, 409, 422 where they fit) so that `npx @redocly/cli lint openapi.yaml` passes with no errors.
- uk: Реалізувати cursor-пагінацію (keyset) з непрозорим `next_cursor`, фільтрами і сортуванням; показати, що offset-пагінація дає дублікати й пропуски, коли під час гортання додаються рядки.
  en: Implement cursor (keyset) pagination with an opaque `next_cursor`, filters and sorting; show that offset pagination produces duplicates and gaps when rows are inserted while paging.
- uk: Додати заголовок `Idempotency-Key` до `POST /generations`: зберігати ключ, хеш запиту і відповідь; повтор повертає ту саму відповідь без нового LLM-виклику, а той самий ключ з іншим тілом дає 422.
  en: Add an `Idempotency-Key` header to `POST /generations`: store the key, a request hash and the response; a retry returns the same response without a new LLM call, and the same key with a different body gives a 422.
- uk: Зробити `POST /summaries` асинхронним: 202 Accepted з `Location: /jobs/{id}`; `GET /jobs/{id}` повертає `status` і `poll_interval` (секунди), а після завершення — посилання на результат; тест проходить шлях pending → done.
  en: Make `POST /summaries` async: 202 Accepted with `Location: /jobs/{id}`; `GET /jobs/{id}` returns `status` and `poll_interval` (seconds) and, once done, a link to the result; a test walks pending → done.
- uk: Перевести помилки на RFC 9457 (`application/problem+json` з `type`, `title`, `status`, `detail`, `instance`) з request id і без внутрішніх деталей.
  en: Move errors to RFC 9457 (`application/problem+json` with `type`, `title`, `status`, `detail`, `instance`) with a request id and no internal details.
- uk: Додати `ETag` до `GET /documents/{id}`: `If-None-Match` дає 304, а `PATCH` з `If-Match` на застарілій версії дає 412 замість тихого перезапису.
  en: Add an `ETag` to `GET /documents/{id}`: `If-None-Match` gives a 304, and a `PATCH` with a stale `If-Match` gives a 412 instead of a silent overwrite.
- uk: У `/v2/documents` перейменувати `title` на `name`, залишити `/v1` робочим із заголовками `Deprecation` і `Sunset` (тест їх перевіряє) і записати в `docs/api-compat.md` щонайменше 6 правил «сумісна / несумісна зміна».
  en: In `/v2/documents` rename `title` to `name`, keep `/v1` working with `Deprecation` and `Sunset` headers (a test checks them), and write at least 6 compatible/incompatible change rules in `docs/api-compat.md`.
- uk: Описати `.proto` для `DocumentService` з unary `GetDocument` і server-streaming `Summarize`, що стрімить токени; згенерувати код через `grpcio-tools` і написати async-сервер (`grpc.aio`) і клієнт.
  en: Write a `.proto` for a `DocumentService` with a unary `GetDocument` and a server-streaming `Summarize` that streams tokens; generate code with `grpcio-tools` and write an async server (`grpc.aio`) and client.
- uk: Додати в gRPC deadlines і cancellation: клієнт ставить `timeout=2`, а сервер перевіряє `context.cancelled()` і зупиняє стрім LLM; тест показує `DEADLINE_EXCEEDED` у клієнта і лог «cancelled» на сервері.
  en: Add gRPC deadlines and cancellation: the client sets `timeout=2` and the server checks `context.cancelled()` and stops the LLM stream; a test shows `DEADLINE_EXCEEDED` on the client and a "cancelled" log on the server.
- uk: Замапити доменні помилки на `NOT_FOUND`, `INVALID_ARGUMENT`, `RESOURCE_EXHAUSTED`, `UNAVAILABLE` і додати server interceptor, що відхиляє запит без `authorization` metadata (`UNAUTHENTICATED`) і логує метод і тривалість; по тесту на кожен код.
  en: Map domain errors to `NOT_FOUND`, `INVALID_ARGUMENT`, `RESOURCE_EXHAUSTED` and `UNAVAILABLE`, and add a server interceptor that rejects calls without `authorization` metadata (`UNAUTHENTICATED`) and logs method and duration; one test per code.
- uk: Розвинути `.proto`: додати поле, видалити інше з `reserved`, і запустити `buf breaking` у CI так, щоб він ловив несумісну зміну.
  en: Evolve the `.proto`: add a field, remove another with `reserved`, and run `buf breaking` in CI so it catches an incompatible change.
- uk: Підняти GraphQL на Strawberry поруч із FastAPI з типами `Document`, `Chunk` і `Conversation`; показати N+1 у SQL-логах для вкладеного запиту і прибрати його через DataLoader.
  en: Serve GraphQL with Strawberry next to FastAPI with `Document`, `Chunk` and `Conversation` types; show the N+1 in the SQL logs for a nested query and remove it with a DataLoader.
- uk: Додати в Strawberry обмеження глибини (`QueryDepthLimiter`, max 5) і складності, вимкнути introspection при `ENV=production` і приймати лише persisted queries за hash; тести показують відмову для глибокого запиту, для `__schema` у production і для невідомого hash.
  en: Add depth (`QueryDepthLimiter`, max 5) and complexity limits in Strawberry, disable introspection when `ENV=production`, and accept only persisted queries by hash; tests show rejection for a deep query, for `__schema` in production and for an unknown hash.
- uk: Зробити mutation `createDocument(input: CreateDocumentInput)` з результатом-union `Document | ValidationError | NotFoundError`; тести перевіряють кожну гілку union.
  en: Build a `createDocument(input: CreateDocumentInput)` mutation with a union result `Document | ValidationError | NotFoundError`; tests cover each branch of the union.
- uk: Зробити GraphQL subscription, що стрімить токени відповіді через WebSocket, і той самий стрім через SSE-endpoint; записати таблицю `transport | client_lines_of_code | works_behind_nginx_default | reconnect_behaviour` за результатами власного запуску.
  en: Build a GraphQL subscription that streams answer tokens over WebSocket and the same stream over an SSE endpoint; record a table `transport | client_lines_of_code | works_behind_nginx_default | reconnect_behaviour` from your own runs.
- uk: Надсилати webhooks про завершення задач з HMAC-підписом і timestamp (Standard Webhooks) і retries з backoff; отримувач перевіряє підпис, відкидає старі timestamp і обробляє подію ідемпотентно за її id.
  en: Send job-completion webhooks with an HMAC signature and a timestamp (Standard Webhooks) and retries with backoff; the receiver verifies the signature, rejects old timestamps and handles the event idempotently by its id.
- uk: Реалізувати класифікацію документа як REST, gRPC і GraphQL (класифікатор — заглушка), зробити по 1000 запитів і записати таблицю `style | p50_ms | p95_ms | request_bytes | response_bytes` плюс 3–5 рядків «коли брати який стиль».
  en: Implement document classification as REST, gRPC and GraphQL (the classifier is a stub), send 1000 requests to each, and record `style | p50_ms | p95_ms | request_bytes | response_bytes` plus 3–5 lines on when to pick each style.

### Project

uk: AI Document Service з трьома контрактами над одним in-memory store і LLM-портом (`anthropic` SDK; у тестах fake LLM): (1) публічний REST API v1, спершу написаний як `openapi.yaml`: cursor-пагінація, `Idempotency-Key` на `POST /generations` (повтор не робить нового LLM-виклику), 202 Accepted з ресурсом `/jobs/{id}`, помилки RFC 9457, ETag з `If-Match` (412 на застарілу версію); (2) contract tests Schemathesis проти застосунку проходять без жодної помилки; (3) внутрішній gRPC-сервіс інференсу з unary `GetDocument` і server-streaming `Summarize`, deadlines і cancellation, що зупиняють LLM-стрім, мапінг доменних помилок на status codes, а `buf breaking` у CI падає на несумісній зміні `.proto`; (4) GraphQL BFF (Strawberry) для фронтенду з DataLoader (один виклик store на рівень вкладеності для 30 документів), лімітами глибини й складності і subscription, що стрімить відповідь; (5) README з таблицею `style | p50_ms | p95_ms | request_bytes | response_bytes` для 1000 запитів класифікації через кожен контракт (як у Task 17) і 3–5 рядками про те, чому кожен контракт отримав свій стиль. (Платний API, ~$1; тести використовують fake LLM.)
en: An AI Document Service with three contracts over one in-memory store and an LLM port (the `anthropic` SDK; a fake LLM in tests): (1) a public REST API v1 written first as `openapi.yaml`: cursor pagination, `Idempotency-Key` on `POST /generations` (a retry makes no new LLM call), 202 Accepted with a `/jobs/{id}` resource, RFC 9457 errors and ETags with `If-Match` (412 on a stale version); (2) Schemathesis contract tests against the app pass with no failures; (3) an internal gRPC inference service with a unary `GetDocument` and a server-streaming `Summarize`, deadlines and cancellation that stop the LLM stream, domain errors mapped to status codes, and `buf breaking` in CI that fails on an incompatible `.proto` change; (4) a GraphQL BFF (Strawberry) for the frontend with a DataLoader (one store call per nesting level for 30 documents), depth and complexity limits, and a subscription that streams the answer; (5) a README table `style | p50_ms | p95_ms | request_bytes | response_bytes` for 1000 classification requests through each contract (as in Task 17) and 3–5 lines on why each contract got its style. (Paid API, ~$1; tests use the fake LLM.)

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

- [ ] uk: 200 OK з порожнім тілом, а результат клієнт потім знайде сам у списку своїх ресурсів
  en: 200 OK with an empty body, and the client later finds the result in its list of resources
- [ ] uk: 201 Created з результатом, тримаючи зʼєднання відкритим до кінця генерації
  en: 201 Created with the result, keeping the connection open until generation ends
- [x] uk: 202 Accepted з `Location` на ресурс задачі, за яким клієнт стежить за статусом
  en: 202 Accepted with a `Location` pointing at a job resource where the client follows the status
- [ ] uk: 504 Gateway Timeout, щоб клієнт повторив той самий запит пізніше, коли задача завершиться
  en: 504 Gateway Timeout, so the client retries the same request later, once the job is done

why.uk: 202 означає «прийнято, але ще не виконано». Статус задачі можна опитувати з підказкою інтервалу (`poll_interval`), отримати через webhook або стрімити через SSE.
why.en: 202 means "accepted but not done yet". The job status can be polled with an interval hint (`poll_interval`), delivered by a webhook or streamed over SSE.

#### 3

uk: Чим `PUT` відрізняється від `PATCH`?
en: How does `PUT` differ from `PATCH`?

- [x] uk: `PUT` замінює ресурс повністю переданим представленням, `PATCH` змінює лише вказані поля
  en: `PUT` replaces the resource with the full representation sent, `PATCH` changes only the given fields
- [ ] uk: `PUT` створює нові ресурси за вказаним URL, а `PATCH` видаляє наявні поля чи ресурси повністю
  en: `PUT` creates new resources at the given URL, while `PATCH` deletes existing fields or whole resources
- [ ] uk: `PATCH` завжди ідемпотентний, бо змінює лише поля, а `PUT` — ні, бо перезаписує весь ресурс
  en: `PATCH` is always idempotent since it touches only fields, while `PUT` is not since it rewrites everything
- [ ] uk: Різниці немає: це синоніми з різних версій HTTP, і сервери обробляють їх однаково
  en: There is no difference: they are synonyms from different HTTP versions, and servers handle them alike

why.uk: Відсутнє в `PUT` поле означає, що його треба очистити, а в `PATCH` — що його не чіпають. `PATCH` не гарантує ідемпотентність, наприклад операція «додати елемент у список».
why.en: A field missing from a `PUT` means it should be cleared, while in a `PATCH` it means it is left alone. `PATCH` is not guaranteed idempotent, for example an "append to a list" operation.

#### 4

uk: Що лежить в основі gRPC?
en: What is gRPC built on?

- [ ] uk: HTTP/1.1 і JSON, як у REST, але з іншими URL і обовʼязковою схемою у форматі OpenAPI
  en: HTTP/1.1 and JSON, like REST, but with different URLs and a mandatory schema written in OpenAPI
- [ ] uk: WebSocket і текстові повідомлення у форматі GraphQL, які сервер парсить за SDL-схемою
  en: WebSocket and text messages in GraphQL format, which the server parses against an SDL schema
- [x] uk: HTTP/2 і бінарний protobuf з контрактом у `.proto`, з якого генерують клієнт і сервер
  en: HTTP/2 and binary protobuf with a `.proto` contract from which the client and server are generated
- [ ] uk: Власний TCP-протокол, який не проходить через проксі й потребує окремого порту на сервері
  en: A custom TCP protocol that cannot pass through proxies and needs a dedicated port on the server

why.uk: Звідси сильні сторони (компактні повідомлення, streaming в обидва боки, строгий контракт) і обмеження: браузер не викликає gRPC напряму, потрібен gRPC-Web або проксі.
why.en: This gives its strengths (compact messages, streaming both ways, a strict contract) and its limits: a browser cannot call gRPC directly and needs gRPC-Web or a proxy.

#### 5

uk: Яку проблему насамперед розвʼязує GraphQL?
en: What problem does GraphQL mainly solve?

- [ ] uk: Робить запити швидшими за REST завдяки бінарному формату й постійному зʼєднанню з сервером
  en: It makes requests faster than REST thanks to a binary wire format and a persistent server connection
- [x] uk: Клієнт одним запитом отримує саме ті поля й звʼязки, які йому потрібні, без over- і under-fetching
  en: A client gets exactly the fields and relations it needs in one request, without over- or under-fetching
- [ ] uk: Автоматично кешує всі відповіді на рівні HTTP, тож CDN віддає повторні запити без сервера
  en: It caches every response automatically at the HTTP level, so a CDN serves repeat queries without the server
- [ ] uk: Замінює базу даних, бо зберігає дані за схемою і сам виконує запити до таблиць
  en: It replaces the database, since it stores data by schema and runs the table queries itself

why.uk: Це зручно для фронтенду з багатьма повʼязаними сутностями. Ціна — складніше HTTP-кешування (один endpoint, зазвичай `POST`), N+1 у resolvers і потреба обмежувати дорогі запити.
why.en: This suits a frontend with many related entities. The cost is harder HTTP caching (one endpoint, usually `POST`), N+1 in resolvers and the need to limit expensive queries.

#### 6

uk: Як краще стрімити токени LLM-відповіді в браузер для звичайного чату?
en: What is the better way to stream LLM answer tokens to the browser in a regular chat?

- [ ] uk: WebSocket, бо SSE не працює через HTTP і браузери блокують його за корпоративними проксі
  en: WebSocket, because SSE does not work over HTTP and browsers block it behind corporate proxies
- [ ] uk: gRPC server streaming напряму з браузера, бо protobuf стискає токени краще за текст
  en: gRPC server streaming directly from the browser, since protobuf compresses tokens better than text
- [ ] uk: Опитувати endpoint раз на 100 мс і дописувати нові токени, які зʼявилися з минулого запиту
  en: Poll an endpoint every 100 ms and append the new tokens that appeared since the previous request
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

#### 8

uk: Яка відповідь на помилку відповідає RFC 9457?
en: Which error response follows RFC 9457?

- [ ] uk: `200 OK` з тілом `{"success": false, "error": "not found"}`
  en: `200 OK` with the body `{"success": false, "error": "not found"}`
- [ ] uk: `404` з `Content-Type: text/html` і сторінкою помилки сервера
  en: `404` with `Content-Type: text/html` and the server's error page
- [ ] uk: `404` з `application/json` і повним traceback у полі `detail` для налагодження
  en: `404` with `application/json` and the full traceback in a `detail` field for debugging
- [x] uk: `404` з `application/problem+json` і `type`, `title`, `status`, `detail`
  en: `404` with `application/problem+json` and `type`, `title`, `status`, `detail`

why.uk: RFC 9457 (замінив RFC 7807) задає стандартний формат помилок, який клієнти розбирають однаково для різних API. `type` — URI виду помилки, а розширення на кшталт `errors` чи `request_id` додають окремими полями, без внутрішніх деталей.
why.en: RFC 9457 (which replaced RFC 7807) defines a standard error format that clients parse the same way across APIs. `type` is a URI for the error kind, and extensions such as `errors` or `request_id` are added as extra members, without internal details.

#### 9

uk: Один запит прийшов без токена, інший — з валідним токеном користувача, якому заборонено видаляти чужу колекцію. Які коди повернути?
en: One request has no token, and another has a valid token of a user who may not delete someone else's collection. Which codes should be returned?

- [ ] uk: Обидва 403, бо в обох випадках доступу до операції немає
  en: Both 403, since access to the operation is denied in both cases
- [x] uk: Без токена — 401 із `WWW-Authenticate`, без прав — 403
  en: No token: 401 with `WWW-Authenticate`; no permission: 403
- [ ] uk: Без токена — 403, бо доступ заборонено, а без прав — 401
  en: No token: 403, as access is denied; no permission: 401
- [ ] uk: Обидва 400, бо запит неможливо виконати в такому вигляді
  en: Both 400, since the request cannot be carried out as sent

why.uk: 401 означає «не автентифіковано, надайте облікові дані», а 403 — «ми знаємо, хто ви, але права немає». Якщо навіть існування ресурсу є секретом, замість 403 повертають 404.
why.en: 401 means "not authenticated, provide credentials", and 403 means "we know who you are, but you lack permission". When even the existence of a resource is secret, a 404 is returned instead of a 403.

#### 10

uk: `POST /collections` успішно створив колекцію. Яка відповідь найкраща?
en: `POST /collections` successfully created a collection. Which response is best?

- [x] uk: `201 Created` з `Location: /collections/{id}` і створеним ресурсом у тілі
  en: `201 Created` with `Location: /collections/{id}` and the new resource in the body
- [ ] uk: `200 OK` з рядком `"created"` у тілі, бо для клієнта важливий лише сам успіх
  en: `200 OK` with `"created"` in the body, since clients only care that it succeeded
- [ ] uk: `204 No Content`, бо клієнт і так знає дані, які щойно надіслав
  en: `204 No Content`, since the client already knows the data it just sent
- [ ] uk: `302 Found` з редиректом на список усіх колекцій користувача
  en: `302 Found` redirecting to the list of all the user's collections

why.uk: 201 каже, що ресурс створено, `Location` — де він живе, а тіло повертає згенеровані сервером поля (id, `created_at`) без додаткового `GET`.
why.en: 201 says a resource was created, `Location` says where it lives, and the body returns server-generated fields (id, `created_at`) without an extra `GET`.

#### 11

uk: Клієнт перевищив ліміт запитів до API. Як про це правильно повідомити?
en: A client has exceeded the API rate limit. How should this be reported?

- [ ] uk: `503 Service Unavailable`, бо сервер не може обробити запит
  en: `503 Service Unavailable`, since the server cannot handle the request
- [ ] uk: `403 Forbidden` до кінця доби, бо клієнт порушив правила
  en: `403 Forbidden` until the end of the day, since the client broke the rules
- [x] uk: `429 Too Many Requests` з `Retry-After`, коли можна пробувати знову
  en: `429 Too Many Requests` with `Retry-After` saying when to try again
- [ ] uk: `400 Bad Request` з текстом помилки й описом ліміту в тілі відповіді
  en: `400 Bad Request` with the error text and the limit in the response body

why.uk: 429 однозначно каже «забагато запитів», і коректний клієнт зробить паузу на `Retry-After`. 503 сигналізує про проблему сервера, а не клієнта, тож запускає інші сценарії повторів і алертів.
why.en: 429 clearly says "too many requests", and a well-behaved client pauses for `Retry-After`. 503 signals a server-side problem rather than the client's, so it triggers different retry and alerting paths.

#### 12

uk: В адмінці видалення реалізовано як посилання `GET /documents/42/delete`. Чим це погано?
en: An admin panel deletes documents through a link `GET /documents/42/delete`. Why is this bad?

- [ ] uk: `GET` не може мати параметрів у шляху, тож маршрут не працюватиме
  en: `GET` cannot have path parameters, so the route will not work
- [x] uk: `GET` має бути safe: його викликають prefetch, краулери чи кеш і видалять дані
  en: `GET` must be safe: prefetchers, crawlers or caches may call it and delete data
- [ ] uk: Нічим, якщо endpoint захищений авторизацією і доступний лише адмінам
  en: Nothing, as long as the endpoint requires authorization and is admin-only
- [ ] uk: `GET` повільніший за `DELETE`, бо проксі та браузери завжди кешують його відповіді
  en: `GET` is slower than `DELETE`, because proxies and browsers always cache its responses

why.uk: Відповідно до RFC 9110 `GET` — safe-метод, тобто не змінює стан, і інфраструктура на це покладається. Видалення робить `DELETE /documents/42`, а з браузерної форми — хоча б `POST`.
why.en: Under RFC 9110, `GET` is a safe method that does not change state, and infrastructure relies on that. Deletion is `DELETE /documents/42`, or at least a `POST` from a browser form.

#### 13

uk: Клієнт викликає gRPC-метод `Summarize` з deadline 2 секунди, а сервер не встигає. Що відбувається?
en: A client calls the gRPC method `Summarize` with a 2-second deadline, and the server does not finish in time. What happens?

- [ ] uk: Клієнт чекає далі, бо deadline — лише підказка для логів
  en: The client keeps waiting, because a deadline is only a hint for logs
- [ ] uk: Сервер автоматично повертає частковий результат зі статусом `OK` і закриває стрім
  en: The server automatically returns a partial result with status `OK` and closes the stream
- [x] uk: Клієнт отримує `DEADLINE_EXCEEDED`, а сервер бачить, що виклик скасовано
  en: The client gets `DEADLINE_EXCEEDED`, and the server sees the call as cancelled
- [ ] uk: gRPC перезапускає виклик на іншому сервері з новим deadline
  en: gRPC restarts the call on another server with a fresh deadline

why.uk: Deadline передається серверу разом із викликом, тож сервер може перевірити, чи клієнт ще чекає, і зупинити дорогу роботу. Без deadline завислий виклик може тримати ресурси необмежено довго.
why.en: The deadline travels to the server with the call, so the server can check whether the client is still waiting and stop expensive work. Without a deadline a stuck call can hold resources forever.

#### 14

uk: Ваш сервіс приймає webhooks від провайдера на публічний URL. Навіщо перевіряти HMAC-підпис і timestamp кожної події?
en: Your service receives webhooks from a provider at a public URL. Why verify the HMAC signature and the timestamp of each event?

- [ ] uk: Щоб розшифрувати тіло події, бо без ключа підпису воно лишається нечитабельним
  en: To decrypt the event body, which stays unreadable without the signing key
- [ ] uk: Щоб гарантувати, що події приходять строго в тому порядку, в якому їх створено
  en: To guarantee that events arrive strictly in the order they were created
- [ ] uk: Щоб стиснути payload і зменшити трафік між сервісами
  en: To compress the payload and reduce traffic between services
- [x] uk: Підпис доводить, що подія від провайдера, а timestamp захищає від replay
  en: The signature proves the provider sent it, and the timestamp blocks replays

why.uk: Будь-хто може надіслати POST на публічний URL, тож без підпису подію легко підробити. Старі timestamp відкидають, щоб перехоплений запит не можна було надіслати повторно, а підпис перевіряють по сирому тілу порівнянням зі сталим часом.
why.en: Anyone can POST to a public URL, so without a signature an event is easy to forge. Old timestamps are rejected so a captured request cannot be replayed, and the signature is checked over the raw body with a constant-time comparison.

#### 15

uk: GraphQL-запит просить `documents` і nullable-поле `usage`, але resolver `usage` впав. Що зазвичай отримає клієнт?
en: A GraphQL query asks for `documents` and the nullable field `usage`, but the `usage` resolver fails. What does the client usually get?

- [x] uk: HTTP 200 з `documents`, `usage: null` і помилкою в масиві `errors`
  en: HTTP 200 with `documents`, `usage: null` and the error in the `errors` array
- [ ] uk: HTTP 500 без даних, бо будь-яка помилка resolver скасовує весь запит
  en: HTTP 500 with no data, since any resolver error cancels the whole query at once
- [ ] uk: HTTP 404, бо поле `usage` не вдалося знайти
  en: HTTP 404, because the `usage` field could not be found
- [ ] uk: HTTP 200 з порожнім обʼєктом `data` і без жодних помилок
  en: HTTP 200 with an empty `data` object and no errors at all

why.uk: GraphQL повертає часткові дані: збій nullable-поля перетворюється на `null` плюс запис у `errors`. Тому клієнт не може покладатися лише на HTTP-статус, а очікувані бізнес-помилки часто моделюють як union-типи результату.
why.en: GraphQL returns partial data: a failing nullable field becomes `null` plus an entry in `errors`. So a client cannot rely on the HTTP status alone, and expected business errors are often modelled as union result types.

### Quiz: advanced

#### 1

uk: Клієнт надіслав `POST /generations`, отримав timeout і повторив запит. Сервер обробив обидва, і користувач заплатив двічі. Як це виправити?
en: A client sent `POST /generations`, got a timeout and retried. The server processed both and the user paid twice. How do you fix this?

- [ ] uk: Заборонити клієнтам повторювати запити після timeout і показувати користувачу помилку з проханням перевірити баланс
  en: Forbid clients from retrying after a timeout and show the user an error asking them to check their balance first
- [x] uk: `Idempotency-Key` від клієнта: сервер зберігає ключ і відповідь і на повтор повертає збережену відповідь
  en: A client-sent `Idempotency-Key`: the server stores the key and the response and returns the stored response on a retry
- [ ] uk: Замінити `POST` на `GET`, бо `GET` ідемпотентний і повтор не створить нової генерації
  en: Replace `POST` with `GET`, since `GET` is idempotent and a retry will not start a new generation
- [ ] uk: Збільшити timeout клієнта до кількох хвилин, щоб він дочекався відповіді й повторів не було
  en: Raise the client timeout to several minutes so it waits for the response and retries never happen

why.uk: Timeout не означає, що запит не виконався, тому повтори неминучі. Ключ ще повʼязують з хешем тіла запиту, щоб той самий ключ з іншим тілом давав помилку, а не чужу відповідь.
why.en: A timeout does not mean the request did not run, so retries are unavoidable. The key is also tied to a hash of the request body, so the same key with a different body gives an error, not someone else's response.

#### 2

uk: Стрічка документів гортається через `?offset=N&limit=20`, а нові документи додаються постійно. Що не так і що краще?
en: A document feed is paged with `?offset=N&limit=20` while new documents keep arriving. What is wrong and what is better?

- [ ] uk: Нічого: offset-пагінація стабільна, якщо є індекс за датою створення, а `limit` невеликий
  en: Nothing: offset pagination is stable as long as there is an index on the creation date and `limit` stays small
- [ ] uk: Збільшити `limit` до 1000, щоб клієнт отримав усе за один запит і сторінки не встигали зсунутися
  en: Raise `limit` to 1000 so the client gets everything in one request before the pages have time to shift
- [x] uk: Вставки зсувають сторінки, тож зʼявляються дублікати й пропуски, а великий `OFFSET` повільний. Краще keyset-пагінація з курсором
  en: Inserts shift the pages, producing duplicates and gaps, and a large `OFFSET` is slow. Keyset pagination with a cursor is better
- [ ] uk: Кешувати всі сторінки в Redis на першому запиті, щоб наступні сторінки бачили той самий знімок даних без нових вставок
  en: Cache every page in Redis on the first request, so later pages see the same snapshot of the data without new inserts

why.uk: Keyset-запит (`WHERE (created_at, id) < (:c, :i) ORDER BY ... LIMIT 20`) стабільний і використовує індекс на будь-якій глибині. Курсор роблять непрозорим, щоб можна було змінити його вміст.
why.en: A keyset query (`WHERE (created_at, id) < (:c, :i) ORDER BY ... LIMIT 20`) is stable and uses the index at any depth. The cursor is kept opaque so its contents can change.

#### 3

uk: GraphQL-запит повертає 50 документів з автором кожного, і в логах 51 SQL-запит. Як це виправити?
en: A GraphQL query returns 50 documents with each one's author, and the logs show 51 SQL queries. How do you fix it?

- [ ] uk: Перейти на REST, бо в GraphQL N+1 не виправляється: кожен resolver завжди робить власний запит
  en: Switch to REST, since N+1 cannot be fixed in GraphQL: every resolver always runs its own query
- [ ] uk: Завжди завантажувати авторів у resolver документів через `JOIN`, навіть коли клієнт їх зовсім не запитав
  en: Always load authors in the documents resolver with a `JOIN`, even when the client did not request them
- [ ] uk: Кешувати кожного автора в Redis на 24 години, щоб повторні запити до БД зникли самі
  en: Cache each author in Redis for 24 hours so the repeated database queries go away on their own
- [x] uk: DataLoader: resolvers просять авторів за id, а loader збирає їх у пачку і робить один запит `WHERE id IN (...)`
  en: A DataLoader: resolvers ask for authors by id and the loader batches them into one `WHERE id IN (...)` query

why.uk: Resolver поля не знає про сусідні обʼєкти, тому N+1 — природна проблема GraphQL. DataLoader групує запити в межах одного request і кешує їх лише на цей request.
why.en: A field resolver does not know about sibling objects, so N+1 is a natural GraphQL problem. A DataLoader batches lookups within one request and caches them only for that request.

#### 4

uk: Публічний GraphQL endpoint впав від запиту з вкладеністю 15 рівнів (`documents { chunks { document { chunks ... } } }`). Що мало це запобігти?
en: A public GraphQL endpoint went down from a query nested 15 levels deep (`documents { chunks { document { chunks ... } } }`). What should have prevented it?

- [x] uk: Ліміти глибини і складності запиту, timeouts, а для власних клієнтів — persisted queries
  en: Query depth and complexity limits, timeouts, and persisted queries for first-party clients
- [ ] uk: Rate limit на кількість HTTP-запитів за хвилину з однієї IP, щоб клієнт не завалив сервер
  en: A per-IP rate limit on HTTP requests per minute, so one client cannot flood the server
- [ ] uk: Вимкнення HTTPS, щоб сервер не витрачав CPU на TLS і встигав обробляти глибокі запити
  en: Turning off HTTPS so the server spends no CPU on TLS and keeps up with deep queries
- [ ] uk: Більший сервер, бо GraphQL просто потребує більше памʼяті для розбору вкладених запитів
  en: A bigger server, since GraphQL simply needs more memory to parse nested queries

why.uk: Один GraphQL-запит може коштувати як тисячі REST-викликів, тому лічильник HTTP-запитів не захищає. Обмежують вартість самого запиту, а persisted queries дозволяють виконувати лише заздалегідь відомі запити.
why.en: One GraphQL query can cost as much as thousands of REST calls, so a counter of HTTP requests does not protect. The cost of the query itself is limited, and persisted queries allow only known queries to run.

#### 5

uk: У `.proto` видалили поле `string title = 3;`, а пізніше додали `int32 page_count = 3;`. Що станеться зі старими клієнтами?
en: In a `.proto`, the field `string title = 3;` was removed and later `int32 page_count = 3;` was added. What happens to old clients?

- [ ] uk: Нічого: protobuf зіставляє поля за назвою, тож старі клієнти просто перестануть бачити `title` у відповіді сервера
  en: Nothing: protobuf matches fields by name, so old clients simply stop seeing `title` in the server's responses
- [x] uk: Старі клієнти читатимуть поле 3 за старим типом: зіпсовані дані або помилка декодування. Номер треба було позначити `reserved`
  en: Old clients read field 3 with the old type: corrupted data or a decode error. The number should have been marked `reserved`
- [ ] uk: Сервер відмовиться стартувати, бо перевіряє сумісність `.proto` з усіма клієнтами, доки ті не оновляться
  en: The server refuses to start, because it checks `.proto` compatibility with every client until they all upgrade
- [ ] uk: gRPC автоматично конвертує `string` в `int32` під час декодування, а нечислові значення замінює на 0, тож нічого не зламається
  en: gRPC automatically converts `string` to `int32` while decoding and replaces non-numeric values with 0, so nothing breaks

why.uk: У бінарному форматі поле ідентифікується номером, а не назвою. `reserved` для номерів і назв плюс `buf breaking` у CI не дають повторно використати номер.
why.en: In the binary format a field is identified by its number, not its name. `reserved` for numbers and names plus `buf breaking` in CI prevent a number from being reused.

#### 6

uk: Система має публічний API для партнерів, внутрішні виклики між Python-сервісами з високим RPS і streaming, і фронтенд, який збирає екран з багатьох сутностей. Який розподіл стилів розумний?
en: A system has a public API for partners, internal calls between Python services with high RPS and streaming, and a frontend that builds screens from many entities. Which split of styles makes sense?

- [ ] uk: GraphQL усюди, бо він найгнучкіший і один endpoint покриває і партнерів, і сервіси
  en: GraphQL everywhere, since it is the most flexible and one endpoint serves partners and services alike
- [ ] uk: gRPC усюди, бо він найшвидший, а партнери згенерують клієнти з `.proto`-файлів
  en: gRPC everywhere, since it is fastest and partners can generate clients from the `.proto` files
- [x] uk: REST з OpenAPI для партнерів, gRPC всередині, GraphQL або REST як BFF для фронтенду
  en: REST with OpenAPI for partners, gRPC internally, and GraphQL or REST as a BFF for the frontend
- [ ] uk: REST усюди, бо для внутрішніх викликів streaming не потрібен, а один стиль простіше підтримувати
  en: REST everywhere, since internal calls never need streaming and a single style is easier to maintain

why.uk: Для партнерів важлива доступність з будь-якої мови і кешування, всередині — строгий контракт, швидкість і streaming, а фронтенду — гнучкі вибірки. Один стиль на все зазвичай оптимізує під одного клієнта коштом інших.
why.en: Partners need access from any language and caching, internal calls need a strict contract, speed and streaming, and the frontend needs flexible queries. One style for everything usually optimises for one client at the others' expense.

#### 7

uk: Два користувачі одночасно відкрили документ і зберегли зміни через `PATCH`. Зміни першого зникли. Як цього уникнути на рівні API?
en: Two users opened a document at the same time and saved changes with `PATCH`. The first user's changes vanished. How do you prevent this at the API level?

- [ ] uk: Блокувати документ на весь час, поки він відкритий у будь-кого, і знімати блокування після закриття вкладки
  en: Lock the document the whole time anyone has it open, and release the lock when their browser tab closes
- [ ] uk: Приймати лише останній запит і повертати 200 обом, бо `PATCH` і так змінює лише передані поля
  en: Accept only the last request and return 200 to both, since `PATCH` only changes the fields sent anyway
- [ ] uk: Перейти з `PATCH` на `PUT`, бо `PUT` ідемпотентний і другий запис не перезапише перший
  en: Switch from `PATCH` to `PUT`, since `PUT` is idempotent and a second write cannot overwrite the first
- [x] uk: Optimistic concurrency: `ETag` версії в `GET`, `If-Match` у `PATCH`, і 412, якщо версія вже змінилася
  en: Optimistic concurrency: a version `ETag` on `GET`, `If-Match` on `PATCH`, and a 412 if the version has changed

why.uk: Lost update не залежить від методу. Із `If-Match` другий клієнт дізнається про конфлікт і може перечитати документ і злити зміни, а довгих блокувань немає.
why.en: A lost update does not depend on the method. With `If-Match` the second client learns about the conflict and can re-read the document and merge, with no long-held locks.

#### 8

uk: Яка зміна в публічному REST API v1 зазвичай безпечна без нової версії?
en: Which change to a public REST API v1 is usually safe without a new version?

- [ ] uk: Перейменувати поле відповіді `title` на `name` для узгодженості з іншими ресурсами
  en: Rename the response field `title` to `name` for consistency with other resources
- [ ] uk: Зробити раніше необовʼязкове поле запиту обовʼязковим заради якості даних
  en: Make a previously optional request field required for better data quality
- [x] uk: Додати нове необовʼязкове поле у відповідь, якщо клієнти ігнорують невідомі поля
  en: Add a new optional response field, given that clients ignore unknown fields
- [ ] uk: Змінити тип `id` з числа на рядок, бо JSON-клієнтам це байдуже
  en: Change `id` from a number to a string, since JSON clients do not care

why.uk: Додавання полів сумісне, якщо клієнти толерантні до невідомих полів, і це варто записати в контракт. Перейменування, нові обовʼязкові поля чи зміна типу ламають наявних клієнтів, тож ідуть у `/v2` з `Deprecation` і `Sunset` для старої версії.
why.en: Adding fields is compatible as long as clients tolerate unknown ones, which is worth stating in the contract. Renames, new required fields or type changes break existing clients, so they go into `/v2` with `Deprecation` and `Sunset` on the old version.

#### 9

uk: Внутрішній gRPC-сервіс інференсу має 6 подів за звичайним L4 load balancer (Kubernetes `ClusterIP` Service). Майже весь трафік від API-шлюзу йде на один под. Чому?
en: An internal gRPC inference service has 6 pods behind a plain L4 load balancer (a Kubernetes `ClusterIP` Service). Almost all traffic from the API gateway hits one pod. Why?

- [ ] uk: gRPC не підтримує більше одного серверного процесу на сервіс без service mesh
  en: gRPC does not support more than one server process per service without a mesh
- [x] uk: HTTP/2 мультиплексує запити в одному довгому зʼєднанні, а L4 балансує зʼєднання
  en: HTTP/2 multiplexes calls over one long-lived connection, and L4 balances connections
- [ ] uk: Protobuf-повідомлення завеликі, щоб їх можна було рівномірно розподілити між подами
  en: Protobuf messages are too large to be spread evenly across several separate pods
- [ ] uk: Kubernetes навмисно шле весь gRPC-трафік на под, що стартував найпершим
  en: Kubernetes deliberately sends all gRPC traffic to the pod that started first

why.uk: Усі виклики клієнта йдуть одним HTTP/2-зʼєднанням, тож L4 обрав под лише один раз. Потрібне балансування на рівні запитів: L7-проксі чи service mesh (Envoy, Linkerd) або client-side балансування через headless Service.
why.en: All of a client's calls go over one HTTP/2 connection, so L4 picked a pod only once. You need per-request balancing: an L7 proxy or service mesh (Envoy, Linkerd), or client-side balancing through a headless Service.

#### 10

uk: Отримувач webhooks синхронно обробляє кожну подію 40 секунд. Провайдер чекає відповідь 10 секунд і повторює доставку, тож події обробляються по кілька разів. Як переробити отримувача?
en: A webhook receiver processes each event synchronously for 40 seconds. The provider waits 10 seconds for a response and retries, so events are processed several times. How should the receiver be redesigned?

- [x] uk: Перевірити підпис, записати подію в чергу, одразу дати 2xx, обробляти ідемпотентно за id
  en: Verify the signature, enqueue, return 2xx at once, process idempotently by event id
- [ ] uk: Попросити провайдера збільшити timeout до 60 секунд і вимкнути повтори доставки подій
  en: Ask the provider to raise the timeout to 60 seconds and turn off event redelivery entirely
- [ ] uk: Обробляти синхронно, але кешувати результат у памʼяті процесу для повторів
  en: Keep processing synchronously but cache the result in process memory for retries
- [ ] uk: Обробляти події паралельно в потоках, покладаючись на гарантований порядок доставки
  en: Process events in parallel threads, relying on the guaranteed delivery order

why.uk: Webhooks доставляються at-least-once і без гарантії порядку, тож дублікати будуть навіть без timeouts. Швидке підтвердження прибирає зайві повтори, а дедуплікація за id події робить решту нешкідливими.
why.en: Webhooks are delivered at-least-once and without an ordering guarantee, so duplicates happen even without timeouts. A fast acknowledgement removes needless retries, and deduplication by event id makes the rest harmless.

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
- uk: Заповнити `documents` 1 000 000 рядків через `generate_series`, виконати `EXPLAIN ANALYZE` для `WHERE user_id = 42 ORDER BY created_at DESC LIMIT 20` до і після індексу `(user_id, created_at DESC)` і записати тип вузла (Seq Scan → Index Scan) та execution time.
  en: Fill `documents` with 1,000,000 rows via `generate_series`, run `EXPLAIN ANALYZE` on `WHERE user_id = 42 ORDER BY created_at DESC LIMIT 20` before and after an index on `(user_id, created_at DESC)`, and record the node type (Seq Scan → Index Scan) and execution time.
- uk: Додати колонку `metadata JSONB` з GIN-індексом (в моделі змапити як `meta = mapped_column("metadata", JSONB)`, бо `metadata` зарезервовано в SQLAlchemy Declarative) і написати запит з оператором `@>`, що використовує цей індекс; на тих самих 1 000 000 рядках `EXPLAIN` має показати `Bitmap Index Scan` по GIN-індексу.
  en: Add a `metadata JSONB` column with a GIN index (map it in the model as `meta = mapped_column("metadata", JSONB)`, because `metadata` is reserved in SQLAlchemy Declarative) and write a query with the `@>` operator that uses it; on the same 1,000,000 rows, `EXPLAIN` must show a `Bitmap Index Scan` on the GIN index.
- uk: Знайти останній документ кожного користувача через CTE та `row_number() over (partition by user_id order by created_at desc)`, а також зібрати звіт «кількість документів на користувача» через `LEFT JOIN` і `GROUP BY ... HAVING`, що показує і користувачів без документів.
  en: Find each user's latest document with a CTE and `row_number() over (partition by user_id order by created_at desc)`, and build a "documents per user" report with `LEFT JOIN` and `GROUP BY ... HAVING` that also shows users with no documents.
- uk: Налаштувати `create_async_engine(echo=True)` і `async_sessionmaker`, завантажити 10 користувачів з їхніми документами через `select()` і показати кількість SQL-запитів у логах: 11 з `await user.awaitable_attrs.documents` (`AsyncAttrs`) і 2 з `selectinload`; звичайний lazy load в async падає з `MissingGreenlet`.
  en: Set up `create_async_engine(echo=True)` and `async_sessionmaker`, load 10 users with their documents via `select()`, and show the SQL query count in the logs: 11 with `await user.awaitable_attrs.documents` (`AsyncAttrs`) and 2 with `selectinload`; a plain lazy load under async raises `MissingGreenlet`.
- uk: Усередині `async with session.begin()` показати rollback при винятку (рядок не збережено), а потім запустити 50 конкурентних інкрементів `documents.view_count` через `asyncio.gather`: без `with_for_update()` фінальне значення < 50, з ним — рівно 50.
  en: Inside `async with session.begin()`, show the rollback on an exception (the row is not saved), then run 50 concurrent increments of `documents.view_count` via `asyncio.gather`: without `with_for_update()` the final value is < 50, with it exactly 50.
- uk: Додати колонку `NOT NULL` до заповненої таблиці у три кроки: nullable-колонка, backfill, constraint.
  en: Add a `NOT NULL` column to a populated table in three steps: nullable column, backfill, constraint.

### Project

uk: Шар даних для таблиць `users` і `documents` (модель Document Management API плюс колонка `metadata JSONB`; окремий пакет, API не імпортується): (1) async-репозиторії на SQLAlchemy 2.0 (`UserRepository`, `DocumentRepository`): дубль email дає доменну помилку, документи власника віддаються від найновіших без N+1 (`selectinload`, 2 запити); (2) міграції Alembic з нуля: `upgrade head` працює на порожній БД, `downgrade base` прибирає всі таблиці й індекси, `alembic check` не знаходить розбіжностей, а `NOT NULL`-колонка додається до заповненої таблиці у три кроки; (3) на 1 000 000 документів із `generate_series` `EXPLAIN` показує, що сторінка власника (`WHERE user_id = ? ORDER BY created_at DESC LIMIT 20`) іде по композитному індексу без вузла Sort, а пошук `@>` за метаданими дає Bitmap Index Scan по GIN-індексу; README містить таблицю `query | plan_node | execution_ms` до і після індексів; (4) звіти з Task 4 (останній документ кожного користувача, кількість документів на користувача разом із тими, у кого їх немає) і оновлення з `FOR UPDATE`, що не втрачає жодного паралельного інкременту; (5) integration tests проходять на справжньому PostgreSQL (Testcontainers).
en: The data layer for the `users` and `documents` tables (the Document Management API model plus a `metadata JSONB` column; a standalone package that does not import the API): (1) async repositories on SQLAlchemy 2.0 (`UserRepository`, `DocumentRepository`): a duplicate email raises a domain error, and the owner's documents are listed newest first without N+1 (`selectinload`, 2 queries); (2) Alembic migrations from scratch: `upgrade head` works on an empty database, `downgrade base` removes every table and index, `alembic check` finds no drift, and a `NOT NULL` column is added to a populated table in three steps; (3) on 1,000,000 documents from `generate_series`, `EXPLAIN` shows the owner page (`WHERE user_id = ? ORDER BY created_at DESC LIMIT 20`) using the composite index with no Sort node and the `@>` metadata search using a Bitmap Index Scan on the GIN index; the README has a table `query | plan_node | execution_ms` before and after the indexes; (4) the reports from Task 4 (each user's latest document, documents per user including users with none) and an update with `FOR UPDATE` that loses no concurrent increment; (5) integration tests run on a real PostgreSQL (Testcontainers).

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
- [ ] uk: `CROSS JOIN` користувачів і документів, а потім фільтр за збігом `user_id` у `HAVING` після групування
  en: `CROSS JOIN` users and documents, then filter on a matching `user_id` in `HAVING` after grouping

why.uk: `INNER JOIN` відкидає користувачів без збігу, а `LEFT JOIN` зберігає їх з NULL. `count(d.id)` не рахує NULL, тож дає 0, а `count(*)` дав би 1. `WHERE` фільтрує рядки до групування, `HAVING` — групи після агрегатів.
why.en: `INNER JOIN` drops users with no match, while `LEFT JOIN` keeps them with NULLs. `count(d.id)` ignores NULLs and gives 0, whereas `count(*)` would give 1. `WHERE` filters rows before grouping, `HAVING` filters groups after aggregates.

#### 8

uk: Запит `SELECT * FROM documents WHERE deleted_at = NULL` повертає 0 рядків, хоча невидалених документів багато. Чому?
en: The query `SELECT * FROM documents WHERE deleted_at = NULL` returns 0 rows, although there are many non-deleted documents. Why?

- [ ] uk: PostgreSQL зберігає NULL як порожній рядок, тож треба порівнювати з `''`
  en: PostgreSQL stores NULL as an empty string, so you must compare with `''`
- [ ] uk: Колонки типу `timestamp` не можуть містити NULL, тож таких рядків немає
  en: `timestamp` columns cannot hold NULL, so there are no such rows at all
- [x] uk: Порівняння з NULL дає NULL, а не true; потрібно `deleted_at IS NULL`
  en: A comparison with NULL yields NULL, not true; use `deleted_at IS NULL`
- [ ] uk: Без індексу на `deleted_at` умова з NULL взагалі не перевіряється
  en: Without an index on `deleted_at` a NULL condition is never evaluated

why.uk: SQL має тризначну логіку: `x = NULL` завжди дає NULL, і `WHERE` відкидає такий рядок. Для NULL є `IS NULL` і `IS NOT NULL` (або `IS DISTINCT FROM`).
why.en: SQL uses three-valued logic: `x = NULL` is always NULL, and `WHERE` drops such rows. NULL is tested with `IS NULL` and `IS NOT NULL` (or `IS DISTINCT FROM`).

#### 9

uk: Таблиця `folders(id, parent_id, name)` зберігає дерево папок довільної глибини. Як одним запитом отримати всі вкладені папки заданої папки?
en: A `folders(id, parent_id, name)` table stores a folder tree of any depth. How do you get all descendants of a given folder in one query?

- [ ] uk: `GROUP BY parent_id` з `HAVING`, що відбирає групи потрібної папки
  en: `GROUP BY parent_id` with a `HAVING` that keeps the groups of that folder
- [x] uk: `WITH RECURSIVE`, що крок за кроком додає дітей уже знайдених папок
  en: `WITH RECURSIVE` that adds children of already found folders step by step
- [ ] uk: Віконна функція `row_number() over (partition by parent_id)`
  en: A window function `row_number() over (partition by parent_id)`
- [ ] uk: Один `LEFT JOIN` таблиці самої на себе за `parent_id`, що охоплює всі рівні
  en: A single self `LEFT JOIN` on `parent_id`, which reaches every level of the tree

why.uk: Один self-join дає лише один рівень вкладеності. Рекурсивна CTE повторює свою рекурсивну частину, доки та повертає нові рядки, тож обходить дерево будь-якої глибини.
why.en: One self-join reaches only one level. A recursive CTE repeats its recursive part while it returns new rows, so it walks a tree of any depth.

#### 10

uk: У користувача два документи з однаковим `created_at`. Треба взяти рівно один «останній» документ на користувача. Яку віконну функцію вжити для `WHERE rn = 1`?
en: A user has two documents with the same `created_at`. You need exactly one "latest" document per user. Which window function should feed `WHERE rn = 1`?

- [ ] uk: `rank()`, бо він завжди дає унікальні номери в межах партиції
  en: `rank()`, because it always gives unique numbers within a partition
- [ ] uk: `dense_rank()`, бо він не пропускає номери після однакових значень
  en: `dense_rank()`, because it leaves no gaps after tied values
- [ ] uk: `count(*)`, бо він нумерує рядки в партиції по черзі
  en: `count(*)`, because it numbers the rows in a partition one by one
- [x] uk: `row_number()` з додатковим ключем сортування, наприклад `id`
  en: `row_number()` with an extra sort key such as `id`

why.uk: `rank()` і `dense_rank()` дають однаковий номер рівним рядкам, тож `rn = 1` поверне обидва. `row_number()` нумерує унікально, а додатковий `id` в `ORDER BY` робить вибір детермінованим.
why.en: `rank()` and `dense_rank()` give tied rows the same number, so `rn = 1` returns both. `row_number()` numbers uniquely, and an extra `id` in `ORDER BY` makes the pick deterministic.

#### 11

uk: У транзакції `INSERT` впав на unique constraint, а код перехопив виняток і виконав наступний `UPDATE` у тій самій транзакції. Що станеться?
en: Inside a transaction an `INSERT` failed on a unique constraint, and the code caught the exception and ran the next `UPDATE` in the same transaction. What happens?

- [x] uk: `UPDATE` впаде: після помилки транзакція aborted, доки не буде `ROLLBACK`
  en: The `UPDATE` fails: after an error the transaction is aborted until `ROLLBACK`
- [ ] uk: `UPDATE` виконається, а `COMMIT` збереже все, крім невдалого `INSERT`
  en: The `UPDATE` runs, and `COMMIT` saves everything except the failed `INSERT`
- [ ] uk: PostgreSQL автоматично повторить `INSERT` з новим значенням ключа
  en: PostgreSQL automatically retries the `INSERT` with a new key value
- [ ] uk: Транзакція тихо закомітиться після помилки, а `UPDATE` піде вже поза нею
  en: The transaction is silently committed after the error, and the `UPDATE` runs outside it

why.uk: Після будь-якої помилки PostgreSQL відхиляє всі команди з `current transaction is aborted` до `ROLLBACK`. Щоб пережити очікувану помилку всередині транзакції, використовують `SAVEPOINT` (у SQLAlchemy — `session.begin_nested()`).
why.en: After any error PostgreSQL rejects every command with `current transaction is aborted` until `ROLLBACK`. To survive an expected error inside a transaction, use a `SAVEPOINT` (`session.begin_nested()` in SQLAlchemy).

#### 12

uk: `result = await session.execute(select(Document))`, а `result.all()` повертає не обʼєкти `Document`, а щось інше. Як отримати список обʼєктів?
en: `result = await session.execute(select(Document))`, and `result.all()` returns something other than `Document` objects. How do you get a list of objects?

- [ ] uk: Додати `.options(selectinload(Document))`, щоб ORM створив обʼєкти
  en: Add `.options(selectinload(Document))` so the ORM builds the objects
- [ ] uk: Викликати `session.commit()` перед `result.all()`
  en: Call `session.commit()` before `result.all()`
- [x] uk: `result.scalars().all()` або одразу `await session.scalars(...)`
  en: `result.scalars().all()` or simply `await session.scalars(...)`
- [ ] uk: Замінити `select(Document)` на `session.query(Document)` в async-сесії
  en: Replace `select(Document)` with `session.query(Document)` on the async session

why.uk: `execute()` повертає `Row`-кортежі, навіть коли в `select` одна сутність, тож `.all()` дає `[(doc,), ...]`. `scalars()` бере перший елемент кожного рядка, а `session.query` — legacy API, якого в `AsyncSession` немає.
why.en: `execute()` returns `Row` tuples even when `select` has one entity, so `.all()` gives `[(doc,), ...]`. `scalars()` takes the first element of each row, and `session.query` is the legacy API that `AsyncSession` does not have.

#### 13

uk: `documents.user_id` — foreign key на `users.id` без `ON DELETE`. Що станеться при `DELETE FROM users WHERE id = 7`, якщо в користувача є документи?
en: `documents.user_id` is a foreign key to `users.id` without `ON DELETE`. What happens on `DELETE FROM users WHERE id = 7` if the user has documents?

- [ ] uk: Документи користувача видаляться разом із ним
  en: The user's documents are deleted along with the user
- [ ] uk: У документах `user_id` автоматично стане NULL
  en: `user_id` in those documents is set to NULL automatically
- [ ] uk: Користувач видалиться, а документи лишаться з неіснуючим `user_id`
  en: The user is deleted and the documents keep a dangling `user_id`
- [x] uk: `DELETE` впаде з помилкою foreign key violation
  en: The `DELETE` fails with a foreign key violation

why.uk: За замовчуванням діє `NO ACTION`: рядок, на який є посилання, видалити не можна. Каскад чи обнулення задають явно через `ON DELETE CASCADE` або `ON DELETE SET NULL`.
why.en: The default is `NO ACTION`: a referenced row cannot be deleted. Cascading or nulling is set explicitly with `ON DELETE CASCADE` or `ON DELETE SET NULL`.

#### 14

uk: Пошук реалізовано як `text(f"SELECT * FROM documents WHERE title = '{q}'")`. Що не так і як правильно?
en: Search is implemented as `text(f"SELECT * FROM documents WHERE title = '{q}'")`. What is wrong and what is the right way?

- [ ] uk: Нічого, якщо обрізати пробіли й лапки на початку та в кінці `q`
  en: Nothing, as long as spaces and quotes are trimmed from both ends of `q`
- [x] uk: SQL injection; потрібен bound parameter: `title = :q` з `{"q": q}`
  en: SQL injection; use a bound parameter: `title = :q` with `{"q": q}`
- [ ] uk: Лише швидкість: f-рядок заважає PostgreSQL кешувати план цього запиту
  en: Only speed: the f-string keeps PostgreSQL from caching the query plan
- [ ] uk: `text()` не підтримує `SELECT *`, тож треба перелічити колонки
  en: `text()` does not support `SELECT *`, so the columns must be listed

why.uk: Введення на кшталт `' OR '1'='1` змінює сам запит. Bound parameters передаються драйверу окремо від тексту SQL, тож значення ніколи не стає кодом; `select()` у SQLAlchemy робить це автоматично.
why.en: Input such as `' OR '1'='1` changes the query itself. Bound parameters reach the driver separately from the SQL text, so a value never becomes code; SQLAlchemy `select()` does this automatically.

#### 15

uk: Ви хочете подивитися план повільного `DELETE FROM chunks WHERE ...` на staging-базі. Чим `EXPLAIN ANALYZE` відрізняється від `EXPLAIN`?
en: You want to see the plan of a slow `DELETE FROM chunks WHERE ...` on a staging database. How does `EXPLAIN ANALYZE` differ from `EXPLAIN`?

- [ ] uk: Нічим, `ANALYZE` лише додає до плану свіжу статистику таблиці
  en: No difference; `ANALYZE` only adds fresh table statistics to the plan
- [ ] uk: `EXPLAIN ANALYZE` показує план без виконання, а `EXPLAIN` виконує запит
  en: `EXPLAIN ANALYZE` shows the plan without running it, while `EXPLAIN` runs the query
- [x] uk: Він виконує запит і дає реальний час і рядки, тож `DELETE` видалить дані
  en: It executes the query for real timings, so the `DELETE` does delete rows
- [ ] uk: Він працює лише для `SELECT`, а для `DELETE` поверне помилку
  en: It works only for `SELECT` and returns an error for a `DELETE`

why.uk: `EXPLAIN` лише оцінює план, а `ANALYZE` виконує запит, щоб порівняти оцінки з реальністю. Змінювальні запити для цього обгортають у `BEGIN; ... ROLLBACK;`.
why.en: `EXPLAIN` only estimates the plan, while `ANALYZE` executes the query to compare estimates with reality. Data-modifying queries are wrapped in `BEGIN; ... ROLLBACK;` for this.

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

#### 6

uk: Після переходу критичних транзакцій на `SERIALIZABLE` частина з них падає з `could not serialize access` (SQLSTATE `40001`). Що це означає і що робити?
en: After switching critical transactions to `SERIALIZABLE`, some fail with `could not serialize access` (SQLSTATE `40001`). What does it mean and what should you do?

- [ ] uk: Це помилка конфігурації; треба збільшити `max_connections`, і збої зникнуть
  en: It is a configuration bug; raise `max_connections` and the errors go away
- [x] uk: Це очікувана поведінка: застосунок має повторити всю транзакцію з початку
  en: It is expected: the application must retry the whole transaction from the start
- [ ] uk: Достатньо повторити лише останню команду, на якій сталася помилка
  en: Retrying only the last statement, the one that failed, is enough
- [ ] uk: Треба повернутися на Read Committed, бо `SERIALIZABLE` у PostgreSQL ненадійний
  en: Go back to Read Committed, because `SERIALIZABLE` in PostgreSQL is unreliable

why.uk: Serializable (і Repeatable Read) у PostgreSQL розвʼязують конфлікт не перечитуванням свіжих даних, як Read Committed, а скасуванням однієї з транзакцій. Повтор має перечитати дані, тому повторюють увесь блок, бажано з обмеженою кількістю спроб.
why.en: Serializable (and Repeatable Read) in PostgreSQL resolve a conflict not by re-reading fresh data, as Read Committed does, but by aborting one of the transactions. The retry must re-read the data, so the whole block is repeated, ideally with a capped number of attempts.

#### 7

uk: Обробник робить `SELECT ... FOR UPDATE` для документа, потім 30 секунд чекає LLM-відповідь і лише тоді записує результат і комітить. Під навантаженням API зависає. Чому?
en: A handler runs `SELECT ... FOR UPDATE` on a document, then waits 30 seconds for an LLM response, and only then writes the result and commits. Under load the API stalls. Why?

- [ ] uk: `FOR UPDATE` блокує всю таблицю, а не рядок, тому інші запити чекають
  en: `FOR UPDATE` locks the whole table, not the row, so other queries wait
- [ ] uk: PostgreSQL сам перериває транзакції, довші за 10 секунд, і клієнти повторюють запити
  en: PostgreSQL aborts transactions longer than 10 seconds by itself, so requests repeat
- [ ] uk: Async-драйвер не вміє чекати на зовнішні виклики всередині транзакції
  en: The async driver cannot wait on external calls inside a transaction
- [x] uk: Транзакція тримає блокування рядка і зʼєднання з пулу; LLM-виклик слід винести з неї
  en: The transaction holds a row lock and a pool connection; move the LLM call out of it

why.uk: Поки триває виклик, пул швидко вичерпується, а інші запити чекають на блокування; довгі транзакції ще й гальмують VACUUM. Краще прочитати дані, викликати LLM поза транзакцією, а потім коротко записати результат із перевіркою версії.
why.en: While the call runs the pool drains fast and other requests wait on the lock; long transactions also hold back VACUUM. Read the data, call the LLM outside a transaction, then write the result in a short one with a version check.

#### 8

uk: Міграція `ALTER TABLE documents ADD COLUMN summary text` зазвичай виконується миттєво, але в production вона «зависла», і разом з нею зупинилися всі запити до `documents`. Що сталося?
en: The migration `ALTER TABLE documents ADD COLUMN summary text` is normally instant, but in production it hung, and all queries to `documents` stopped with it. What happened?

- [ ] uk: Додавання nullable-колонки переписує всю таблицю, тож вона заблокована на весь час копіювання
  en: Adding a nullable column rewrites the whole table, so the table stays locked for the entire copy
- [ ] uk: Alembic обгортає міграцію в транзакцію, а PostgreSQL забороняє DDL усередині транзакцій
  en: Alembic wraps the migration in a transaction, and PostgreSQL forbids DDL inside transactions
- [x] uk: `ALTER` чекав `ACCESS EXCLUSIVE` за довгим запитом, а нові запити стали за ним; треба `lock_timeout`
  en: `ALTER` queued for `ACCESS EXCLUSIVE` behind a long query and blocked all new ones; set `lock_timeout`
- [ ] uk: Колонка типу `text` без обмеження довжини вимагає попередньо вимкнути autovacuum на таблиці
  en: A `text` column without a length limit requires autovacuum to be turned off on the table first

why.uk: Навіть швидкий DDL потребує `ACCESS EXCLUSIVE`, а запит, що чекає на блокування, блокує всіх, хто прийшов після нього. `SET lock_timeout = '5s'` змушує міграцію швидко впасти й повторитися, а не покласти сервіс.
why.en: Even fast DDL needs `ACCESS EXCLUSIVE`, and a waiting lock request blocks everyone who arrives after it. `SET lock_timeout = '5s'` makes the migration fail fast and retry instead of taking the service down.

#### 9

uk: Async-обробник створює документ, робить `await session.commit()` і повертає `doc.title`. Тут виникає `MissingGreenlet`. Що виправить це найпростіше?
en: An async handler creates a document, runs `await session.commit()` and returns `doc.title`. This raises `MissingGreenlet`. What is the simplest fix?

- [ ] uk: Перейти на синхронний драйвер `psycopg2`, бо async-сесія не підтримує `commit()`
  en: Switch to the sync `psycopg2` driver, because an async session cannot `commit()`
- [ ] uk: Робити `commit()` двічі, щоб атрибути точно встигли записатися в базу
  en: Call `commit()` twice so the attributes are surely flushed to the database
- [ ] uk: Додати `lazy="selectin"` до колонки `title` у моделі
  en: Add `lazy="selectin"` to the `title` column in the model
- [x] uk: `async_sessionmaker(..., expire_on_commit=False)` або `await session.refresh(doc)`
  en: `async_sessionmaker(..., expire_on_commit=False)` or `await session.refresh(doc)`

why.uk: За замовчуванням `commit()` позначає атрибути застарілими, і наступне звернення намагається неявно перечитати їх з БД, що під asyncio неможливо. Тому для async-сесій рекомендують `expire_on_commit=False`.
why.en: By default `commit()` expires attributes, and the next access tries to reload them implicitly, which asyncio cannot do. That is why `expire_on_commit=False` is recommended for async sessions.

#### 10

uk: Кілька воркерів беруть задачі з таблиці `jobs` через `SELECT ... WHERE status = 'pending' ORDER BY id LIMIT 1 FOR UPDATE`. Воркери простоюють і обробляють задачі по одній. Що змінити?
en: Several workers take jobs from a `jobs` table with `SELECT ... WHERE status = 'pending' ORDER BY id LIMIT 1 FOR UPDATE`. The workers sit idle and process jobs one at a time. What should change?

- [ ] uk: Прибрати `FOR UPDATE`, бо саме блокування й створює цю чергу
  en: Drop `FOR UPDATE`, since the row lock itself is what creates the queue
- [x] uk: Додати `SKIP LOCKED`: кожен воркер бере перший незаблокований рядок
  en: Add `SKIP LOCKED`: each worker takes the first row that is not locked
- [ ] uk: Перейти на `SERIALIZABLE`, щоб воркери не бачили однакових рядків
  en: Switch to `SERIALIZABLE` so workers never see the same pending rows
- [ ] uk: Додати `NOWAIT` і повторювати запит у циклі, доки він не мине блокування
  en: Add `NOWAIT` and repeat the query in a loop until it gets past the lock

why.uk: Усі воркери намагаються заблокувати той самий перший рядок і чекають один на одного. `SKIP LOCKED` пропускає зайняті рядки, без `FOR UPDATE` два воркери візьмуть одну задачу, а частковий індекс `WHERE status = 'pending'` тримає такий запит швидким.
why.en: All workers try to lock the same first row and wait on each other. `SKIP LOCKED` skips taken rows, without `FOR UPDATE` two workers would take the same job, and a partial index `WHERE status = 'pending'` keeps the query fast.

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
- uk: Додати структуровані JSON-логи з request id і endpoint `/metrics` (Prometheus) з latency, кількістю токенів і вартістю кожного LLM-виклику; `curl /metrics` після одного запиту показує ненульові значення.
  en: Add structured JSON logs with a request id and a Prometheus `/metrics` endpoint with latency, token counts and cost per LLM call; `curl /metrics` after one request shows non-zero values.
- uk: Додати до LLM-виклику timeout 10 с, 3 retries з backoff і fallback-відповідь (503 з RFC 9457 тілом або закешований результат); тест у CI з `httpx.MockTransport`, що імітує збій провайдера, перевіряє кількість спроб і fallback.
  en: Add a 10 s timeout, 3 retries with backoff and a fallback response (a 503 with an RFC 9457 body or a cached result) to the LLM call; a CI test with `httpx.MockTransport` simulating a provider outage checks the attempt count and the fallback.

### Project

uk: Розгортання AI-застосунку, що індексує 20 сторінок FastAPI docs Markdown: (1) Docker Compose запускає API і окремий worker з одного multi-stage образу (uv, non-root), PostgreSQL з pgvector, Redis і локальну Ollama з `nomic-embed-text`; завантаження ставить job у чергу, а worker ділить документ на chunks, зберігає embeddings у pgvector і summary від LLM; (2) конфігурація лише через змінні середовища (`pydantic-settings`, `.env.example` у репозиторії, секретів немає ні в репозиторії, ні в образі); (3) `/health/live` і `/health/ready` (ready перевіряє PostgreSQL і Redis), ready використано як healthcheck API в Compose; (4) GitHub Actions на кожен PR проганяє `ruff`, перевірку типів і `pytest` з PostgreSQL як service container; (5) JSON-логи несуть один request id від API через job у черзі до worker, тож одне завантаження простежується до викликів LLM і бази, а `/metrics` показує latency, токени й вартість кожного LLM-виклику; (6) LLM-виклик має timeout 10 с, 3 retries з backoff і далі контрольовану відмову (job повторюється пізніше або йде в dead-letter, але не губиться); (7) розділ README «запуск на чистому середовищі» піднімає стек у стані healthy зі свіжого клону. (Платний API, ~$1.)
en: Deploying an AI application that indexes 20 FastAPI docs Markdown pages: (1) Docker Compose runs the API and a separate worker from one multi-stage image (uv, non-root), PostgreSQL with pgvector, Redis and a local Ollama with `nomic-embed-text`; an upload enqueues a job, and the worker chunks the document, stores the embeddings in pgvector and saves an LLM summary; (2) configuration only through environment variables (`pydantic-settings`, `.env.example` in the repo, no secrets in the repo or the image); (3) `/health/live` and `/health/ready` (ready checks PostgreSQL and Redis), with ready as the API healthcheck in Compose; (4) GitHub Actions on every PR runs `ruff`, the type check and `pytest` with PostgreSQL as a service container; (5) JSON logs carry one request id from the API through the queued job into the worker, so one upload can be followed to the LLM and database calls, and `/metrics` exposes latency, tokens and cost per LLM call; (6) the LLM call has a 10 s timeout and 3 retries with backoff, then fails in a controlled way (the job is retried later or dead-lettered, never lost); (7) the README section "run from a clean environment" brings the stack up healthy from a fresh clone. (Paid API, ~$1.)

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

#### 8

uk: `Dockerfile` робить `COPY . .`, а в корені проєкту лежать `.env`, `.venv` і `.git`. Що змінить файл `.dockerignore` з цими шляхами?
en: A `Dockerfile` does `COPY . .`, and the project root holds `.env`, `.venv` and `.git`. What does a `.dockerignore` listing these paths change?

- [ ] uk: Вони все одно потраплять в образ, але будуть приховані від процесу в контейнері
  en: They still go into the image but are hidden from the process in the container
- [x] uk: Їх не буде в build context, тож вони не потраплять в образ
  en: They are excluded from the build context and never reach the image
- [ ] uk: Docker видалить їх з робочої теки після успішної збірки образу
  en: Docker deletes them from the working directory after a successful build
- [ ] uk: Вони копіюються лише в builder stage, а у фінальний образ не переходять
  en: They are copied only into the builder stage and never reach the final image

why.uk: `.dockerignore` відсікає файли ще до відправлення build context: секрети з `.env` не опиняються в шарі, а зміни в `.git` чи `.venv` не інвалідують кеш `COPY`. Секрети передають під час запуску.
why.en: `.dockerignore` filters files before the build context is sent: secrets from `.env` never land in a layer, and changes in `.git` or `.venv` do not invalidate the `COPY` cache. Secrets are supplied at run time.

#### 9

uk: Чому multi-stage build зазвичай дає менший фінальний образ?
en: Why does a multi-stage build usually produce a smaller final image?

- [ ] uk: Docker стискає кожен stage окремо й залишає в образі найменший з результатів
  en: Docker compresses each stage separately and keeps the smallest result in the image
- [ ] uk: Шари всіх stages зливаються в один шар, і дублікати файлів видаляються
  en: The layers of all stages are squashed into a single layer and duplicate files removed
- [ ] uk: Кожен stage працює в окремому контейнері, тож фінальний образ не містить ОС
  en: Each stage runs in its own container, so the final image contains no OS at all
- [x] uk: У фінальний stage копіюють лише артефакти, без інструментів збірки
  en: Only artifacts are copied into the final stage; build tools stay behind

why.uk: Компілятори, `uv`, кеші й заголовки потрібні лише в builder stage; фінальний stage стартує з чистої бази й через `COPY --from=builder` отримує тільки, наприклад, готовий `.venv`. Менший образ швидше завантажується і має меншу поверхню атаки.
why.en: Compilers, `uv`, caches and headers are only needed in the builder stage; the final stage starts from a clean base and gets only, say, the ready `.venv` via `COPY --from=builder`. A smaller image pulls faster and has a smaller attack surface.

#### 10

uk: Дані PostgreSQL лежать у named volume `pgdata`. Що станеться з ними після `docker compose down` і повторного `docker compose up`?
en: PostgreSQL data lives in the named volume `pgdata`. What happens to it after `docker compose down` and another `docker compose up`?

- [x] uk: Дані збережуться: `down` видаляє контейнери й мережі, а volumes — лише з `-v`
  en: The data survives: `down` removes containers and networks, and volumes only with `-v`
- [ ] uk: Дані зникнуть, бо volume живе рівно стільки, скільки контейнер, до якого він підключений
  en: The data is gone, because a volume lives exactly as long as the container it is attached to
- [ ] uk: Дані збережуться лише тоді, коли перед `down` виконати `docker commit` для контейнера БД
  en: The data survives only if you run `docker commit` on the database container before `down`
- [ ] uk: Compose відновить дані з образу `postgres`, бо той кешує останній стан бази
  en: Compose restores the data from the `postgres` image, which caches the last database state

why.uk: Named volume існує окремо від контейнера, тому саме туди кладуть дані, які мають пережити перезапуск. `docker compose down -v` видаляє і volumes: зручно для чистого старту, але небезпечно для потрібних даних.
why.en: A named volume exists apart from the container, which is why data that must survive a restart goes there. `docker compose down -v` also removes volumes: handy for a clean start, dangerous for data you need.

#### 11

uk: Яка різниця між liveness і readiness перевірками в оркестраторі на кшталт Kubernetes?
en: What is the difference between liveness and readiness checks in an orchestrator such as Kubernetes?

- [ ] uk: Liveness перевіряє залежності (БД, Redis), а readiness — лише те, що процес запущений
  en: Liveness checks dependencies (database, Redis), and readiness only checks that the process is up
- [ ] uk: Це одна й та сама перевірка під двома назвами, різниця лише в частоті викликів
  en: It is one and the same check under two names; they differ only in how often they run
- [x] uk: Невдала liveness перезапускає контейнер, а невдала readiness прибирає його з трафіку
  en: A failed liveness check restarts the container; failed readiness takes it out of traffic
- [ ] uk: Readiness викликають один раз під час старту, а liveness — після кожного запиту
  en: Readiness is called once at startup, and liveness after every incoming request

why.uk: Тому liveness має бути простою («процес живий і не завис»), а залежності перевіряє readiness: інакше збій БД спричинить нескінченні перезапуски всіх подів.
why.en: That is why liveness stays simple ("the process is alive and not stuck") and dependencies go into readiness; otherwise a database outage triggers endless restarts of every pod.

#### 12

uk: Навіщо писати логи як JSON з полем `request_id` замість звичайних рядків на кшталт `f"user {uid} failed"`?
en: Why write logs as JSON with a `request_id` field instead of plain strings like `f"user {uid} failed"`?

- [ ] uk: JSON-логи займають менше місця на диску, ніж звичайні текстові рядки
  en: JSON logs take less disk space than plain text lines of the same content
- [ ] uk: Без JSON Docker не передає stdout контейнера в `docker logs`
  en: Without JSON Docker does not pass the container's stdout to `docker logs`
- [x] uk: Можна фільтрувати за полями й звʼязати записи одного запиту
  en: You can filter by field and link the entries of one request
- [ ] uk: JSON-формат автоматично маскує персональні дані та API-ключі
  en: The JSON format masks personal data and API keys automatically

why.uk: Система збору логів розбирає поля, тож можна знайти всі записи з `request_id=...` від API до воркера чи порахувати помилки за `status`. Маскувати секрети все одно доводиться самому.
why.en: The log pipeline parses the fields, so you can find every entry with `request_id=...` from the API to the worker, or count errors by `status`. Masking secrets is still your job.

#### 13

uk: У GitHub Actions job запускається прямо на runner (без `container:`), а PostgreSQL піднято як service container з `ports: ["5432:5432"]`. Як тести мають підключатися до бази?
en: In GitHub Actions a job runs directly on the runner (no `container:`), and PostgreSQL is a service container with `ports: ["5432:5432"]`. How should the tests connect to the database?

- [x] uk: Через `localhost:5432`: порт опубліковано на runner
  en: Via `localhost:5432`: the port is mapped to the runner
- [ ] uk: Через імʼя сервісу `postgres:5432`, як у Docker Compose
  en: Via the service name `postgres:5432`, as in Docker Compose
- [ ] uk: Через IP-адресу, яку треба дізнатися командою `docker inspect` у кроці job
  en: Via an IP address looked up with `docker inspect` in a job step
- [ ] uk: Ніяк: service containers доступні лише для jobs, що працюють у контейнері
  en: It cannot: service containers are reachable only from container jobs

why.uk: Коли job працює на runner, сервіс доступний через `localhost` і опублікований порт. Імʼя сервісу як hostname працює лише тоді, коли сам job запущено в контейнері в тій самій мережі.
why.en: When the job runs on the runner, the service is reached through `localhost` and the mapped port. The service name works as a hostname only when the job itself runs in a container on the same network.

#### 14

uk: У `.env` записано `LOG_LEVEL=debug`, а в контейнері задано змінну середовища `LOG_LEVEL=info`. Що отримає клас `Settings` з `pydantic-settings`, налаштований читати `.env`?
en: The `.env` file has `LOG_LEVEL=debug`, and the container sets the environment variable `LOG_LEVEL=info`. What does a `pydantic-settings` `Settings` class configured to read `.env` get?

- [ ] `debug`
- [ ] uk: Помилку валідації, бо значення конфліктують
  en: A validation error, because the values conflict
- [ ] uk: Значення за замовчуванням з класу, бо джерела суперечать одне одному
  en: The class default, because the sources contradict each other
- [x] `info`

why.uk: У `pydantic-settings` змінні середовища мають вищий пріоритет, ніж `.env`, а той — вищий за значення за замовчуванням. Тож `.env` зручний локально, а в CI і продакшні значення задає оточення.
why.en: In `pydantic-settings` environment variables take priority over `.env`, which in turn beats the defaults. So `.env` is handy locally, while CI and production set values through the environment.

#### 15

uk: Worker викликає LLM API через `requests.post(url, json=payload)` без параметра `timeout`. Провайдер приймає зʼєднання, але перестає відповідати. Що буде?
en: A worker calls an LLM API with `requests.post(url, json=payload)` without a `timeout` argument. The provider accepts the connection but stops responding. What happens?

- [ ] uk: Через 30 секунд `requests` перерве запит за типовим timeout
  en: After 30 seconds `requests` aborts the call on its default timeout
- [x] uk: Виклик може висіти нескінченно й тримати worker зайнятим
  en: The call may hang forever and keep the worker busy
- [ ] uk: Docker помітить зависання і перезапустить контейнер
  en: Docker notices the hang and restarts the container
- [ ] uk: Запит автоматично повториться на резервному endpoint провайдера
  en: The request is retried automatically on the provider's backup endpoint

why.uk: У `requests` немає timeout за замовчуванням, тож кожен зовнішній виклик потребує явного ліміту (connect і read), а далі — retry з backoff або fallback. У `httpx` типовий timeout — 5 секунд.
why.en: `requests` has no default timeout, so every external call needs an explicit limit (connect and read), followed by a retry with backoff or a fallback. `httpx` defaults to a 5-second timeout.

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

- [ ] uk: Alpine не має пакетів Python 3 у своєму репозиторії, тож інтерпретатор доводиться збирати з сирців у кожній збірці, і образ росте вдвічі
  en: Alpine does not ship Python 3 packages in its repository, so the interpreter has to be compiled from source in every build and the final image doubles in size
- [ ] uk: Slim-образ завжди менший за Alpine, бо Debian вирізає документацію, локалі й man-сторінки, які Alpine залишає в образі заради сумісності
  en: The slim image is always smaller than Alpine, because Debian strips the docs, locales and man pages that Alpine keeps in the image for compatibility
- [ ] uk: Alpine не можна запускати від non-root користувача, бо в BusyBox немає `useradd` і повʼязаних інструментів, а Kubernetes вимагає non-root для production
  en: Alpine cannot run as a non-root user, because BusyBox lacks `useradd` and the tooling around it, while Kubernetes requires non-root in production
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

#### 6

uk: LLM-провайдер повністю недоступний 10 хвилин. Кожен запит чекає timeout 30 с і робить 3 спроби, тож усі воркери зайняті очікуванням, а черга росте. Що допоможе найбільше?
en: The LLM provider is fully down for 10 minutes. Every request waits for a 30 s timeout and makes 3 attempts, so all workers are busy waiting and the queue grows. What helps most?

- [ ] uk: Збільшити timeout до 120 с, щоб повільні відповіді все ж встигали прийти
  en: Raise the timeout to 120 s so that slow responses still have time to arrive
- [ ] uk: Додати ще воркерів, щоб черга не росла, поки провайдер недоступний
  en: Add more workers so the queue stops growing while the provider is unavailable
- [x] uk: Circuit breaker: одразу віддавати fallback і зрідка перевіряти провайдера
  en: A circuit breaker: fail fast to a fallback, probing the provider now and then
- [ ] uk: Прибрати retries, але лишити timeout 30 с, бо під час збою повтори не допомагають
  en: Drop the retries but keep the 30 s timeout, since retries never help during an outage

why.uk: Поки провайдер лежить, кожен запит марно тримає воркер до 90 с. Circuit breaker після серії помилок розмикається й одразу повертає fallback (інша модель, кеш, повідомлення про затримку), а пробні запити показують, коли провайдер ожив. Нові воркери лише помножать кількість завислих викликів.
why.en: While the provider is down every request wastes a worker for up to 90 s. After a run of errors a circuit breaker opens and returns a fallback at once (another model, a cache, a "delayed" message), and probe requests show when the provider is back. More workers only multiply the hung calls.

#### 7

uk: Під час збірки образу треба встановити пакет із приватного індексу за токеном. Як передати токен, щоб його не було ні в образі, ні в історії збірки?
en: The image build must install a package from a private index using a token. How do you pass the token so it ends up neither in the image nor in the build history?

- [x] uk: BuildKit secret: `RUN --mount=type=secret,id=index_token ...` і `docker build --secret`
  en: A BuildKit secret: `RUN --mount=type=secret,id=index_token ...` and `docker build --secret`
- [ ] uk: `ARG INDEX_TOKEN` і `--build-arg`, бо build args не зберігаються у фінальному образі
  en: `ARG INDEX_TOKEN` with `--build-arg`, since build args are not kept in the final image
- [ ] uk: `COPY token.txt` в образ, а в наступному кроці `RUN rm token.txt`, щоб файл зник
  en: `COPY token.txt` into the image, then `RUN rm token.txt` in the next step so the file is gone
- [ ] uk: Закодувати токен у base64 в `ARG`, щоб `docker history` не показав його відкритим текстом
  en: Base64-encode the token in an `ARG` so that `docker history` cannot show it in plain text

why.uk: Secret mount монтує файл лише на час одного `RUN` і не записує його в шар. Значення `ARG` видно в `docker history`, base64 — це не шифрування, а `rm` у наступному шарі не прибирає файл із попереднього.
why.en: A secret mount exposes the file only for the duration of one `RUN` and never writes it to a layer. `ARG` values show up in `docker history`, base64 is not encryption, and `rm` in a later layer does not remove the file from the earlier one.

#### 8

uk: Щоб аналізувати витрати, команда додала до Prometheus-метрики `llm_request_duration_seconds` labels `user_id` і `request_id`. Що піде не так?
en: To analyse spending, the team added `user_id` and `request_id` labels to the Prometheus metric `llm_request_duration_seconds`. What goes wrong?

- [ ] uk: Нічого: labels безкоштовні, бо Prometheus ефективно стискає повторювані значення
  en: Nothing: labels are free, because Prometheus efficiently compresses repeated values
- [ ] uk: Prometheus відкине метрику, бо labels не можуть містити ідентифікатори
  en: Prometheus rejects the metric, because labels cannot contain identifiers
- [ ] uk: Histogram перестане рахувати перцентилі, бо labels ламають бакети
  en: The histogram stops computing percentiles, because labels break the buckets
- [x] uk: Кожна комбінація labels — окремий time series, тож памʼять і запити вибухають
  en: Every label combination is a separate time series, so memory and queries blow up

why.uk: `request_id` унікальний для кожного запиту, тож кількість серій росте без меж (high cardinality). Labels лишають для невеликих наборів значень (model, status), а окремі запити й користувачів шукають у логах і traces.
why.en: `request_id` is unique per request, so the number of series grows without bound (high cardinality). Labels are kept for small value sets (model, status), while individual requests and users are found in logs and traces.

#### 9

uk: Workflow деплоїть у хмару з довгоживучим access key, збереженим у GitHub secrets. Що безпечніше і чому?
en: A workflow deploys to the cloud with a long-lived access key stored in GitHub secrets. What is safer and why?

- [ ] uk: Зберігати ключ у файлі в репозиторії, зашифрованому через `git-crypt`, і розшифровувати в job
  en: Keep the key in a repository file encrypted with `git-crypt` and decrypt it in the job
- [x] uk: OIDC: `id-token: write` і короткоживучі credentials для конкретного repo й гілки
  en: OIDC: `id-token: write` and short-lived credentials scoped to a repo and branch
- [ ] uk: Ротувати ключ раз на рік і дозволити читати secrets лише адміністраторам репозиторію
  en: Rotate the key once a year and allow only repository admins to read the secrets
- [ ] uk: Перенести ключ у repository variables, бо, на відміну від secrets, вони не потрапляють у логи
  en: Move the key into repository variables, since unlike secrets they never reach the logs

why.uk: Хмара довіряє OIDC-токену GitHub лише для заданих repo, гілки чи environment і видає credentials на хвилини, тож ключа, який можна вкрасти й використовувати місяцями, немає. Variables, навпаки, взагалі не маскуються в логах.
why.en: The cloud trusts GitHub's OIDC token only for the given repo, branch or environment and issues credentials that last minutes, so there is no key to steal and reuse for months. Variables, on the contrary, are not masked in logs at all.

#### 10

uk: Продакшн-деплой бере образ `myapp:latest`, який CI перезаписує після кожного merge. Яка проблема і що краще?
en: The production deploy pulls `myapp:latest`, which CI overwrites after every merge. What is the problem and what is better?

- [x] uk: Не видно, яка версія працює, і rollback ненадійний; тегувати git SHA або digest
  en: Unclear which version runs, and rollback is unreliable; tag by git SHA or pin a digest
- [ ] uk: `latest` повільніше завантажується, бо registry не кешує цей тег; варто взяти `stable`
  en: `latest` pulls slower because registries do not cache that tag; switch to `stable`
- [ ] uk: Проблеми немає: оркестратор завжди знає, з якого коміту зібрано `latest`
  en: There is no problem: the orchestrator always knows which commit `latest` was built from
- [ ] uk: Тег `latest` заборонений у продакшні, тому Kubernetes відмовиться його запускати
  en: The `latest` tag is forbidden in production, so Kubernetes refuses to run it

why.uk: Мутабельний тег робить деплой невідтворюваним: репліки, запущені в різний час, можуть мати різний код, а «відкотитися на попередній `latest`» неможливо. Незмінний тег (SHA) або digest однозначно вказує на збірку.
why.en: A mutable tag makes deploys non-reproducible: replicas started at different times may run different code, and "rolling back to the previous `latest`" is impossible. An immutable tag (SHA) or a digest identifies the build exactly.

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

- uk: Додати LocalStack у `compose.yaml` (потрібен `LOCALSTACK_AUTH_TOKEN`, безкоштовний для некомерційного використання в плані Hobby), створити standard-чергу SQS і DLQ з redrive policy (`maxReceiveCount=3`) скриптом на boto3 і змінити API так, щоб після завантаження документа він публікував подію `document.uploaded` у чергу замість виклику обробки.
  en: Add LocalStack to `compose.yaml` (it needs `LOCALSTACK_AUTH_TOKEN`, free for non-commercial use on the Hobby plan), create a standard SQS queue and a DLQ with a redrive policy (`maxReceiveCount=3`) from a boto3 script, and change the API so that after a document upload it publishes a `document.uploaded` event to the queue instead of calling the processing directly.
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
- uk: Підняти заглушку LLM, що повертає 429 понад 5 запитів/с, обмежити consumer до 5 одночасних обробок, а на 429 викликати `ChangeMessageVisibility` з backoff (10, 20, 40 с); після 100 повідомлень жодне не потрапило в DLQ, а `/metrics` показує `ApproximateNumberOfMessages` і `ApproximateNumberOfMessagesNotVisible` (з `GetQueueAttributes`).
  en: Run an LLM stub that returns 429 above 5 requests/s, cap the consumer at 5 concurrent jobs, and on a 429 call `ChangeMessageVisibility` with backoff (10, 20, 40 s); after 100 messages none land in the DLQ, and `/metrics` exposes `ApproximateNumberOfMessages` and `ApproximateNumberOfMessagesNotVisible` (from `GetQueueAttributes`).
- uk: Запустити Redpanda в Compose, topic `document-events` з 3 партиціями, ключ — id документа, consumer group з двох consumers; через `rpk group describe` показати розподіл партицій до і після зупинки одного consumer.
  en: Run Redpanda in Compose with a `document-events` topic of 3 partitions keyed by document id and a two-consumer group; use `rpk group describe` to show partition assignment before and after one consumer stops.
- uk: Скинути offsets групи на початок (`rpk group seek --to start`) і перечитати всі події, щоб з нуля перебудувати таблицю `document_index`; кількість рядків до і після збігається.
  en: Reset the group's offsets to the start (`rpk group seek --to start`) and replay all events to rebuild the `document_index` table from scratch; the row count matches before and after.
- uk: (Опційно) Зробити той самий fan-out на RabbitMQ (topic exchange, routing keys, manual ack, `prefetch_count=10`) і записати таблицю `broker | delivery_guarantee | ordering | ops_effort | scaling` для SNS + SQS і RabbitMQ.
  en: (Optional) Build the same fan-out on RabbitMQ (topic exchange, routing keys, manual ack, `prefetch_count=10`) and record a table `broker | delivery_guarantee | ordering | ops_effort | scaling` for SNS + SQS and RabbitMQ.

### Project

uk: Event-driven ingestion 20 сторінок FastAPI docs Markdown: (1) API (modular monolith) зберігає документ і його подію в одній транзакції (transactional outbox), а relay публікує події в SNS FIFO topic `document-events` (`MessageGroupId` = id документа); (2) filter policies спрямовують `document.uploaded` у FIFO-чергу парсингу, а `document.parsed` у стандартні черги embeddings і summarization; нова черга підписується без змін у producer; (3) consumers ідемпотентні (таблиця оброблених event id у тій самій транзакції, що й ефект), мають DLQ після 3 отримань із redrive через `StartMessageMoveTask`, обмежують concurrency під rate limit LLM з backoff на 429 і надсилають heartbeat через `ChangeMessageVisibility` для довгих викликів; (4) trace id передається через message attributes від API до кожного consumer, а `/metrics` показує глибину кожної черги і DLQ (`ApproximateNumberOfMessages`, `ApproximateNumberOfMessagesNotVisible`) і вік повідомлення при отриманні (now − `SentTimestamp`); (5) усе запускається локально через LocalStack (безкоштовний Hobby auth token) і PostgreSQL у Docker Compose, а integration tests перевіряють дублікати, consumer, убитий посеред повідомлення, poison message і падіння між commit і publish; (6) README містить ADR (context, options, decision, consequences): SQS/SNS проти Kafka і RabbitMQ, modular monolith проти мікросервісів. (Платний API, ~$1 за summaries; embeddings локально через Ollama `nomic-embed-text`.)
en: Event-driven ingestion of 20 FastAPI docs Markdown pages: (1) the API (a modular monolith) stores the document and its event in one transaction (transactional outbox), and a relay publishes events to an SNS FIFO topic `document-events` (`MessageGroupId` = document id); (2) filter policies route `document.uploaded` to a FIFO parse queue and `document.parsed` to standard embed and summarize queues, and a new queue subscribes without changing the producer; (3) consumers are idempotent (a processed-event table in the same transaction as the effect), have a DLQ after 3 receives with a `StartMessageMoveTask` redrive, cap concurrency to the LLM rate limit with backoff on a 429, and send `ChangeMessageVisibility` heartbeats for long calls; (4) a trace id travels in message attributes from the API to every consumer, and `/metrics` shows each queue's and DLQ's depth (`ApproximateNumberOfMessages`, `ApproximateNumberOfMessagesNotVisible`) and message age at receive (now − `SentTimestamp`); (5) everything runs locally through LocalStack (free Hobby auth token) and PostgreSQL in Docker Compose, and integration tests cover duplicates, a consumer killed mid-message, a poison message and a crash between commit and publish; (6) the README has an ADR (context, options, decision, consequences): SQS/SNS versus Kafka and RabbitMQ, and modular monolith versus microservices. (Paid API, ~$1 for summaries; embeddings run locally with Ollama `nomic-embed-text`.)

### Quiz: basic

#### 1

uk: Чим event відрізняється від command?
en: How does an event differ from a command?

- [ ] uk: Event завжди синхронний, а command завжди передається асинхронно через чергу, тому відповіді на нього не буває
  en: An event is always synchronous, while a command always travels asynchronously through a queue, so it never gets a reply back
- [x] uk: Event повідомляє, що щось уже сталося, і не знає своїх отримувачів; command просить конкретного отримувача щось зробити
  en: An event states that something already happened and does not know its receivers; a command asks a specific receiver to do something
- [ ] uk: Різниці немає: це дві назви одного повідомлення в різних брокерах, а вибір залежить лише від звички команди
  en: There is no difference: they are two names for the same message in different brokers, and the choice is only team habit
- [ ] uk: Command можна надіслати лише через REST, а event — лише через Kafka, бо лише вона зберігає історію подій
  en: A command can only be sent over REST, and an event only through Kafka, since only Kafka keeps the event history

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

- [ ] uk: Повідомлення втрачено, бо SQS видаляє його з черги одразу, щойно consumer його отримав
  en: The message is lost, because SQS deletes it as soon as a consumer receives it from the queue
- [ ] uk: Повідомлення одразу переходить у DLQ без повторних спроб, бо consumer не підтвердив обробку
  en: The message moves straight to the DLQ without further attempts, because the consumer never acknowledged it
- [ ] uk: Черга блокується, доки цей самий consumer не перезапуститься й не видалить повідомлення
  en: The queue is blocked until the same consumer restarts and deletes the message itself
- [x] uk: Після visibility timeout повідомлення знову стане видимим і його отримає інший consumer
  en: After the visibility timeout the message becomes visible again and another consumer receives it

why.uk: Отримання лише ховає повідомлення на visibility timeout. Видалити його має consumer після успішної обробки, інакше воно повернеться в чергу, а після `maxReceiveCount` спроб піде в DLQ.
why.en: Receiving only hides the message for the visibility timeout. The consumer must delete it after successful processing, otherwise it returns to the queue and after `maxReceiveCount` attempts goes to the DLQ.

#### 4

uk: Навіщо потрібна dead-letter queue?
en: What is a dead-letter queue for?

- [x] uk: Щоб повідомлення, які раз у раз падають, не блокували обробку і їх можна було розібрати й повторити окремо
  en: So messages that keep failing do not block processing and can be inspected and retried separately
- [ ] uk: Щоб зберігати копію кожного успішно обробленого повідомлення для аудиту й повторного програвання подій
  en: To keep a copy of every successfully processed message for auditing and replaying events later
- [ ] uk: Щоб пришвидшити доставку пріоритетних повідомлень в обхід основної черги, коли вона переповнена
  en: To speed up delivery of priority messages by bypassing the main queue when it is overloaded
- [ ] uk: Щоб автоматично видаляти повідомлення старші за 14 днів, які consumer так і не встиг прочитати
  en: To delete messages older than 14 days automatically once the consumer has failed to read them in time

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

- [ ] uk: Kafka не гарантує збереження повідомлень і тримає їх лише в памʼяті брокера, тож після рестарту вони зникають
  en: Kafka does not persist messages and keeps them only in broker memory, so they vanish after a restart
- [ ] uk: Kafka підтримує лише одного consumer на topic, тому для кількох сервісів треба копіювати topic
  en: Kafka supports only one consumer per topic, so several services need their own copy of the topic
- [x] uk: Kafka — це лог: повідомлення лишаються після читання, кожна consumer group веде свій offset і може перечитати події
  en: Kafka is a log: messages stay after reading, each consumer group tracks its own offset and can replay events
- [ ] uk: Kafka гарантує глобальний порядок повідомлень на весь topic, незалежно від кількості партицій
  en: Kafka guarantees a global message order across the whole topic, regardless of the partition count

why.uk: Порядок у Kafka гарантується лише в межах партиції, тому ключ (наприклад, id документа) визначає, що йде по порядку. Retention і replay — головна причина брати Kafka замість черги.
why.en: Kafka guarantees order only within a partition, so the key (for example the document id) decides what stays in order. Retention and replay are the main reasons to pick Kafka over a queue.

#### 7

uk: Коли синхронний REST-виклик між сервісами кращий за асинхронне повідомлення?
en: When is a synchronous REST call between services better than an asynchronous message?

- [ ] uk: Коли обробка триває кілька хвилин і може впасти посередині, тож викликач має бачити помилку одразу
  en: When processing takes several minutes and may fail halfway, so the caller must see the error at once
- [x] uk: Коли викликачу потрібна відповідь зараз, щоб продовжити, наприклад перевірка прав перед показом даних
  en: When the caller needs the answer now to continue, for example a permission check before showing data
- [ ] uk: Коли ту саму подію мають отримати кілька незалежних сервісів, і кожен має відповісти викликачу
  en: When several independent services must receive the same event and each must reply to the caller
- [ ] uk: Коли сервіс-отримувач часто недоступний і навантаження має піки, бо так помилку видно відразу
  en: When the receiving service is often down and the load spikes, since the failure then shows up at once

why.uk: Черга розвʼязує часову залежність: отримувач може бути недоступний, навантаження вирівнюється. Але якщо результат потрібен для відповіді користувачу прямо зараз, асинхронність лише ускладнить потік.
why.en: A queue removes temporal coupling: the receiver may be down and load is smoothed out. But when the result is needed for the user's response right now, async only complicates the flow.

#### 8

uk: Consumer опитує SQS з `WaitTimeSeconds=0` у циклі. Що дасть перехід на long polling (`WaitTimeSeconds=20`)?
en: A consumer polls SQS with `WaitTimeSeconds=0` in a loop. What does switching to long polling (`WaitTimeSeconds=20`) give?

- [x] uk: Менше порожніх відповідей і запитів, а повідомлення приходить, щойно зʼявилося
  en: Fewer empty responses and requests, and a message arrives as soon as it appears
- [ ] uk: Повідомлення затримуються до 20 секунд, щоб збиратися в batch, — дешевше, але повільніше
  en: Messages are held back for up to 20 seconds to batch them, which is cheaper but slower
- [ ] uk: Consumer отримає ексклюзивний доступ до черги на 20 секунд, а інші чекатимуть
  en: The consumer gets exclusive access to the queue for 20 seconds, and the others wait
- [ ] uk: Visibility timeout автоматично подовжиться до 20 секунд
  en: The visibility timeout is automatically extended to 20 seconds

why.uk: Long polling опитує всі сервери SQS, чекає до 20 секунд і відповідає, щойно є повідомлення. Short polling бере лише частину серверів, тож може повернути порожньо навіть за наявності повідомлень, а кожен порожній запит оплачується.
why.en: Long polling queries all SQS servers, waits up to 20 seconds and returns as soon as a message is available. Short polling samples only some servers, so it may return nothing even when messages exist, and every empty request is billed.

#### 9

uk: Consumer списує кредити за подію `generation.completed`. Через повторну доставку SQS кредити іноді списуються двічі. Як це виправити?
en: A consumer charges credits for a `generation.completed` event. Because SQS redelivers, credits are sometimes charged twice. How do you fix it?

- [ ] uk: Видаляти повідомлення одразу після отримання, ще до початку обробки
  en: Delete the message right after receiving it, before processing starts
- [ ] uk: Зменшити visibility timeout, щоб дублікат приходив раніше і його було легше помітити
  en: Lower the visibility timeout so that a duplicate arrives sooner and is easier to spot
- [x] uk: Записувати id події з unique constraint в одній транзакції зі списанням
  en: Record the event id under a unique constraint in the charge's transaction
- [ ] uk: Тримати в кожному процесі consumer `set` уже оброблених id
  en: Keep an in-memory `set` of processed ids in each consumer process

why.uk: Якщо запис id і списання в одній транзакції, дублікат упаде на unique constraint і нічого не змінить. Видалення до обробки перетворює доставку на at-most-once, а `set` у памʼяті не бачить інших процесів і зникає після рестарту.
why.en: With the id and the charge in one transaction, a duplicate hits the unique constraint and changes nothing. Deleting before processing turns delivery into at-most-once, and an in-memory `set` cannot see other processes and is lost on restart.

#### 10

uk: У RabbitMQ topic exchange публікують повідомлення з routing key `document.pdf.uploaded`. Яка binding key його отримає?
en: A message with routing key `document.pdf.uploaded` is published to a RabbitMQ topic exchange. Which binding key receives it?

- [ ] `document.*`
- [x] `document.#`
- [ ] `*.uploaded`
- [ ] `document.uploaded`

why.uk: У binding key `*` відповідає рівно одному слову, а `#` — нулю або більше слів. Тому `document.*` і `*.uploaded` очікують два слова, а ключ має три.
why.en: In a binding key `*` matches exactly one word and `#` matches zero or more words. So `document.*` and `*.uploaded` expect two words, while the key has three.

#### 11

uk: RabbitMQ consumer працює з manual ack і `prefetch_count=1`. Що це означає?
en: A RabbitMQ consumer uses manual ack and `prefetch_count=1`. What does that mean?

- [ ] uk: Consumer отримує одне повідомлення, після чого черга закривається для інших
  en: The consumer gets one message, after which the queue is closed to others
- [ ] uk: Кожне повідомлення доставляється рівно один раз, навіть якщо consumer впаде
  en: Each message is delivered exactly once, even if the consumer crashes
- [ ] uk: Брокер видаляє повідомлення одразу після відправлення, без очікування ack
  en: The broker deletes each message as soon as it is sent, without waiting for an ack
- [x] uk: Нове повідомлення прийде лише після ack поточного
  en: A new message arrives only after the current one is acked

why.uk: Prefetch обмежує кількість непідтверджених повідомлень на consumer, тож повільний воркер не набирає собі запас, а робота розподіляється за фактичною швидкістю. Більший prefetch дає вищу пропускну здатність ціною нерівномірного розподілу.
why.en: Prefetch caps the number of unacknowledged messages per consumer, so a slow worker does not hoard messages and work is spread by actual speed. A larger prefetch gives higher throughput at the cost of uneven distribution.

#### 12

uk: Kafka consumer комітить offset одразу після отримання batch, а потім обробляє повідомлення. Посеред обробки процес падає. Що станеться з необробленими повідомленнями?
en: A Kafka consumer commits the offset right after fetching a batch and then processes the messages. The process crashes mid-batch. What happens to the unprocessed messages?

- [ ] uk: Kafka поверне їх у топік, бо обробка не завершилася
  en: Kafka returns them to the topic, because processing did not finish
- [ ] uk: Їх отримає інший consumer групи після visibility timeout
  en: Another consumer in the group gets them after the visibility timeout
- [ ] uk: Вони підуть у dead-letter topic, який Kafka створює автоматично
  en: They go to a dead-letter topic that Kafka creates automatically
- [x] uk: Їх пропущено: група читає далі від закоміченого offset
  en: Skipped: the group resumes after the committed offset

why.uk: Коміт до обробки дає at-most-once. Для at-least-once offset комітять після успішної обробки, а дублікати після падіння закриває ідемпотентний consumer.
why.en: Committing before processing gives at-most-once. For at-least-once the offset is committed after successful processing, and an idempotent consumer absorbs the duplicates after a crash.

#### 13

uk: Подію `document.uploaded` читають три сервіси інших команд. Яка зміна схеми безпечна без одночасного оновлення всіх consumers?
en: Three services owned by other teams read the `document.uploaded` event. Which schema change is safe without updating all consumers at once?

- [ ] uk: Перейменувати поле `doc_id` на `document_id`, щоб назви були однакові
  en: Rename the `doc_id` field to `document_id` for consistent naming
- [x] uk: Додати нове необовʼязкове поле, яке старі consumers просто ігнорують
  en: Add a new optional field that old consumers simply ignore
- [ ] uk: Змінити тип `size` з числа на рядок, бо JSON однаково все серіалізує
  en: Change `size` from a number to a string, since JSON serialises it anyway
- [ ] uk: Видалити поле, яке, на думку продюсера, ніхто не використовує
  en: Remove a field that the producer believes nobody uses

why.uk: Додавання необовʼязкового поля сумісне назад: старі consumers його не читають. Перейменування, зміна типу чи видалення ламають consumers, тому їх випускають як нову версію події (наприклад, інший `type` або `dataschema` у CloudEvents) з періодом паралельної публікації.
why.en: Adding an optional field is backward compatible: old consumers do not read it. Renaming, changing a type or removing a field breaks consumers, so those go out as a new event version (for example a different `type` or `dataschema` in CloudEvents) with a period of publishing both.

#### 14

uk: До SNS-топіка `document-events` публікують `document.uploaded` і `document.deleted`. Черга summarization має отримувати лише `document.uploaded`. Як це зробити?
en: The SNS topic `document-events` receives `document.uploaded` and `document.deleted`. The summarization queue should get only `document.uploaded`. How?

- [x] uk: Додати filter policy на підписку цієї черги за атрибутом типу події
  en: Add a filter policy on that queue's subscription by the event type attribute
- [ ] uk: Consumer читає все й видаляє зайві повідомлення без обробки, іншого способу немає
  en: The consumer reads everything and deletes unwanted messages; there is no other way
- [ ] uk: Продюсер має надсилати `document.uploaded` ще й напряму в чергу summarization
  en: The producer should also send `document.uploaded` straight to the summarization queue
- [ ] uk: Налаштувати redrive policy, щоб непотрібні типи йшли в DLQ
  en: Configure a redrive policy so unwanted types go to the DLQ

why.uk: Filter policy перевіряє SNS (за message attributes або, з `FilterPolicyScope: MessageBody`, за тілом), тож зайві повідомлення до черги не доходять, а продюсер не змінюється. DLQ призначена для збоїв, а не для фільтрації.
why.en: SNS evaluates the filter policy (on message attributes or, with `FilterPolicyScope: MessageBody`, on the body), so unwanted messages never reach the queue and the producer stays unchanged. A DLQ is for failures, not filtering.

#### 15

uk: Після масового імпорту продюсер публікує 1000 документів за хвилину, а consumers через rate limit LLM обробляють 200. Що відбувається з SQS-чергою?
en: After a bulk import the producer publishes 1,000 documents a minute, while consumers handle 200 because of the LLM rate limit. What happens to the SQS queue?

- [ ] uk: SQS відхиляє нові повідомлення, щойно consumers перестають встигати
  en: SQS rejects new messages as soon as the consumers fall behind
- [ ] uk: Надлишок одразу переходить у DLQ, щоб не перевантажити consumers
  en: The excess goes straight to the DLQ so the consumers are not overloaded
- [x] uk: Черга росте як буфер, а за віком найстаршого повідомлення стежать
  en: The queue grows as a buffer, and you watch the age of the oldest message
- [ ] uk: Consumers отримують повідомлення швидше, ніж можуть обробити, і починають їх губити
  en: Consumers are pushed messages faster than they can handle and start dropping them

why.uk: Черга згладжує піки: повідомлення чекають, а consumers забирають їх у власному темпі (pull). Межа — retention (за замовчуванням 4 дні, максимум 14), тому на `ApproximateAgeOfOldestMessage` ставлять алерт.
why.en: A queue smooths spikes: messages wait while consumers pull them at their own pace. The limit is retention (4 days by default, 14 at most), so `ApproximateAgeOfOldestMessage` gets an alert.

### Quiz: advanced

#### 1

uk: Сервіс записує документ у PostgreSQL, а потім публікує подію в SNS. Процес падає між commit і публікацією. Що це за проблема і як її вирішують?
en: A service writes a document to PostgreSQL and then publishes an event to SNS. The process crashes between the commit and the publish. What is the problem and how is it solved?

- [ ] uk: Проблеми немає: SNS сам повторить публікацію після перезапуску процесу, бо зберігає незавершені запити
  en: There is no problem: SNS retries the publish itself after the process restarts, since it keeps unfinished requests
- [ ] uk: Спершу публікувати подію, а потім робити commit, тоді нічого не загубиться, бо consumer дочекається запису
  en: Publish the event first and commit afterwards, then nothing is lost, since the consumer will wait for the row to appear
- [x] uk: Dual write: подія губиться. Рішення — transactional outbox: подія пишеться в ту саму транзакцію, а relay публікує її окремо
  en: A dual write: the event is lost. The fix is a transactional outbox: the event is written in the same transaction and a relay publishes it separately
- [ ] uk: Огорнути commit і публікацію в одну розподілену транзакцію через two-phase commit між PostgreSQL і SNS, щоб обидві дії пройшли разом
  en: Wrap the commit and the publish in one distributed transaction with two-phase commit between PostgreSQL and SNS, so both succeed or fail together

why.uk: Зміна порядку лише міняє проблему: подія про документ, якого немає. SNS не підтримує 2PC. Outbox дає at-least-once публікацію, тому consumers все одно мають бути ідемпотентними.
why.en: Swapping the order only swaps the problem: an event about a document that does not exist. SNS does not support 2PC. An outbox gives at-least-once publishing, so consumers must still be idempotent.

#### 2

uk: Visibility timeout черги — 30 секунд, а виклик LLM у consumer триває до 2 хвилин. Що відбувається і як виправити?
en: The queue's visibility timeout is 30 seconds and the LLM call in the consumer takes up to 2 minutes. What happens and how do you fix it?

- [ ] uk: SQS сам продовжить timeout, бо бачить, що consumer ще тримає відкрите зʼєднання, і поверне повідомлення в чергу лише після розриву зʼєднання або завершення процесу
  en: SQS extends the timeout by itself because it sees the consumer still holding an open connection, and requeues the message only after that connection drops or the process exits
- [x] uk: Повідомлення стає видимим посеред обробки і його бере інший consumer. Треба timeout більший за максимальну обробку або heartbeat через `ChangeMessageVisibility`
  en: The message becomes visible mid-processing and another consumer takes it. Set a timeout above the maximum processing time or send heartbeats with `ChangeMessageVisibility`
- [ ] uk: Повідомлення одразу йде в DLQ, бо обробка перевищила timeout, і щоб це виправити, треба збільшити `maxReceiveCount` у redrive policy
  en: The message goes straight to the DLQ because processing exceeded the timeout; the fix is to raise `maxReceiveCount` in the redrive policy
- [ ] uk: Нічого не відбувається, бо timeout рахується лише після видалення повідомлення, тож довгі виклики LLM на чергу не впливають
  en: Nothing happens, because the timeout only starts counting after the message is deleted, so long LLM calls do not affect the queue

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

- [ ] uk: 8 мікросервісів одразу, бо так кожен компонент масштабується окремо, команда швидше міняє код, а розділяти моноліт пізніше завжди дорожче й довше, ніж почати з сервісів
  en: 8 microservices from day one, because each component then scales on its own, the team changes code faster, and splitting a monolith later always costs more than starting with services
- [x] uk: Modular monolith з чіткими межами модулів, а окремі сервіси виносити, коли є реальна причина: інший профіль навантаження (GPU, LLM-воркери), незалежний деплой чи окрема команда
  en: A modular monolith with clear module boundaries, splitting out services when there is a real reason: a different load profile (GPU, LLM workers), independent deploys or a separate team
- [ ] uk: Один моноліт без меж між модулями, бо межі можна провести пізніше без зусиль, а на старті важливіше швидко показати першу версію
  en: One monolith without module boundaries, since boundaries can be drawn later with no effort, and shipping a first version fast matters more at the start
- [ ] uk: Serverless-функцію на кожен endpoint, бо це те саме, що мікросервіси, але дешевше
  en: A serverless function per endpoint, since it is the same as microservices but cheaper

why.uk: Мікросервіси коштують мережевих збоїв, розподілених транзакцій, окремого деплою й observability на кожен сервіс. Чіткі межі модулів дозволяють винести сервіс пізніше без переписування.
why.en: Microservices cost network failures, distributed transactions, and separate deploys and observability per service. Clear module boundaries let you extract a service later without a rewrite.

#### 5

uk: Після зміни embedding-моделі треба перебудувати індекс з усіх подій `document.*` за останні 60 днів. Який брокер для цього підходить?
en: After an embedding model change you must rebuild the index from all `document.*` events of the last 60 days. Which broker fits?

- [ ] uk: SQS, бо можна збільшити retention черги до 60 днів і перечитати всі повідомлення ще раз
  en: SQS, because the queue retention can be raised to 60 days and every message read again
- [ ] uk: RabbitMQ, бо він зберігає всі повідомлення після ack, і їх можна знову відправити в чергу для нового consumer
  en: RabbitMQ, because it keeps every message after the ack, so they can be pushed back into the queue
- [ ] uk: Standard SNS topic, бо він зберігає історію опублікованих повідомлень для нових підписників
  en: A standard SNS topic, because it keeps a history of published messages for new subscribers
- [x] uk: Kafka (або Kinesis) з відповідним retention: нова consumer group перечитує події з потрібного offset
  en: Kafka (or Kinesis) with a matching retention: a new consumer group replays events from the right offset

why.uk: SQS тримає повідомлення максимум 14 днів і видаляє їх після обробки, RabbitMQ видаляє після ack, standard SNS topic не зберігає історію (archive і replay є лише у FIFO topics). Replay — сильна сторона логу, а для черг джерелом правди лишається БД.
why.en: SQS keeps messages for at most 14 days and deletes them after processing, RabbitMQ deletes them after the ack, and a standard SNS topic keeps no history (archive and replay exist only for FIFO topics). Replay is the log's strength; with queues the database stays the source of truth.

#### 6

uk: Замовлення в AI-сервісі проходить кроки: списати кредити, запустити генерацію, надіслати результат. Генерація впала після списання. Як координувати такий процес між сервісами?
en: An order in an AI service goes through steps: charge credits, run the generation, deliver the result. The generation failed after the charge. How do you coordinate such a process across services?

- [ ] uk: Розподілена транзакція через two-phase commit між усіма сервісами, щоб списання відкотилося автоматично
  en: A distributed transaction with two-phase commit across all services, so the charge rolls back automatically
- [x] uk: Saga: кожен крок — локальна транзакція, а при збої виконуються компенсуючі дії, наприклад повернення кредитів
  en: A saga: each step is a local transaction, and on failure compensating actions run, such as refunding the credits
- [ ] uk: Повторювати генерацію безкінечно, доки вона не пройде, бо кредити вже списано й відкотити їх не можна
  en: Retry the generation forever until it succeeds, since the credits are already charged and cannot be rolled back
- [ ] uk: Нічого не робити: клієнт сам звернеться в підтримку, і кредити повернуть вручну
  en: Do nothing: the client will contact support, and the credits get refunded by hand

why.uk: 2PC між сервісами і брокерами майже не застосовний. Saga буває хореографією (сервіси реагують на події) або оркестрацією (координатор, наприклад Temporal), і кожен крок має компенсацію.
why.en: 2PC across services and brokers is rarely practical. A saga is either choreographed (services react to events) or orchestrated (a coordinator such as Temporal), and every step has a compensation.

#### 7

uk: Щоб зберегти порядок, усі повідомлення FIFO-черги відправляють з однаковим `MessageGroupId="default"`. Які наслідки в продакшні?
en: To keep order, every message in a FIFO queue is sent with the same `MessageGroupId="default"`. What are the consequences in production?

- [ ] uk: Жодних: SQS сам розпаралелить обробку між consumers, зберігаючи порядок
  en: None: SQS parallelises processing across consumers while keeping the order
- [x] uk: Обробка стає послідовною, а одне проблемне повідомлення блокує всю чергу до DLQ
  en: Processing turns serial, and one bad message blocks the queue until the DLQ
- [ ] uk: Consumers отримуватимуть повідомлення у випадковому порядку, бо група дає лише дедуплікацію
  en: Consumers get messages in random order, since a group only provides deduplication
- [ ] uk: FIFO-черга автоматично переключиться в режим standard після перевищення ліміту
  en: The FIFO queue switches to standard mode automatically once a limit is exceeded

why.uk: Поки повідомлення групи in flight, SQS не віддає наступних із тієї ж групи, тож паралелізму немає, а poison message блокує все до `maxReceiveCount`. Групою роблять сутність, для якої важливий порядок, наприклад document id.
why.en: While a group's message is in flight, SQS returns no further messages from that group, so there is no parallelism, and a poison message blocks everything until `maxReceiveCount`. The group should be the entity whose order matters, such as the document id.

#### 8

uk: Воркери читають Redis Stream через `XREADGROUP`. Один воркер отримав 50 записів і впав без `XACK`. Що станеться з цими записами?
en: Workers read a Redis Stream with `XREADGROUP`. One worker took 50 entries and crashed without `XACK`. What happens to those entries?

- [ ] uk: Redis поверне їх у stream через 30 секунд, як visibility timeout у SQS
  en: Redis returns them to the stream after 30 seconds, like the SQS visibility timeout
- [ ] uk: Їх втрачено: запис вважається доставленим, щойно `XREADGROUP` його повернув
  en: They are lost: an entry counts as delivered once `XREADGROUP` has returned it
- [ ] uk: Redis одразу перерозподілить їх між іншими consumers групи
  en: Redis immediately redistributes them among the other consumers in the group
- [x] uk: Висять у Pending Entries List, доки їх не забере `XAUTOCLAIM`
  en: They sit in the Pending Entries List until `XAUTOCLAIM` takes them

why.uk: Автоматичної повторної доставки немає: потрібен окремий процес, що через `XPENDING`/`XAUTOCLAIM` забирає записи, які надто довго не підтверджені, і рахує спроби, щоб відправити poison message у власний dead-letter stream.
why.en: There is no automatic redelivery: a separate process must use `XPENDING`/`XAUTOCLAIM` to take over entries unacknowledged for too long and count attempts, moving poison messages to your own dead-letter stream.

#### 9

uk: Kafka-топік на 12 партицій має key `tenant_id`, і один клієнт дає 70% трафіку. Lag росте лише на одній партиції. Що допоможе?
en: A 12-partition Kafka topic is keyed by `tenant_id`, and one customer produces 70% of the traffic. Lag grows on only one partition. What helps?

- [x] uk: Дрібніший key (document id), якщо порядок потрібен лише в межах документа
  en: A finer key (the document id), if order matters only within a document
- [ ] uk: Збільшити кількість партицій до 48, щоб навантаження розподілилося само собою
  en: Raise the partition count to 48 so that the load spreads out on its own
- [ ] uk: Додати consumers у групу, щоб гарячу партицію читали кілька процесів одночасно
  en: Add consumers to the group so that several processes read the hot partition at once
- [ ] uk: Увімкнути compression на продюсері, щоб гаряча партиція отримувала менше даних
  en: Turn on producer compression so that the hot partition receives far less data

why.uk: Усі записи з одним key йдуть в одну партицію, тож нові партиції чи consumers її не розвантажать: партицію в групі читає лише один consumer. Key визначає, де потрібен порядок, тому його обирають якомога дрібнішим.
why.en: All records with one key go to one partition, so more partitions or consumers will not relieve it: a partition is read by only one consumer in the group. The key defines where order is needed, so choose it as fine-grained as possible.

#### 10

uk: Воркери автоматично масштабуються за глибиною SQS-черги, але вузьке місце — rate limit LLM-провайдера. Що станеться під час піку і що робити?
en: Workers autoscale on SQS queue depth, but the bottleneck is the LLM provider's rate limit. What happens during a spike and what should you do?

- [ ] uk: Пропускна здатність зросте пропорційно кількості воркерів, тож масштабування коректне
  en: Throughput grows in proportion to the worker count, so the scaling is correct
- [ ] uk: Провайдер підвищить ліміт автоматично, побачивши стабільне навантаження
  en: The provider raises the limit automatically once it sees steady load
- [x] uk: Більше воркерів дасть більше 429 і повторів; потрібен спільний ліміт конкурентності
  en: More workers mean more 429s and retries; you need a shared concurrency cap
- [ ] uk: Черга переповниться й почне губити повідомлення, тож варто перейти на Kafka
  en: The queue overflows and starts losing messages, so you should move to Kafka

why.uk: Коли стелю задає зовнішній ліміт, нові воркери лише конкурують за ті самі токени. Конкурентність обмежують спільним token bucket (наприклад, у Redis), а черга тримає надлишок; автомасштабування має враховувати цю стелю.
why.en: When an external limit sets the ceiling, new workers only compete for the same tokens. Concurrency is capped with a shared token bucket (for example in Redis) while the queue holds the excess; autoscaling must respect that ceiling.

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

- uk: Завантажити в Pandas 50 000 відгуків з Amazon Reviews 2023: `hf_hub_download` файлу `raw/review_categories/All_Beauty.jsonl` з датасету `McAuley-Lab/Amazon-Reviews-2023` і `pd.read_json(..., lines=True, nrows=50_000)` (loading script не підтримується в datasets 4.x); зробити мітку `negative` для rating ≤ 2 і `positive` для ≥ 4 і вивести частки класів, кількість пропусків по колонках і `describe()` довжини текстів.
  en: Load 50,000 reviews from Amazon Reviews 2023 into Pandas: `hf_hub_download` of `raw/review_categories/All_Beauty.jsonl` from the `McAuley-Lab/Amazon-Reviews-2023` dataset and `pd.read_json(..., lines=True, nrows=50_000)` (its loading script is not supported in datasets 4.x); label rating ≤ 2 as `negative` and ≥ 4 as `positive`, and print class shares, missing values per column and `describe()` of text length.
- uk: До розбиття очистити тексти (HTML-розмітка, порожні й коротші за 20 символів, дублікати) і вивести кількість видалених рядків за кожною причиною; після розбиття перевірити через `assert`, що перетин текстів train і test дорівнює 0.
  en: Before splitting, clean the texts (HTML markup, empty or shorter than 20 characters, duplicates) and print how many rows were removed per reason; after splitting, `assert` that the overlap of train and test texts is 0.
- uk: Розбити дані на train/validation/test 70/15/15 двома викликами `train_test_split` зі `stratify` і `random_state=42` та вивести частки класів у кожній частині (вони мають збігатися до ±1%).
  en: Split the data 70/15/15 into train/validation/test with two `train_test_split` calls using `stratify` and `random_state=42`, and print class shares in each part (they should match within ±1%).
- uk: Зібрати `Pipeline` з `TfidfVectorizer` і `LogisticRegression` та вивести `classification_report` і confusion matrix.
  en: Build a `Pipeline` of `TfidfVectorizer` and `LogisticRegression` and print the `classification_report` and confusion matrix.
- uk: Навчити `DummyClassifier(strategy="most_frequent")` і вивести таблицю `model | accuracy | macro_f1 | recall_negative` для нього і для pipeline на validation set, плюс 2–3 речення, чому accuracy тут оманлива.
  en: Train a `DummyClassifier(strategy="most_frequent")` and print a table `model | accuracy | macro_f1 | recall_negative` for it and the pipeline on the validation set, plus 2–3 sentences on why accuracy misleads here.
- uk: Підібрати гіперпараметр `alpha` (сила регуляризації; у scikit-learn 1.10 він замінив застарілий `C`) через `GridSearchCV` на pipeline, не торкаючись test set.
  en: Tune the `alpha` hyperparameter (regularization strength; in scikit-learn 1.10 it replaced the deprecated `C`) with `GridSearchCV` on the pipeline without touching the test set.
- uk: Згенерувати дані `y = 3x + 2 + шум` (200 точок), реалізувати gradient descent для лінійної регресії на NumPy і зберегти `loss.png` з кривими MSE для learning rate 0.001, 0.01 і 0.5 (один із них має розійтися); знайдені ваги близькі до 3 і 2.
  en: Generate `y = 3x + 2 + noise` (200 points), implement gradient descent for linear regression in NumPy, and save `loss.png` with MSE curves for learning rates 0.001, 0.01 and 0.5 (one should diverge); the learned weights are close to 3 and 2.

### Project

uk: Класифікатор текстів відгуків на 50 000 відгуків Amazon Reviews 2023 `All_Beauty` із Task 1 (rating ≤ 2 — `negative`, ≥ 4 — `positive`, 3 відкинуто): (1) дані очищено (HTML, тексти коротші за 20 символів, дублікати; кількість видалених рядків за причинами надруковано) і розбито на train/test зі стратифікацією, жоден текст не потрапляє в обидві частини; (2) pipeline `TfidfVectorizer` + `LogisticRegression`, `alpha` (і n-gram range) підібрано через `GridSearchCV` з 5-fold cross-validation лише на train; (3) на відкладеному test set README містить таблицю `model | accuracy | precision_negative | recall_negative | macro_f1` для підібраного pipeline і `DummyClassifier(strategy="most_frequent")` та confusion matrix; (4) README містить розбір щонайменше 20 помилок на test set, згрупованих за причиною (`text | true | predicted | probability | cause`), і 3–5 висновків про те, що змінити.
en: A review text classifier on the 50,000 Amazon Reviews 2023 `All_Beauty` reviews from Task 1 (rating ≤ 2 `negative`, ≥ 4 `positive`, 3 dropped): (1) the data is cleaned (HTML, texts under 20 characters, duplicates; rows removed per reason are printed) and split into train/test with stratification, with no text in both parts; (2) a `TfidfVectorizer` + `LogisticRegression` pipeline with `alpha` (and the n-gram range) tuned by `GridSearchCV` with 5-fold cross-validation on train only; (3) on the held-out test set the README has a table `model | accuracy | precision_negative | recall_negative | macro_f1` for the tuned pipeline and `DummyClassifier(strategy="most_frequent")`, plus the confusion matrix; (4) the README has an analysis of at least 20 misclassified test reviews grouped by cause (`text | true | predicted | probability | cause`) and 3–5 conclusions on what to change.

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

#### 10

uk: Модель має передбачити ціну квартири за площею, районом і поверхом. Який це тип задачі?
en: A model must predict an apartment's price from its area, district and floor. What type of task is it?

- [ ] uk: Classification, бо район і поверх — категоріальні ознаки
  en: Classification, because district and floor are categorical features
- [ ] uk: Clustering, бо квартири треба згрупувати за схожістю цін
  en: Clustering, because apartments must be grouped by similar prices
- [x] uk: Regression, бо target — неперервне числове значення
  en: Regression, because the target is a continuous numeric value
- [ ] uk: Unsupervised learning, бо ціну ніхто не розмічав вручну
  en: Unsupervised learning, because nobody labelled the prices by hand

why.uk: Тип задачі визначає target, а не ознаки: число — regression, клас — classification. Ціни з історії продажів — це і є labels, тож це supervised learning.
why.en: The task type is set by the target, not the features: a number means regression, a class means classification. Prices from past sales are the labels, so it is supervised learning.

#### 11

uk: `LogisticRegression` (scikit-learn 1.10+) перенавчається на TF-IDF ознаках. Як змінити параметр `alpha`?
en: A `LogisticRegression` (scikit-learn 1.10+) overfits on TF-IDF features. How do you change the `alpha` parameter?

- [x] uk: Збільшити `alpha`, бо це сила регуляризації
  en: Increase `alpha`, because it is the regularization strength
- [ ] uk: Зменшити `alpha`, бо менше `alpha` — сильніша регуляризація
  en: Decrease `alpha`, because a smaller `alpha` means stronger regularization
- [ ] uk: Не чіпати `alpha`, бо він впливає лише на швидкість збіжності
  en: Leave `alpha` alone, because it only affects convergence speed
- [ ] uk: Поставити `alpha=0`, щоб спростити модель
  en: Set `alpha=0` to make the model simpler

why.uk: У scikit-learn 1.10 `alpha` замінив застарілий `C` (`alpha = 1/C`): більше `alpha` сильніше штрафує великі ваги й спрощує модель. `alpha=0` взагалі вимикає штраф і посилює перенавчання.
why.en: In scikit-learn 1.10 `alpha` replaced the deprecated `C` (`alpha = 1/C`): a larger `alpha` penalises large weights harder and simplifies the model. `alpha=0` switches the penalty off and makes overfitting worse.

#### 12

uk: Що дає 5-fold cross-validation на train порівняно з одним validation split?
en: What does 5-fold cross-validation on train give compared with a single validation split?

- [ ] uk: Упʼятеро більше тренувальних даних, бо кожен приклад копіюється в 5 фолдів
  en: Five times more training data, since every example is copied into 5 folds
- [x] uk: Стабільнішу оцінку: кожен приклад раз у validation, видно й розкид між фолдами
  en: A steadier score: each example is validated once, and fold spread is visible
- [ ] uk: Можливість не відкладати test set, бо cross-validation його повністю й надійно замінює
  en: The option to skip a test set, because cross-validation fully replaces it
- [ ] uk: Гарантію відсутності overfitting, бо модель бачить усі дані хоча б раз
  en: A guarantee against overfitting, because the model sees all data at least once

why.uk: Оцінка з одного split залежить від того, які приклади випадково туди потрапили; середнє з 5 фолдів надійніше, а розкид показує невизначеність. Test set для фінальної перевірки все одно потрібен.
why.en: A single-split score depends on which examples happened to land in it; the average of 5 folds is more reliable, and the spread shows uncertainty. You still need a test set for the final check.

#### 13

uk: Класифікатор спаму: TP = 40, FP = 10, FN = 40. Чому приблизно дорівнює F1?
en: A spam classifier: TP = 40, FP = 10, FN = 40. What is F1 approximately?

- [ ] 0.50
- [ ] 0.65
- [ ] 0.80
- [x] 0.62

why.uk: Precision = 40/50 = 0,8, recall = 40/80 = 0,5, F1 = 2·0,8·0,5/(0,8+0,5) ≈ 0,62. Гармонічне середнє ближче до меншої з двох метрик, ніж звичайне середнє 0,65.
why.en: Precision = 40/50 = 0.8, recall = 40/80 = 0.5, F1 = 2·0.8·0.5/(0.8+0.5) ≈ 0.62. The harmonic mean sits closer to the smaller metric than the plain average of 0.65.

#### 14

uk: `a` має shape `(3, 1)`, `b` має shape `(4,)`. Що дасть `a + b` у NumPy?
en: `a` has shape `(3, 1)` and `b` has shape `(4,)`. What does `a + b` give in NumPy?

- [ ] uk: `ValueError`, бо розміри 3 і 4 несумісні
  en: `ValueError`, because sizes 3 and 4 are incompatible
- [x] uk: Масив shape `(3, 4)` через broadcasting
  en: An array of shape `(3, 4)` via broadcasting
- [ ] uk: Масив shape `(4, 3)`, бо `b` стає стовпцем
  en: An array of shape `(4, 3)`, since `b` becomes a column
- [ ] uk: Масив shape `(3, 1)`, у який додано суму `b`
  en: An array of shape `(3, 1)` with the sum of `b` added

why.uk: Broadcasting вирівнює shapes справа: `(3, 1)` і `(1, 4)`; розмір 1 розтягується, тож результат `(3, 4)`. Ця сама поведінка часто дає тихі баги, коли очікували поелементне додавання.
why.en: Broadcasting aligns shapes from the right: `(3, 1)` and `(1, 4)`; a size of 1 is stretched, so the result is `(3, 4)`. The same behaviour often causes silent bugs when element-wise addition was expected.

#### 15

uk: Яку loss function зазвичай мінімізують для бінарної класифікації з виходом-ймовірністю?
en: Which loss function is usually minimised for binary classification with a probability output?

- [ ] uk: Accuracy, бо вона напряму вимірює частку правильних відповідей моделі
  en: Accuracy, because it directly measures the share of correct model answers
- [ ] uk: Mean squared error, бо вона найкраще штрафує впевнені помилки
  en: Mean squared error, because it penalises confident mistakes best
- [x] uk: Log loss (binary cross-entropy): сильно штрафує впевнені помилки
  en: Log loss (binary cross-entropy), harsh on confident mistakes
- [ ] uk: F1, бо вона враховує і precision, і recall одночасно
  en: F1, because it accounts for both precision and recall at once

why.uk: Log loss гладка й диференційовна, тож працює з gradient descent, і різко зростає, коли модель упевнено помиляється. Accuracy і F1 — сходинкові метрики оцінки, а не функції для оптимізації.
why.en: Log loss is smooth and differentiable, so it works with gradient descent, and it grows sharply when the model is confidently wrong. Accuracy and F1 are step-like evaluation metrics, not functions to optimise.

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

#### 5

uk: Логістичну регресію з L2 навчають на ознаках `income` (у гривнях, до мільйонів) і `age` (у роках) без масштабування. Що не так з регуляризацією?
en: A logistic regression with L2 is trained on `income` (in hryvnias, up to millions) and `age` (in years) without scaling. What is wrong with the regularization?

- [ ] uk: L2 сильніше штрафує великі ознаки на кшталт `income`, тож модель її придушить
  en: L2 penalises large features such as `income` harder, so the model suppresses it
- [x] uk: Ознакам з малими значеннями, як `age`, потрібні великі ваги, і L2 штрафує їх зайво
  en: Small-valued features such as `age` need big weights, so L2 penalises them unfairly
- [ ] uk: Нічого: регуляризатор сам нормалізує ознаки, тож їхній масштаб не має значення
  en: Nothing: the regularizer normalises the features itself, so their scale does not matter
- [ ] uk: Масштаб впливає лише на швидкість збіжності solver, а не на ваги чи якість
  en: Scale affects only the solver's convergence speed, not the learned weights or quality

why.uk: Штраф L2 дивиться лише на величину ваг, а потрібна вага залежить від одиниць ознаки: `age` у роках потребує більшої ваги, ніж `income` у гривнях, тож її штрафують сильніше незалежно від корисності. Тому перед регуляризованими лінійними моделями в `Pipeline` ставлять `StandardScaler`.
why.en: The L2 penalty looks only at weight size, while the needed weight depends on the feature's units: `age` in years needs a larger weight than `income` in hryvnias, so it is penalised harder regardless of usefulness. That is why `StandardScaler` goes into the `Pipeline` before regularized linear models.

#### 6

uk: У моделі churn feature importance показує, що майже все вирішує ознака `days_since_last_support_ticket`, а ROC-AUC 0,99. Що перевірити першим?
en: In a churn model, feature importance shows that `days_since_last_support_ticket` decides almost everything, and ROC-AUC is 0.99. What do you check first?

- [x] uk: Чи не обчислюється ознака з даних після моменту прогнозу, тобто target leakage
  en: Whether the feature uses data from after prediction time, i.e. target leakage
- [ ] uk: Чи достатньо дерев у моделі, бо одна домінантна ознака — ознака underfitting
  en: Whether the model has enough trees, since one dominant feature signals underfitting
- [ ] uk: Чи правильно нормалізовано ознаку, бо без scaling її вага завищується
  en: Whether the feature is normalised, since without scaling its weight is inflated
- [ ] uk: Нічого: висока ROC-AUC і сильна ознака означають, що модель готова до релізу
  en: Nothing: a high ROC-AUC and a strong feature mean the model is ready to ship

why.uk: Підозріло ідеальна метрика й одна домінантна ознака — класичний симптом leakage: наприклад, тікет «закрийте акаунт» створюється вже в момент відтоку. Кожна ознака має бути доступна на момент прогнозу.
why.en: A suspiciously perfect metric and one dominant feature are a classic leakage symptom: for example, a "close my account" ticket is created at the moment of churn. Every feature must be available at prediction time.

#### 7

uk: Після `GridSearchCV` на 200 комбінаціях команда звітує `best_score_` як очікувану якість у production. Що не так?
en: After `GridSearchCV` over 200 combinations, the team reports `best_score_` as the expected production quality. What is wrong?

- [ ] uk: `best_score_` обчислюється на train-фолдах, тож це training score, а не validation
  en: `best_score_` is computed on the training folds, so it is a training score
- [x] uk: Максимум із 200 оцінок на тих самих фолдах завищений; потрібен test або nested CV
  en: The maximum of 200 scores on the same folds is inflated; you need test or nested CV
- [ ] uk: `GridSearchCV` не перенавчає модель на всіх даних, тож оцінка занижена
  en: `GridSearchCV` does not refit on all data, so the estimate is too low
- [ ] uk: Нічого: cross-validation вже дає незміщену оцінку для будь-якої кількості комбінацій
  en: Nothing: cross-validation already gives an unbiased estimate for any number of combinations

why.uk: Обираючи найкращу з багатьох конфігурацій, ви частково підганяєте під шум у фолдах, тож переможець виглядає кращим, ніж є. Чесну оцінку дає відкладений test set або nested cross-validation.
why.en: Picking the best of many configurations partly fits the noise in the folds, so the winner looks better than it is. An honest estimate comes from a held-out test set or nested cross-validation.

#### 8

uk: Позитивного класу 3%. Команда зробила oversampling позитивних прикладів, а потім `train_test_split`. Recall на validation чудовий, у production — ні. Чому?
en: The positive class is 3%. The team oversampled positives and then ran `train_test_split`. Validation recall is great, production recall is not. Why?

- [ ] uk: Oversampling змінює labels негативних прикладів, тож модель вчиться на випадковому шумі
  en: Oversampling changes the labels of negative examples, so the model learns noise
- [ ] uk: Після oversampling класи рівні, а для рівних класів recall не має сенсу
  en: After oversampling the classes are equal, and recall is meaningless for equal classes
- [ ] uk: Oversampling працює лише з деревами, а для лінійних моделей він шкодить
  en: Oversampling only works with trees and hurts linear models
- [x] uk: Копії тих самих позитивів опинилися і в train, і у validation, тож це leakage
  en: Copies of the same positives ended up in both train and validation: leakage

why.uk: Resampling роблять лише на train-частині кожного split, наприклад у `Pipeline` з imbalanced-learn, або замінюють на `class_weight`. Validation має зберігати реальний розподіл класів.
why.en: Resample only the training part of each split, for example in an imbalanced-learn `Pipeline`, or use `class_weight` instead. Validation must keep the real class distribution.

#### 9

uk: Модель на 50 000 TF-IDF ознак має бути компактною й зрозумілою: показати бізнесу, які слова впливають. Яку регуляризацію обрати і чим за це заплатите?
en: A model on 50,000 TF-IDF features must be compact and explainable: show the business which words matter. Which regularization do you choose, and what is the cost?

- [ ] uk: L2: вона обнуляє більшість ваг, але погано працює з розрідженими даними
  en: L2: it zeroes most weights, but works poorly with sparse data
- [x] uk: L1: обнуляє більшість ваг, але з корельованих ознак бере одну майже навмання
  en: L1: zeroes most weights, but picks one of correlated features almost at random
- [ ] uk: Без регуляризації: тоді всі ваги чесні й найлегше інтерпретуються бізнесом
  en: None: then all weights are honest and easiest for the business to interpret
- [ ] uk: L2 з дуже великим `C`, бо тоді всі малі ваги автоматично стають точно нулями
  en: L2 with a very large `C`, because all small weights then automatically become exactly zero

why.uk: L1 (lasso) дає розріджену модель, тобто вбудований feature selection; L2 лише зменшує ваги, не обнуляючи їх. Ціна L1 — нестабільний вибір серед корельованих ознак, тож список слів може змінюватися між перенавчаннями.
why.en: L1 (lasso) gives a sparse model, i.e. built-in feature selection; L2 only shrinks weights without zeroing them. L1's cost is an unstable choice among correlated features, so the word list can change between retrains.

#### 10

uk: Глибока мережа із sigmoid в усіх шарах майже не вчиться: ваги перших шарів ледь змінюються. Що відбувається і що допомагає?
en: A deep network with sigmoid in every layer barely learns: the first layers' weights hardly change. What is happening and what helps?

- [x] uk: Vanishing gradients: похідні sigmoid малі; допомагають ReLU і residual connections
  en: Vanishing gradients: sigmoid derivatives are small; ReLU and residual connections help
- [ ] uk: Overfitting перших шарів: потрібен сильніший dropout саме на вході мережі
  en: The first layers overfit: you need stronger dropout right at the network input
- [ ] uk: Learning rate завеликий: кроки перестрибують мінімум лише в перших шарах
  en: The learning rate is too high: steps overshoot the minimum only in the first layers
- [ ] uk: Backpropagation технічно не доходить до перших шарів, якщо мережа глибша за 10 шарів
  en: Backpropagation technically does not reach the first layers if the network is deeper than 10 layers

why.uk: Похідна sigmoid не більша за 0,25, і за ланцюговим правилом градієнт для ранніх шарів множиться на неї в кожному шарі та згасає. ReLU, residual connections і нормалізація зберігають градієнт.
why.en: The sigmoid derivative is at most 0.25, and by the chain rule the gradient for early layers is multiplied by it at every layer and fades. ReLU, residual connections and normalization preserve the gradient.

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

- uk: Взяти абзац ~100 слів англійською і його український переклад, токенізувати через `AutoTokenizer` для `gpt2` і `Qwen/Qwen2.5-0.5B` і вивести таблицю (tokenizer, мова, слів, токенів, токенів на слово) плюс розбиття 5 рідкісних слів на токени.
  en: Take a ~100-word paragraph in English and its Ukrainian translation, tokenize both with `AutoTokenizer` for `gpt2` and `Qwen/Qwen2.5-0.5B`, and print a table (tokenizer, language, words, tokens, tokens per word) plus the token split of 5 rare words.
- uk: Отримати embeddings для 20 речень через sentence-transformers, реалізувати cosine similarity на NumPy і знайти 3 найближчі речення для кожного.
  en: Get embeddings for 20 sentences with sentence-transformers, implement cosine similarity in NumPy, and find the 3 nearest sentences for each.
- uk: Через `pipeline("text-generation")` з `Qwen/Qwen2.5-0.5B-Instruct` згенерувати по 3 відповіді на один prompt для `do_sample=False` і для сітки `temperature` {0.2, 0.7, 1.2} × `top_p` {0.5, 1.0} і зберегти Markdown-таблицю (temperature, top_p, відповіді, скільки з 3 різні).
  en: With `pipeline("text-generation")` and `Qwen/Qwen2.5-0.5B-Instruct`, generate 3 outputs for one prompt with `do_sample=False` and for a grid of `temperature` {0.2, 0.7, 1.2} × `top_p` {0.5, 1.0}, and save a Markdown table (temperature, top_p, outputs, how many of 3 are distinct).
- uk: Взяти книгу з Project Gutenberg, порахувати токени через `tiktoken` (`o200k_base`) і написати `split_to_fit(text, max_tokens, overlap)`; pytest перевіряє, що кожен chunk ≤ `max_tokens` і що chunks без overlap відновлюють увесь текст.
  en: Take a Project Gutenberg book, count its tokens with `tiktoken` (`o200k_base`) and write `split_to_fit(text, max_tokens, overlap)`; a pytest checks that every chunk is ≤ `max_tokens` and that the chunks without overlap rebuild the whole text.
- uk: Поставити моделі з Task 3 (або будь-якому chat LLM) 10 питань про маловідомі факти чи посилання на статті, вибрати 5 вигаданих відповідей і для кожної записати в таблицю: питання, відповідь, правильний факт із джерелом, доданий у prompt фрагмент контексту і чи стала відповідь правильною після повтору.
  en: Ask the model from Task 3 (or any chat LLM) 10 questions about obscure facts or paper citations, pick 5 made-up answers, and record for each in a table: question, answer, the true fact with its source, the context snippet you added to the prompt, and whether the re-run answer became correct.
- uk: Реалізувати scaled dot-product attention на NumPy для 4 токенів (`softmax(Q @ K.T / sqrt(d)) @ V`) і перевірити, що ваги в кожному рядку в сумі дають 1.
  en: Implement scaled dot-product attention in NumPy for 4 tokens (`softmax(Q @ K.T / sqrt(d)) @ V`) and check that the weights in each row sum to 1.

### Project

uk: Міні-трансформер у NumPy і звіт про токенізацію: (1) scaled dot-product і multi-head attention з causal mask як розвиток Task 6; (2) forward pass GPT-2 small (`gpt2` з Hugging Face, ваги завантажено в NumPy), logits якого збігаються з `transformers` з `atol=1e-3` на промпті з 20 токенів; (3) таблиця `tokenizer | language | tokens | tokens_per_word | cost_usd | context_share` для англійського абзацу і його українського перекладу з Task 1 щонайменше для трьох токенізаторів (наприклад, tiktoken `o200k_base`, `Qwen/Qwen2.5-0.5B` і Claude через безкоштовний endpoint `count_tokens`, потрібен API key), ціни й context windows з датою; (4) README з 5–10 реченнями про prefill і decode та про те, коли довжина промпту важить більше, ніж розмір моделі, кожне з опорою на число з таблиці.
en: A mini transformer in NumPy plus a tokenization report: (1) scaled dot-product and multi-head attention with a causal mask, extending Task 6; (2) a forward pass of GPT-2 small (`gpt2` from Hugging Face, weights loaded into NumPy) whose logits match `transformers` within `atol=1e-3` on a 20-token prompt; (3) a table `tokenizer | language | tokens | tokens_per_word | cost_usd | context_share` for the English paragraph and its Ukrainian translation from Task 1 with at least three tokenizers (for example tiktoken `o200k_base`, `Qwen/Qwen2.5-0.5B` and Claude through the free `count_tokens` endpoint, which needs an API key), with dated prices and context windows; (4) a README with 5–10 sentences on prefill versus decode and on when prompt length matters more than model size, each backed by a number from the table.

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

#### 9

uk: Модель генерує відповідь у 300 токенів. Що зберігає KV cache і навіщо?
en: A model generates a 300-token answer. What does the KV cache store and why?

- [ ] uk: Готові відповіді на попередні запити, щоб повторне питання не генерувати наново
  en: Finished answers to earlier requests, so that a repeated question is not generated again
- [x] uk: Keys і values уже оброблених токенів, щоб кожен новий токен не перераховував їх
  en: Keys and values of tokens already processed, so each new token does not recompute them
- [ ] uk: Embeddings усіх токенів словника, щоб не завантажувати embedding-матрицю з диска
  en: Embeddings of every vocabulary token, so the embedding matrix is not loaded from disk
- [ ] uk: Ваги верхніх шарів моделі, щоб під час decode їх не читати з памʼяті GPU повторно
  en: Weights of the top model layers, so decode does not read them from GPU memory again

why.uk: Під час decode новий токен звертається через attention до всіх попередніх; їхні keys і values не змінюються, тож їх кешують і додають лише keys і values нового токена.
why.en: During decode the new token attends to all previous ones; their keys and values do not change, so they are cached and only the new token's keys and values are appended.

#### 10

uk: Що саме вчиться робити decoder-only LLM під час pretraining?
en: What exactly does a decoder-only LLM learn to do during pretraining?

- [ ] uk: Відповідати на питання, навчаючись на розмічених людьми парах «питання — відповідь»
  en: Answer questions from human-labelled question-and-answer pairs
- [ ] uk: Класифікувати тексти за темами, які анотатори задали для всього корпусу
  en: Classify texts into topics that annotators assigned to the whole corpus
- [ ] uk: Виконувати інструкції користувача, отримуючи оцінки людей за кожну відповідь
  en: Follow user instructions while receiving human ratings for each answer
- [x] uk: Передбачати наступний токен на величезному корпусі тексту без ручної розмітки
  en: Predict the next token on a huge text corpus without manual labelling

why.uk: Pretraining — self-supervised: мітка для кожної позиції — це просто наступний токен тексту. Інструкції та оцінки людей зʼявляються пізніше, на етапі instruction tuning.
why.en: Pretraining is self-supervised: the label for each position is simply the next token of the text. Instructions and human ratings come later, during instruction tuning.

#### 11

uk: Чим embedding слова «bank» у word2vec відрізняється від його представлення всередині transformer?
en: How does the word2vec embedding of "bank" differ from its representation inside a transformer?

- [x] uk: У word2vec вектор один для всіх значень, а в transformer залежить від контексту речення
  en: word2vec has one vector for every sense, while in a transformer it depends on the sentence context
- [ ] uk: word2vec враховує контекст усього речення, а transformer дає кожному слову фіксований вектор
  en: word2vec takes the sentence context into account, while a transformer gives each word a fixed vector
- [ ] uk: Обидва дають один фіксований вектор, просто в transformer його розмірність більша
  en: Both give one fixed vector; the transformer's vector simply has a higher dimension
- [ ] uk: word2vec працює лише з окремими літерами, а transformer — з цілими словами
  en: word2vec works only with single letters, while a transformer works with whole words

why.uk: Static embeddings (word2vec, GloVe) дають «bank» той самий вектор і для берега, і для банку. Шари self-attention змішують сусідні токени, тож представлення стає контекстним.
why.en: Static embeddings (word2vec, GloVe) give "bank" the same vector for a river bank and a bank account. Self-attention layers mix in neighbouring tokens, so the representation becomes contextual.

#### 12

uk: Навіщо у scaled dot-product attention `Q @ K.T` ділять на `sqrt(d)`?
en: Why is `Q @ K.T` divided by `sqrt(d)` in scaled dot-product attention?

- [ ] uk: Щоб ваги в кожному рядку в сумі давали 1 ще до застосування softmax
  en: So the weights in each row sum to 1 even before softmax is applied
- [ ] uk: Щоб зменшити обсяг памʼяті, потрібний для збереження матриці attention
  en: To reduce the memory needed to store the attention matrix
- [x] uk: Щоб скалярні добутки не росли з розмірністю і softmax не насичувався
  en: So dot products do not grow with dimension and softmax does not saturate
- [ ] uk: Щоб токени, розташовані далеко один від одного, отримували менші ваги
  en: So that tokens far apart from each other in the text receive smaller weights

why.uk: Дисперсія скалярного добутку росте разом із `d`; великі значення роблять softmax майже one-hot із дуже малими градієнтами. Суму 1 забезпечує сам softmax, а не ділення.
why.en: The variance of a dot product grows with `d`; large values make softmax nearly one-hot with tiny gradients. Summing to 1 is softmax's own job, not the division's.

#### 13

uk: Що станеться з encoder на кшталт BERT (двонаправлений attention без маски), якщо прибрати positional encoding?
en: What happens to an encoder such as BERT (bidirectional attention, no mask) if positional encoding is removed?

- [ ] uk: Модель не зможе обробити речення, довше за кількість attention heads
  en: The model cannot process a sentence longer than the number of attention heads
- [ ] uk: Attention обмежиться сусідніми токенами, тож далекі звʼязки зникнуть
  en: Attention becomes limited to neighbouring tokens, so long-range links vanish
- [ ] uk: Нічого суттєвого: порядок слів модель і так бачить через самі token embeddings
  en: Nothing significant: the model sees word order through the embeddings anyway
- [x] uk: Attention не розрізнятиме порядок: «пес кусає чоловіка» = «чоловік кусає пса»
  en: Attention cannot tell order apart: "dog bites man" equals "man bites dog"

why.uk: Self-attention без маски — це зважена сума за схожістю, яка не залежить від порядку елементів. Positional encodings (абсолютні, RoPE тощо) додають інформацію про позицію; decoder із causal mask частково відновлює порядок із самої маски, але на це не покладаються.
why.en: Unmasked self-attention is a similarity-weighted sum that does not depend on element order. Positional encodings (absolute, RoPE and others) add position information; a decoder with a causal mask partly recovers order from the mask itself, but nobody relies on that.

#### 14

uk: Чому LLM може впевнено назвати неіснуючу наукову статтю з правдоподібними авторами?
en: Why can an LLM confidently cite a non-existent paper with plausible authors?

- [ ] uk: Бо в її тренувальних даних були помилкові посилання саме на цю статтю
  en: Because its training data contained wrong references to exactly that paper
- [x] uk: Бо вона генерує ймовірне продовження, а не шукає факти в базі знань
  en: Because it generates a likely continuation rather than looking facts up
- [ ] uk: Бо context window переповнився і модель забула справжню назву статті
  en: Because the context window overflowed and the model forgot the real title
- [ ] uk: Бо високий `top_p` змушує модель обирати лише рідкісні токени
  en: Because a high `top_p` forces the model to pick only rare tokens

why.uk: Модель вчилася продукувати текст, схожий на тренувальний, і формат «автори, назва, рік» вона відтворює добре навіть без справжнього джерела. Вбудованої перевірки фактів немає.
why.en: The model learned to produce text that looks like its training data, and it reproduces the "authors, title, year" format well even with no real source. There is no built-in fact check.

#### 15

uk: Byte-level BPE tokenizer бачить вигадане слово «зоргліфонія», якого не було в навчальних даних. Що станеться?
en: A byte-level BPE tokenizer meets the made-up word "zorglifonia" that never appeared in its training data. What happens?

- [ ] uk: Слово замінюється спеціальним токеном `<unk>`, і його зміст втрачається
  en: The word is replaced by a special `<unk>` token and its content is lost
- [ ] uk: Tokenizer піднімає помилку, і текст треба спершу почистити від нових слів
  en: The tokenizer raises an error, and the text must first be cleaned of new words
- [ ] uk: Слово додається у словник як новий токен прямо під час виклику
  en: The word is added to the vocabulary as a new token during the call
- [x] uk: Слово ділиться на відомі підслова, а в крайньому разі — на окремі байти
  en: The word is split into known subwords, or in the worst case into single bytes

why.uk: Словник BPE містить усі байти, тож будь-який текст можна закодувати без `<unk>`. Ціна — рідкісні слова займають більше токенів.
why.en: A byte-level BPE vocabulary contains every byte, so any text can be encoded without `<unk>`. The price is that rare words take more tokens.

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

#### 7

uk: Сервер з однією GPU обслуговує 32 паралельні запити по 4K токенів. Коли запити стали по 32K, він тримає лише кілька одночасно. Що найімовірніше обмежує?
en: A single-GPU server handles 32 concurrent 4K-token requests. With 32K-token requests it holds only a few at once. What is most likely the limit?

- [x] uk: KV cache: памʼять на запит росте лінійно з довжиною послідовності
  en: The KV cache: memory per request grows linearly with sequence length
- [ ] uk: Ваги моделі: для довших запитів їх копіюють окремо в памʼять кожного запиту
  en: Model weights: longer requests each get their own separate copy of them in memory
- [ ] uk: Tokenizer: на довгих текстах він стає вузьким місцем на CPU
  en: The tokenizer: on long texts it becomes a CPU bottleneck
- [ ] uk: Softmax над словником, розмір якого росте разом із контекстом
  en: The softmax over the vocabulary, whose size grows with context

why.uk: Ваги спільні для всіх запитів, а KV cache зберігає keys і values кожного токена в кожному шарі для кожного запиту. У 8 разів довший контекст — у 8 разів більше памʼяті на запит, тож у GPU вміщується менше запитів.
why.en: Weights are shared by all requests, while the KV cache holds keys and values for every token in every layer of each request. An 8x longer context means 8x more memory per request, so fewer requests fit on the GPU.

#### 8

uk: Prompt подовжили з 8K до 16K токенів. Як зміниться обчислювальна вартість самого attention під час prefill?
en: A prompt grows from 8K to 16K tokens. How does the compute cost of attention itself change during prefill?

- [ ] uk: Подвоїться, бо attention, як і решта шарів, лінійний за кількістю токенів
  en: It doubles, because attention, like the other layers, is linear in token count
- [ ] uk: Не зміниться, бо attention обчислюється лише для останнього токена prompt
  en: It stays the same, because attention is computed only for the last prompt token
- [x] uk: Зросте приблизно вчетверо, бо кожен токен порівнюється з кожним
  en: It grows about fourfold, because every token is compared with every other
- [ ] uk: Зросте вдвічі, якщо FlashAttention, бо він робить обчислення лінійним
  en: It doubles with FlashAttention, because it makes the computation linear

why.uk: Матриця scores має розмір n×n, тож compute attention квадратичний за довжиною. FlashAttention зменшує памʼять і звернення до неї, але не кількість операцій.
why.en: The score matrix is n×n, so attention compute is quadratic in length. FlashAttention reduces memory and memory traffic, but not the number of operations.

#### 9

uk: Для extraction поставили `temperature=0`, але той самий запит через API зрідка дає трохи інші відповіді. Що з цього випливає?
en: Extraction runs with `temperature=0`, yet the same API request occasionally returns slightly different answers. What follows from this?

- [ ] uk: Провайдер ігнорує `temperature`, тож її треба передавати в system prompt
  en: The provider ignores `temperature`, so it must be passed in the system prompt
- [ ] uk: Модель навмисно змінює відповіді, щоб не повторюватися між різними сесіями
  en: The model varies its answers on purpose to avoid repeating itself across sessions
- [ ] uk: Це ознака помилки в коді клієнта: greedy decoding завжди детермінований
  en: It signals a client bug: greedy decoding is always deterministic
- [x] uk: Batching і floating-point на сервері дають шум; потрібні валідація й eval
  en: Server batching and floating-point add noise; you need validation and eval

why.uk: Порядок операцій із плаваючою комою залежить від того, з якими запитами ваш потрапив у batch, і близькі logits можуть помінятися місцями. Тому на бітову детермінованість не покладаються, а перевіряють результат schema-валідацією й eval.
why.en: The order of floating-point operations depends on which requests share your batch, so near-tied logits can swap. So you do not rely on bit-exact determinism; you check output with schema validation and eval.

#### 10

uk: Семантичний пошук на запит «клієнт не хоче скасовувати підписку» першим повертає «клієнт хоче скасувати підписку» з cosine 0,93. Як це пояснити й що робити?
en: Semantic search for "the customer does not want to cancel the subscription" returns "the customer wants to cancel the subscription" first, with cosine 0.93. How do you explain it and what do you do?

- [ ] uk: Cosine similarity порахована неправильно; треба перейти на евклідову відстань
  en: Cosine similarity was computed wrongly; switch to Euclidean distance
- [x] uk: Embeddings ловлять тему краще за заперечення; додати reranker і перевірити на eval
  en: Embeddings capture topic better than negation; add a reranker and check on eval
- [ ] uk: Модель embeddings зламана, бо високий cosine завжди означає однаковий зміст текстів
  en: The embedding model is broken, since a high cosine always means the same meaning of texts
- [ ] uk: Треба знизити поріг cosine до 0,5, щоб схожі тексти не потрапляли в топ
  en: Lower the cosine threshold to 0.5 so similar texts do not reach the top

why.uk: Bi-encoder стискає текст в один вектор, і майже однакові слова дають близькі вектори навіть із протилежним змістом. Cross-encoder reranker читає запит і документ разом і краще ловить такі нюанси; ефект підтверджують на eval.
why.en: A bi-encoder compresses text into one vector, and nearly identical wording gives close vectors even with opposite meaning. A cross-encoder reranker reads query and document together and catches such nuances better; confirm the effect on eval.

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

- uk: Написати design doc на 1–2 сторінки для ChatGPT-подібного застосунку: Mermaid-діаграма компонентів, схема таблиць розмов, потік SSE і стратегія для розмов, довших за context window; додати таблицю (запитів/хв, токенів/хв, $/місяць) для 10 000 DAU при 20 повідомленнях на день, 1 500 input і 300 output токенів і поточних цінах однієї названої моделі.
  en: Write a 1–2 page design doc for a ChatGPT-like app: a Mermaid component diagram, the conversation table schema, the SSE flow and a strategy for conversations longer than the context window; add a table (requests/min, tokens/min, $/month) for 10,000 DAU at 20 messages a day, 1,500 input and 300 output tokens, and the current prices of one named model.
- uk: Написати design doc enterprise RAG для двох джерел (wiki і Google Drive) з Mermaid sequence-діаграмою одного запиту від автентифікації через retrieval з ACL-фільтром до відповіді з джерелами і окремими розділами по пів сторінки: оновлення/видалення документів і eval якості.
  en: Write an enterprise RAG design doc for two sources (a wiki and Google Drive) with a Mermaid sequence diagram of one query from auth through ACL-filtered retrieval to an answer with sources, plus half-page sections on document update/deletion and quality evals.
- uk: Для сценарію «200 tenants, від 1k до 1M chunks кожен, GDPR-запити на видалення» написати ADR (context, options, decision, consequences) з таблицею порівняння спільного індексу з `tenant_id` і індексу на tenant за ізоляцією, вартістю, видаленням даних і квотами.
  en: For the scenario "200 tenants, 1k to 1M chunks each, GDPR deletion requests", write an ADR (context, options, decision, consequences) with a table comparing a shared index with `tenant_id` against an index per tenant on isolation, cost, data deletion and quotas.
- uk: Написати design doc AI gateway: Mermaid-діаграма, OpenAPI-фрагмент endpoint-а `/v1/chat`, таблиця «concern → рішення» для ключів, routing, quotas, fallback, логування, обліку вартості і стрімінгу та розділ «gateway впав» щонайменше з 3 сценаріями збою і реакцією клієнта.
  en: Write an AI gateway design doc: a Mermaid diagram, an OpenAPI snippet for a `/v1/chat` endpoint, a "concern → decision" table for keys, routing, quotas, fallback, logging, cost tracking and streaming, and a "gateway is down" section with at least 3 failure scenarios and how the client reacts.
- uk: На RQ або arq з Redis обробити 20 Markdown-сторінок документації FastAPI: воркер ріже їх на chunks і робить upsert у PostgreSQL `chunks` з unique `(document_id, chunk_index)`, з 3 retries з backoff і DLQ; скрипт робить `kill -9` воркеру посеред документа і перезапускає, а pytest перевіряє, що кількість chunks збігається з очікуваною і що завжди-падаючий job опинився в DLQ.
  en: With RQ or arq on Redis, process 20 FastAPI docs Markdown pages: the worker splits them into chunks and upserts into PostgreSQL `chunks` with a unique `(document_id, chunk_index)`, with 3 retries with backoff and a DLQ; a script runs `kill -9` on the worker mid-document and restarts it, and a pytest checks that the chunk count matches the expected one and that an always-failing job ends up in the DLQ.
- uk: Класифікувати 100 тікетів з `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (Hugging Face) за intent трьома способами (лише мала модель, лише велика, правило routing за довжиною/ключовими словами) через платний API (~$1) і записати таблицю (стратегія, accuracy, вартість $, частка запитів на велику модель).
  en: Classify 100 tickets from `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (Hugging Face) by intent in three ways (small model only, large only, a length/keyword routing rule) through a paid API (~$1), and record a table (strategy, accuracy, cost $, share of requests sent to the large model).
- uk: Для застосунку з Task 1 написати Python-скрипт або таблицю з колонками (фіча, запитів/день, input/output токенів, ціна, $/місяць) і для трьох оптимізацій (наприклад, prompt caching, менша модель для однієї фічі, обрізання історії) показати новий $/місяць і % економії.
  en: For the app from Task 1, write a Python script or spreadsheet with columns (feature, requests/day, input/output tokens, price, $/month), and for three optimisations (for example prompt caching, a smaller model for one feature, history truncation) show the new $/month and the % saved.

### Project

uk: Architecture review multi-tenant knowledge assistant над FastAPI docs Markdown (два tenants, `acme` і `tiny`, у кожного свої сторінки): (1) design doc англійською з вимогами, таблицею навантаження й вартості `feature | requests/day | input/output tokens | price | $/month` для заданої кількості tenants і трафіку, Mermaid-діаграмою компонентів і Mermaid-послідовністю запиту `/ask`; (2) ADR (context, options, decision, consequences) для vector store, multi-tenancy і model routing, кожен щонайменше з двома альтернативами; (3) робочий каркас, що підтверджує ці рішення: LLM gateway з quotas на tenant (requests і tokens на хвилину, денний бюджет), routing між малою і великою моделлю та fallback на retryable помилках; фоновий ingestion через чергу з retries, DLQ і без дублікатів chunks після падіння; ізоляція tenants у пошуку і статусі job; один trace від API через gateway до LLM і vector store; (4) розділ про обмеження, точки відмови і що зміниться при навантаженні в 10 разів більшому, з новими числами з таблиці в (1). (Платний API, ~$2; тести використовують scripted LLM.)
en: An architecture review of a multi-tenant knowledge assistant over the FastAPI docs Markdown (two tenants, `acme` and `tiny`, each with its own pages): (1) a design doc in English with requirements, a load and cost table `feature | requests/day | input/output tokens | price | $/month` for a stated number of tenants and traffic, a Mermaid component diagram and a Mermaid sequence of the `/ask` request; (2) ADRs (context, options, decision, consequences) for the vector store, multi-tenancy and model routing, each with at least two alternatives; (3) a working skeleton that backs those decisions: an LLM gateway with per-tenant quotas (requests and tokens per minute, a daily budget), routing between a small and a large model and fallback on retryable errors; background ingestion through a queue with retries, a DLQ and no duplicate chunks after a crash; tenant isolation in search and job status; and one trace from the API through the gateway to the LLM and the vector store; (4) a section on limitations, failure points and what changes at 10 times the load, with the new numbers from the table in (1). (Paid API, ~$2; tests use a scripted LLM.)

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

#### 7

uk: Чому ChatGPT-подібний застосунок стрімить відповідь через SSE, а не повертає її одним JSON наприкінці?
en: Why does a ChatGPT-like application stream the answer over SSE instead of returning one JSON at the end?

- [ ] uk: Стрімінг зменшує кількість токенів, за які платить застосунок
  en: Streaming reduces the number of tokens the application pays for
- [ ] uk: Без SSE провайдер обрізає відповіді, довші за кілька сотень токенів
  en: Without SSE the provider truncates answers longer than a few hundred tokens
- [x] uk: Користувач бачить перші токени за долі секунди, а не чекає всю генерацію
  en: The user sees the first tokens within a fraction of a second, not after generation
- [ ] uk: SSE дає двосторонній канал, тож клієнт може дописувати питання під час відповіді
  en: SSE gives a two-way channel, so the client can extend its question in the middle of the answer

why.uk: Генерація займає секунди, тож важить time to first token: стрімінг покращує відчутну latency, хоча загальний час і вартість ті самі. SSE — односторонній канал від сервера до клієнта.
why.en: Generation takes seconds, so time to first token matters: streaming improves perceived latency, though total time and cost stay the same. SSE is a one-way server-to-client channel.

#### 8

uk: Розмова в чат-застосунку дійшла до сотень повідомлень і скоро не вміститься в context window. Що зробити?
en: A chat conversation has reached hundreds of messages and will soon not fit the context window. What do you do?

- [ ] uk: Щоразу надсилати всю історію: модель із великим вікном сама розбереться
  en: Send the whole history every time: a large-window model will sort it out
- [x] uk: Тримати останні повідомлення повністю, а старіші стискати в summary
  en: Keep recent messages in full and compress older ones into a summary
- [ ] uk: Почати нову розмову без попередньої історії та попередити користувача
  en: Start a new conversation with no prior history and warn the user
- [ ] uk: Видаляти найдовші повідомлення, бо вони займають найбільше токенів
  en: Drop the longest messages, because they take the most tokens

why.uk: Sliding window з summary тримає контекст у межах вікна й бюджету, зберігаючи суть ранніх домовленостей. Повна історія дорожчає з кожним кроком, а видалення за довжиною викидає випадкові, можливо важливі, частини.
why.en: A sliding window with a summary keeps the context within the window and budget while preserving the gist of earlier agreements. The full history gets pricier with each turn, and dropping by length discards arbitrary, possibly important, parts.

#### 9

uk: Кожен запит містить однаковий system prompt на 6 000 токенів і змінне питання користувача. Як скористатися prompt caching у провайдера?
en: Every request has the same 6,000-token system prompt and a varying user question. How do you benefit from the provider's prompt caching?

- [x] uk: Тримати незмінну частину на початку prompt, а змінну — в кінці
  en: Static part first in the prompt, the varying part at the end
- [ ] uk: Ставити питання користувача на початок, щоб кеш знаходив його швидше
  en: Put the user question first, so the cache finds it faster
- [ ] uk: Додавати timestamp у system prompt, щоб кеш завжди був свіжим
  en: Add a timestamp to the system prompt, so the cache is always fresh
- [ ] uk: Кешувати готові відповіді моделі у Redis за текстом system prompt
  en: Cache the model's finished answers in Redis by the system prompt text

why.uk: Prompt caching повторно використовує обчислення для однакового префікса, тож змінні дані мають іти після статичних. Timestamp на початку ламає збіг префікса в кожному запиті.
why.en: Prompt caching reuses computation for an identical prefix, so varying data must come after static content. A timestamp at the start breaks the prefix match on every request.

#### 10

uk: Основний LLM-провайдер почав віддавати 503 і timeouts. Як має поводитися AI gateway?
en: The main LLM provider starts returning 503s and timeouts. How should the AI gateway behave?

- [ ] uk: Повторювати запит без обмежень, доки провайдер не відповість успішно
  en: Retry without limit until the provider answers successfully
- [ ] uk: Одразу повертати клієнту 500, бо fallback змінює якість відповідей
  en: Return 500 to the client at once, since fallback changes answer quality
- [ ] uk: Перемкнути всі tenants на найдешевшу доступну модель аж до кінця доби
  en: Switch every tenant to the cheapest available model until the end of the day
- [x] uk: Кілька retries з backoff, далі fallback на заздалегідь перевірену модель
  en: A few retries with backoff, then fallback to a model validated in advance

why.uk: Обмежені retries з backoff переживають короткі збої, а fallback на модель, яку перевірили на eval, зберігає сервіс під час довгих. Безмежні retries лише підсилюють навантаження на провайдера, що й так деградує.
why.en: Bounded retries with backoff survive short blips, and fallback to a model validated on eval keeps the service up during longer ones. Unbounded retries only add load to a provider that is already degraded.

#### 11

uk: Що варто записувати для кожного LLM-виклику в production, щоб розбирати скарги й рахунки?
en: What should be recorded for every LLM call in production to investigate complaints and bills?

- [ ] uk: Лише помилки, бо успішні виклики занадто дорого зберігати
  en: Only errors, because successful calls are too costly to store
- [x] uk: Trace id, tenant, модель, токени, latency, вартість і статус
  en: Trace id, tenant, model, tokens, latency, cost and status
- [ ] uk: Лише середню latency за хвилину, бо всі деталі є в консолі провайдера
  en: Only average latency per minute, since the provider has the details
- [ ] uk: Повний prompt і відповідь у відкритому вигляді без обмежень
  en: The full prompt and answer in plain text with no limits

why.uk: Ці поля дають змогу знайти конкретний запит, звʼязати його з tenant і фічею та порахувати вартість. Повні тексти містять дані клієнтів, тож їх зберігають лише з редагуванням PII, retention і контролем доступу.
why.en: These fields let you find a specific request, tie it to a tenant and feature, and compute cost. Full texts contain customer data, so they are stored only with PII redaction, retention limits and access control.

#### 12

uk: Користувач видалив документ із бази знань, але асистент і далі цитує його. Що пропущено в дизайні?
en: A user deleted a document from the knowledge base, but the assistant still quotes it. What is missing from the design?

- [ ] uk: Перезапуск LLM після видалення, бо модель запамʼятала документ
  en: Restarting the LLM after deletion, because the model memorised the document
- [ ] uk: Більший `top_k` у retrieval, щоб свіжі документи витісняли старі
  en: A larger `top_k` in retrieval, so fresh documents push out old ones
- [x] uk: Видалення chunks документа з vector store за його `document_id`
  en: Deleting the document's chunks from the vector store by its `document_id`
- [ ] uk: Нижча `temperature`, щоб модель не відтворювала старі цитати
  en: A lower `temperature`, so the model does not reproduce old quotes

why.uk: Модель не вчиться на ваших документах — цитати беруться з chunks у індексі. Кожен chunk має містити `document_id`, щоб видалення й оновлення доходили до vector store; інакше видалені дані продовжують витікати.
why.en: The model does not learn from your documents; quotes come from chunks in the index. Every chunk must carry a `document_id`, so deletions and updates reach the vector store; otherwise deleted data keeps leaking.

#### 13

uk: Щоночі треба згенерувати summary для 500 000 нових тікетів, результат потрібен до ранку. Який підхід доречний?
en: Every night 500,000 new tickets need a summary, and the result is needed by morning. Which approach fits?

- [x] uk: Batch API провайдера: асинхронно, дешевше і без тиску на online-ліміти
  en: The provider's Batch API: async, cheaper, sparing online rate limits
- [ ] uk: Ті самі синхронні виклики, що й у чаті, з максимальною паралельністю
  en: The same synchronous calls as the chat, with maximum parallelism
- [ ] uk: Стрімінг через SSE, щоб summary зʼявлялися швидше по одному
  en: Streaming over SSE, so summaries appear faster one by one
- [ ] uk: Найбільша модель із найменшою latency, щоб гарантовано встигнути за одну ніч
  en: The largest model with the lowest latency, so the whole job finishes in one night

why.uk: Batch API у великих провайдерів дешевші за синхронні виклики й обробляються протягом годин, що підходить для нічних задач. Масова синхронна паралельність зʼїдає rate limits, потрібні online-трафіку.
why.en: Major providers' Batch APIs cost less than synchronous calls and complete within hours, which suits nightly jobs. Massive synchronous parallelism eats the rate limits that online traffic needs.

#### 14

uk: У multi-tenant асистенті додають кеш відповідей на однакові питання. Що обовʼязково має входити в ключ кешу?
en: A multi-tenant assistant gets a cache for answers to identical questions. What must the cache key include?

- [ ] uk: Лише нормалізований текст питання, щоб кеш спрацьовував якомога частіше
  en: Only the normalised question text, so the cache hits as often as possible
- [ ] uk: Лише id користувача, бо однакові питання від різних людей рідкісні
  en: Only the user id, since identical questions from different people are rare
- [x] uk: Tenant, права доступу, модель і версію prompt разом із текстом питання
  en: Tenant, access rights, model and prompt version together with the question
- [ ] uk: Лише хеш відповіді, щоб однакові відповіді не зберігалися двічі
  en: Only the answer hash, so identical answers are not stored twice

why.uk: Відповідь залежить від документів, які бачить цей tenant і користувач, та від моделі й prompt. Ключ лише з тексту віддасть одному клієнту відповідь, побудовану на чужих даних.
why.en: An answer depends on the documents this tenant and user can see, and on the model and prompt. A key of the text alone serves one customer an answer built on another's data.

#### 15

uk: Оцінка: 2 000 активних користувачів на день, кожен робить 20 запитів по ~2 000 токенів (input + output). Скільки токенів за 30 днів?
en: Estimate: 2,000 daily active users, each makes 20 requests of ~2,000 tokens (input + output). How many tokens in 30 days?

- [ ] uk: ~80 млн токенів
  en: ~80 million tokens
- [ ] uk: ~240 млн токенів
  en: ~240 million tokens
- [x] uk: ~2,4 млрд токенів
  en: ~2.4 billion tokens
- [ ] uk: ~24 млрд токенів
  en: ~24 billion tokens

why.uk: 2 000 × 20 = 40 000 запитів на день, × 2 000 = 80 млн токенів на день, × 30 ≈ 2,4 млрд. 80 млн — це лише один день; далі множать на ціни input і output окремо.
why.en: 2,000 × 20 = 40,000 requests a day, × 2,000 = 80 million tokens a day, × 30 ≈ 2.4 billion. 80 million is just one day; next you multiply by input and output prices separately.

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

#### 5

uk: Провайдер обірвав стрім посеред відповіді, коли користувач уже бачив половину тексту. Gateway має fallback на іншу модель. Що робити?
en: The provider cut a stream mid-answer after the user had already seen half the text. The gateway has fallback to another model. What do you do?

- [ ] uk: Мовчки продовжити стрім із fallback-моделі рівно з того самого місця
  en: Silently continue the stream from the fallback model at the same point
- [ ] uk: Повторити запит до того самого провайдера й дописати решту без позначок
  en: Retry the same provider and append the rest without any marker
- [x] uk: Надіслати клієнту подію помилки й дати перегенерувати відповідь повністю
  en: Send the client an error event and let it regenerate the answer in full
- [ ] uk: Тримати весь стрім у буфері gateway, щоб fallback завжди був прозорий
  en: Buffer the whole stream in the gateway, so fallback is always transparent

why.uk: Прозорий fallback можливий лише до першого токена: інша модель не продовжить чужий текст узгоджено. Буферизація всього стріму вбиває time to first token, заради якого стрімінг і існує.
why.en: Transparent fallback is only possible before the first token: another model cannot continue someone else's text coherently. Buffering the whole stream kills the time to first token that streaming exists for.

#### 6

uk: Провайдер деградував, і навантаження на нього раптом зросло втричі. Retries налаштовані в SDK, у gateway і в сервісі-клієнті. Що відбувається і як виправити?
en: The provider degraded, and the load on it suddenly tripled. Retries are configured in the SDK, the gateway and the client service. What is happening and how do you fix it?

- [x] uk: Retries множаться між шарами; лишити один шар, retry budget і circuit breaker
  en: Retries multiply across layers; one retry layer, a budget, a circuit breaker
- [ ] uk: Замало retries: додати ще кілька спроб у кожному шарі, щоб запити проходили
  en: Too few retries: add more attempts at every layer so requests get through
- [ ] uk: Це DDoS-атака ззовні: увімкнути WAF на вході й заблокувати підозрілі IP-адреси
  en: It is an external DDoS attack: enable a WAF at the edge and block suspicious IP addresses
- [ ] uk: Збільшити timeouts у всіх шарах, тоді retries взагалі не знадобляться
  en: Increase timeouts at every layer, then retries will not be needed at all

why.uk: Три шари по три спроби дають до 27 викликів на один запит якраз тоді, коли провайдер найслабший. Retries лишають в одному місці, обмежують бюджетом, а circuit breaker тимчасово зупиняє виклики й вмикає fallback.
why.en: Three layers of three attempts give up to 27 calls per request exactly when the provider is weakest. Keep retries in one place, cap them with a budget, and let a circuit breaker pause calls and trigger fallback.

#### 7

uk: Код звертається до моделі через alias «latest», і одного дня якість extraction впала без жодного релізу. Як цього уникнути?
en: Code calls the model through a "latest" alias, and one day extraction quality dropped without any release. How do you prevent this?

- [ ] uk: Додати в prompt більше прикладів, щоб будь-яка нова версія поводилася так само
  en: Add more examples to the prompt, so any new version behaves the same
- [ ] uk: Завжди брати найновішу версію, бо вона в середньому найкраща на всіх задачах
  en: Always take the newest version, since it is on average best at every task
- [ ] uk: Перейти на self-hosted модель, бо API-провайдери змінюють моделі без жодного попередження
  en: Move to a self-hosted model, because API providers change models without warning
- [x] uk: Закріпити конкретну версію моделі, а перехід робити через eval і поступовий rollout
  en: Pin a specific model version, and switch only through eval and a gradual rollout

why.uk: Alias може тихо вказати на нову версію з іншою поведінкою. Закріплена версія робить зміну моделі явним релізом, який проходить eval set і canary перед повним переходом.
why.en: An alias can silently point to a new version with different behaviour. A pinned version turns a model change into an explicit release that passes the eval set and a canary before full rollout.

#### 8

uk: RAG-платформа переходить на нову embedding-модель, корпус — 40 млн chunks. Як мігрувати без простою та з можливістю відкату?
en: A RAG platform is moving to a new embedding model, with a corpus of 40 million chunks. How do you migrate with no downtime and a way back?

- [ ] uk: Видалити старий індекс уночі й переіндексувати корпус якнайшвидше
  en: Delete the old index overnight and reindex the corpus as fast as possible
- [x] uk: Будувати новий індекс паралельно, писати в обидва, перемкнути alias після eval
  en: Build a new index in parallel, write to both, switch an alias after eval
- [ ] uk: Перераховувати vectors поступово, лише при наступному оновленні кожного документа
  en: Recompute vectors gradually, only when each document is next updated
- [ ] uk: Конвертувати старі vectors у новий простір лінійним перетворенням
  en: Convert old vectors into the new space with a linear transform

why.uk: Старі й нові vectors не порівнюються, тож потрібен повний новий індекс. Паралельна побудова з dual-write і перемиканням alias дає zero downtime, перевірку на eval і миттєвий відкат на старий індекс.
why.en: Old and new vectors are not comparable, so you need a full new index. Building it in parallel with dual-write and an alias switch gives zero downtime, an eval check and an instant rollback to the old index.

#### 9

uk: Для дебагу команда хоче логувати повні prompts і відповіді, але в них є персональні дані клієнтів. Яке рішення збалансоване?
en: For debugging the team wants to log full prompts and answers, but they contain customers' personal data. Which decision is balanced?

- [ ] uk: Логувати все повністю без обмежень, бо без цього якість не налагодити
  en: Log everything in full with no limits, since quality cannot be debugged otherwise
- [ ] uk: Нічого не логувати, бо будь-який текст запиту — ризик витоку даних
  en: Log nothing, since any request text is a data leak risk
- [x] uk: Метадані завжди; тексти — з редагуванням PII, коротким retention і RBAC
  en: Metadata always; texts with PII redaction, short retention and role-based access
- [ ] uk: Логувати повні тексти, але лише для tenants, які не скаржилися на якість
  en: Log full texts, but only for tenants that have not complained about quality

why.uk: Метадані потрібні завжди для trace і вартості, а тексти корисні для дебагу, але є персональними даними. Редагування PII, обмежений retention і контроль доступу зменшують ризик, не втрачаючи можливості розбирати інциденти.
why.en: Metadata is always needed for traces and cost, while texts help debugging but are personal data. PII redaction, limited retention and access control cut the risk without losing the ability to investigate incidents.

#### 10

uk: Внутрішній асистент має ~2 000 запитів на день із піками в робочі години. Пропонують перейти з API на self-hosted модель на власних GPU, щоб заощадити. Що відповісти?
en: An internal assistant gets ~2,000 requests a day with peaks in working hours. It is proposed to move from an API to a self-hosted model on owned GPUs to save money. What do you answer?

- [ ] uk: Переходити: без плати за токени вартість перестане зростати разом із трафіком
  en: Switch: with no per-token fee, the cost stops growing along with traffic
- [x] uk: Навряд: GPU коштують і в простої; окупаються за високого сталого завантаження
  en: Unlikely: GPUs cost money when idle and pay off only at high steady load
- [ ] uk: Переходити, бо self-hosted модель за визначенням завжди швидша за будь-яке API
  en: Switch, because a self-hosted model is by definition faster than any API
- [ ] uk: Навряд: self-hosted моделі не підтримують стрімінг і function calling
  en: Unlikely: self-hosted models do not support streaming and function calling

why.uk: За малого й нерівномірного трафіку GPU більшість часу простоює, а до вартості додаються інженери й операційна робота. Self-hosting виправдовують високе стале завантаження, вимоги до даних або потреба у власній моделі.
why.en: With low, uneven traffic the GPUs sit idle most of the time, and engineers and operations add to the cost. Self-hosting is justified by high steady utilisation, data requirements or the need for a custom model.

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

- uk: Розвʼязати по 2 задачі з NeetCode 150 на патерни two pointers, sliding window, hashing і prefix sums (8 задач), кожну в окремому файлі з docstring складності за часом і памʼяттю; кожен розвʼязок прийнято на LeetCode.
  en: Solve 2 NeetCode 150 problems for each of two pointers, sliding window, hashing and prefix sums (8 problems), each in its own file with a time and memory complexity docstring; each solution accepted on LeetCode.
- uk: Розвʼязати по 2 задачі з NeetCode 150 на патерни stack, binary search і linked list (6 задач), кожну в окремому файлі з docstring складності за часом і памʼяттю; кожен розвʼязок прийнято на LeetCode.
  en: Solve 2 NeetCode 150 problems for each of stack, binary search and linked list (6 problems), each in its own file with a time and memory complexity docstring; each solution accepted on LeetCode.
- uk: Розвʼязати по 2 задачі з NeetCode 150 на патерни trees, heap/priority queue і backtracking (6 задач), кожну в окремому файлі з docstring складності за часом і памʼяттю; кожен розвʼязок прийнято на LeetCode.
  en: Solve 2 NeetCode 150 problems for each of trees, heap/priority queue and backtracking (6 problems), each in its own file with a time and memory complexity docstring; each solution accepted on LeetCode.
- uk: Розвʼязати по 2 задачі з NeetCode 150 на патерни graphs (BFS/DFS), intervals і 1-D dynamic programming (6 задач), кожну в окремому файлі з docstring складності за часом і памʼяттю; кожен розвʼязок прийнято на LeetCode.
  en: Solve 2 NeetCode 150 problems for each of graphs (BFS/DFS), intervals and 1-D dynamic programming (6 problems), each in its own file with a time and memory complexity docstring; each solution accepted on LeetCode.
- uk: Згенерувати `np.random.rand(100_000, 384)` і запит, порахувати cosine scores на NumPy, взяти top-10 через `sorted` і через `heapq.nlargest`, перевірити, що результати однакові, і вивести час `timeit` для k = 10 і k = 1000 з одним реченням про O(n log n) проти O(n log k).
  en: Generate `np.random.rand(100_000, 384)` and a query, compute cosine scores in NumPy, take the top 10 with `sorted` and with `heapq.nlargest`, assert that the results match, and print `timeit` times for k = 10 and k = 1000 with one sentence on O(n log n) versus O(n log k).
- uk: Реалізувати LRU cache з `get`/`put` за O(1) на `OrderedDict` і окремо на `dict` з двозвʼязним списком; покрити тестами витіснення та оновлення наявного ключа.
  en: Implement an LRU cache with O(1) `get`/`put` on `OrderedDict` and separately on a `dict` with a doubly linked list; cover eviction and updating an existing key with tests.
- uk: Реалізувати `allow() -> bool` для «N запитів за W секунд» як sliding window log на `deque` і як token bucket з інжектованим `clock`; pytest з fake clock перевіряє: N пропущено, N+1-й відхилено, після W секунд знову пропущено, а bucket поповнюється з правильною швидкістю.
  en: Implement `allow() -> bool` for "N requests per W seconds" as a sliding window log on a `deque` and as a token bucket with an injected `clock`; a pytest with a fake clock checks that N are allowed, the N+1th is rejected, requests are allowed again after W seconds, and the bucket refills at the right rate.
- uk: Написати генератор `chunks(file, n_tokens, overlap)` (токен = слово через `split()`), що читає файл рядками; згенерувати скриптом 1 GB текстовий файл і вивести peak памʼяті з `tracemalloc` для файлів 10 MB і 1 GB — вони мають відрізнятися менш ніж у 2 рази.
  en: Write a generator `chunks(file, n_tokens, overlap)` (token = a word from `split()`) that reads the file line by line; generate a 1 GB text file with a script and print the `tracemalloc` peak memory for a 10 MB and a 1 GB file, which must differ by less than 2×.
- uk: Тричі взяти випадкову нерозвʼязану задачу Medium з NeetCode 150, розвʼязати за 45 хвилин, коментуючи вголос англійською, і записати в `retro.md`: посилання, час до першого робочого рішення, пропущені edge cases, де застрягли.
  en: Three times, take a random unsolved Medium from NeetCode 150, solve it in 45 minutes narrating aloud in English, and record in `retro.md`: the link, time to the first working solution, missed edge cases, and where you got stuck.

### Project

uk: Репозиторій для підготовки до live coding: (1) щонайменше 60 розвʼязаних задач, згрупованих за патернами скілу (26 задач із Task 1–4 зараховуються), кожна з pytest-тестами на крайові випадки (порожній вхід, один елемент, дублікати, великі дані) і нотаткою про складність за часом і памʼяттю; (2) модуль AI-flavoured задач: cosine top-k, LRU cache, rate limiter і streaming chunker із Task 5–8 плюс новий токенізатор за найдовшим збігом зі словником, з тестами і таблицею бенчмарку `timeit` `problem | n | time_ms` у README; (3) README з шаблоном відповіді на раунді (уточнення, приклади, brute force, оптимізація, тести) і таблицею `pattern | signals | example problem` для кожного патерну; (4) 5 mock-сесій по 45 хвилин на нових Medium з NeetCode 150, записаних у `retro.md`, як у Task 9: посилання, час до першого робочого рішення, пропущені крайові випадки і що змінено в підготовці.
en: A live coding preparation repository: (1) at least 60 solved problems grouped by the skill's patterns (the 26 from Tasks 1–4 count), each with pytest tests for edge cases (empty input, one element, duplicates, large data) and a time and memory complexity note; (2) a module of AI-flavoured problems: cosine top-k, the LRU cache, the rate limiter and the streaming chunker from Tasks 5–8 plus a new longest-match vocabulary tokenizer, with tests and a `timeit` benchmark table `problem | n | time_ms` in the README; (3) a README with an answer template for the round (clarify, examples, brute force, optimise, test) and a table `pattern | signals | example problem` for every pattern; (4) 5 timed 45-minute mock sessions on unseen NeetCode 150 Mediums, recorded in `retro.md` as in Task 9: the link, time to the first working solution, missed edge cases and what changed in the preparation.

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

- [ ] uk: Два вкладені цикли: для кожного елемента шукати вправо, поки не знайдеться більший, з раннім виходом із внутрішнього циклу
  en: Two nested loops: for each element scan to the right until a greater one is found, breaking out of the inner loop early
- [ ] uk: Відсортувати масив і для кожного елемента взяти наступний за ним у відсортованому порядку через бінарний пошук
  en: Sort the array and for each element take the one after it in sorted order, found with a binary search
- [x] uk: Monotonic stack: іти за індексами, а коли поточний елемент більший за вершину стеку, знімати її і записувати відповідь
  en: A monotonic stack: walk the indices, and when the current element is greater than the top, pop it and record the answer
- [ ] uk: Побудувати `heapq` з усіх елементів і по черзі діставати мінімум для кожної позиції, поки не знайдеться більший
  en: Build a `heapq` of all elements and pop the minimum for each position in turn until a greater one comes out

why.uk: Кожен індекс заходить у стек і виходить із нього щонайбільше раз, тож загалом O(n). Вкладені цикли дають O(n²) у гіршому випадку, а сортування губить позиції елементів.
why.en: Each index is pushed and popped at most once, so the total is O(n). Nested loops are O(n²) in the worst case, and sorting loses the element positions.

#### 8

uk: Масив відсортований за зростанням. Треба знайти пару з сумою `target`, використавши O(1) додаткової памʼяті. Який підхід?
en: An array is sorted in ascending order. Find a pair summing to `target` using O(1) extra memory. Which approach?

- [ ] uk: `set` уже побачених чисел і перевірка `target - x` для кожного елемента
  en: A `set` of seen numbers, checking `target - x` for each element
- [ ] uk: Два вкладені цикли по всіх парах, бо інакше не перевірити всі комбінації
  en: Two nested loops over all pairs, since otherwise not every combination is checked
- [x] uk: Два вказівники з кінців: сума замала — зсунути лівий, завелика — правий
  en: Two pointers from both ends: sum too small, move left; too big, move right
- [ ] uk: Для кожного елемента `bisect` шукає пару, бо це O(1) на запит
  en: For each element `bisect` finds its partner, since that is O(1) per lookup

why.uk: Відсортованість дає змогу на кожному кроці відкидати один кінець: O(n) часу й O(1) памʼяті. `set` теж дає O(n), але з O(n) памʼяті, а `bisect` — O(log n) на запит, тобто O(n log n) загалом.
why.en: Sorting lets you discard one end at each step: O(n) time and O(1) memory. A `set` also gives O(n) but with O(n) memory, and `bisect` is O(log n) per lookup, O(n log n) in total.

#### 9

uk: Масив з 10⁵ чисел і 10⁵ запитів «сума на відрізку `[l, r]`». Як відповідати на кожен запит за O(1)?
en: An array of 10⁵ numbers and 10⁵ queries "sum over `[l, r]`". How do you answer each query in O(1)?

- [x] uk: Порахувати prefix sums один раз і брати `pre[r + 1] - pre[l]`
  en: Build prefix sums once and return `pre[r + 1] - pre[l]`
- [ ] uk: Викликати `sum(a[l:r + 1])`, бо зріз і `sum` реалізовані на C
  en: Call `sum(a[l:r + 1])`, since slicing and `sum` are implemented in C
- [ ] uk: Відсортувати масив, щоб відрізки з однаковими числами йшли поруч
  en: Sort the array so that ranges of equal numbers sit next to each other
- [ ] uk: Кешувати результати в `dict` за ключем `(l, r)` для повторних запитів
  en: Cache results in a `dict` keyed by `(l, r)` for repeated queries

why.uk: `pre[i]` — сума перших `i` елементів, тож побудова коштує O(n), а запит — O(1). Зріз із `sum` лишається O(r − l) на запит, тобто до 10¹⁰ операцій загалом, хоч і на C.
why.en: `pre[i]` is the sum of the first `i` elements, so building costs O(n) and a query O(1). A slice with `sum` is still O(r − l) per query, up to 10¹⁰ operations in total, C or not.

#### 10

uk: `grid = [[0] * 3] * 3`, потім `grid[0][0] = 1`. Що буде в `grid`?
en: `grid = [[0] * 3] * 3`, then `grid[0][0] = 1`. What is in `grid`?

- [ ] `[[1, 0, 0], [0, 0, 0], [0, 0, 0]]`
- [ ] `[[1, 1, 1], [0, 0, 0], [0, 0, 0]]`
- [ ] uk: `TypeError`, бо список не можна множити на число
  en: `TypeError`, because a list cannot be multiplied by a number
- [x] `[[1, 0, 0], [1, 0, 0], [1, 0, 0]]`

why.uk: Зовнішнє `* 3` копіює посилання на той самий внутрішній список, тож усі три рядки — один обʼєкт. Сітку для BFS чи DP створюють так: `[[0] * 3 for _ in range(3)]`.
why.en: The outer `* 3` copies references to the same inner list, so all three rows are one object. Build a grid for BFS or DP as `[[0] * 3 for _ in range(3)]`.

#### 11

uk: `h = [5, 1, 8, 3]`, далі `heapq.heapify(h)` і `heapq.heappop(h)`. Що поверне `heappop`?
en: `h = [5, 1, 8, 3]`, then `heapq.heapify(h)` and `heapq.heappop(h)`. What does `heappop` return?

- [ ] `8`
- [x] `1`
- [ ] `5`
- [ ] `3`

why.uk: `heapq` — це min-heap, тож `heappop` повертає найменший елемент. Для max-heap кладуть `-x` або кортежі `(-score, item)`.
why.en: `heapq` is a min-heap, so `heappop` returns the smallest element. For a max-heap, push `-x` or tuples like `(-score, item)`.

#### 12

uk: Треба обʼєднати інтервали, що перетинаються, наприклад `[[1, 3], [8, 10], [2, 6]]`. З чого почати?
en: You need to merge overlapping intervals, for example `[[1, 3], [8, 10], [2, 6]]`. Where do you start?

- [ ] uk: Порівняти кожен інтервал з кожним і обʼєднувати, поки є зміни
  en: Compare every interval with every other and merge while anything changes
- [x] uk: Відсортувати за початком і обʼєднувати за один прохід
  en: Sort by start and merge in a single pass
- [ ] uk: Відсортувати за довжиною, щоб довгі інтервали поглинали короткі
  en: Sort by length so that long intervals absorb the short ones
- [ ] uk: Покласти всі кінці в `set` і зібрати інтервали з неперервних чисел
  en: Put all endpoints into a `set` and rebuild intervals from consecutive numbers

why.uk: Після сортування за початком інтервал, що перетинається з поточним, завжди йде одразу за ним: якщо `start <= last_end`, кінець розширюють до `max`. Разом O(n log n), а тут результат — `[[1, 6], [8, 10]]`.
why.en: After sorting by start, an interval overlapping the current one always comes right after it: if `start <= last_end`, extend the end with `max`. Total O(n log n), and here the result is `[[1, 6], [8, 10]]`.

#### 13

uk: Як перевірити, чи є цикл в однозвʼязному списку, за O(n) часу й O(1) памʼяті?
en: How do you check whether a singly linked list has a cycle in O(n) time and O(1) memory?

- [ ] uk: Зберігати відвідані вузли в `set` і зупинитися на першому повторі
  en: Store visited nodes in a `set` and stop at the first repeat
- [ ] uk: Пройти n кроків: якщо `None` не трапився, цикл є
  en: Walk n steps: if `None` has not appeared, there is a cycle
- [ ] uk: Порівнювати значення кожного вузла зі значенням голови; повтор означає цикл
  en: Compare each node's value with the head's value; a repeat means a cycle
- [x] uk: Повільний вказівник на 1 крок, швидкий на 2; зустрілися — цикл є
  en: Slow pointer by 1 step, fast by 2; if they meet, there is a cycle

why.uk: Без циклу швидкий вказівник дійде до `None`, а з циклом наздожене повільного всередині нього (алгоритм Флойда). `set` теж працює, але бере O(n) памʼяті, а значення вузлів можуть повторюватися й без циклу.
why.en: Without a cycle the fast pointer reaches `None`; with one it catches up with the slow pointer inside the cycle (Floyd's algorithm). A `set` also works but takes O(n) memory, and node values can repeat without any cycle.

#### 14

uk: Backtracking генерує всі підмножини з n різних елементів. Скільки їх і для якого n це ще реально на співбесіді?
en: Backtracking generates all subsets of n distinct elements. How many are there, and for what n is it still feasible in an interview?

- [x] uk: 2ⁿ підмножин; n ≈ 20 дає ~10⁶ і ще працює, n = 40 — вже ні
  en: 2ⁿ subsets; n ≈ 20 gives ~10⁶ and still works, n = 40 does not
- [ ] uk: n! підмножин, як і перестановок, тож навіть n = 12 — уже забагато
  en: n! subsets, as with permutations, so even n = 12 is already far too many
- [ ] uk: n² підмножин, бо обирають кожну пару елементів, тож n до 10⁴ підходить
  en: n² subsets, because every pair of elements is chosen, so n up to 10⁴ is fine
- [ ] uk: n·log n підмножин, якщо спершу відсортувати елементи
  en: n·log n subsets, if the elements are sorted first

why.uk: Кожен елемент або входить, або ні, тож варіантів 2ⁿ, а з копіюванням кожного — O(n·2ⁿ). n! — це кількість перестановок. Обмеження n ≤ 20 в умові часто підказує саме перебір підмножин.
why.en: Each element is either in or out, so there are 2ⁿ options, O(n·2ⁿ) with copying each one. n! is the number of permutations. A constraint like n ≤ 20 often hints at exactly this subset enumeration.

#### 15

uk: Що поверне `Counter("banana").most_common(2)`?
en: What does `Counter("banana").most_common(2)` return?

- [ ] `{'a': 3, 'n': 2}`
- [ ] `[('b', 1), ('a', 3)]`
- [x] `[('a', 3), ('n', 2)]`
- [ ] `['a', 'n']`

why.uk: `most_common(k)` повертає список пар `(елемент, кількість)` від найчастішого. Це заміна ручного `dict` з лічильниками і `sorted` за значенням, а для заданого k вона всередині використовує `heapq.nlargest`.
why.en: `most_common(k)` returns a list of `(element, count)` pairs, most frequent first. It replaces a hand-rolled `dict` of counts plus `sorted` by value, and for a given k it uses `heapq.nlargest` under the hood.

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

#### 5

uk: Кроки ingestion-пайплайна мають залежності, і їх упорядковують алгоритмом Кана (черга вершин з нульовим in-degree). Черга спорожніла, а оброблено лише 7 з 10 кроків. Що це означає?
en: Ingestion pipeline steps have dependencies and are ordered with Kahn's algorithm (a queue of zero in-degree nodes). The queue is empty, but only 7 of 10 steps were output. What does that mean?

- [x] uk: Є цикл: решта 3 кроки ніколи не отримають in-degree 0
  en: There is a cycle: the other 3 steps never reach in-degree 0
- [ ] uk: Ці 3 кроки незалежні, тож їх можна виконати в будь-якому порядку наприкінці
  en: Those 3 steps are independent, so they can run in any order at the very end
- [ ] uk: Алгоритм Кана губить вершини при паралельних ребрах, треба перейти на DFS
  en: Kahn's algorithm loses nodes when there are parallel edges; switch to DFS
- [ ] uk: Граф незвʼязний, і для кожної компоненти треба запускати алгоритм окремо
  en: The graph is disconnected, and the algorithm must be run per component

why.uk: Вершина потрапляє в чергу лише тоді, коли всі її залежності вже оброблено, а в циклі кожна чекає на іншу. Тому перевірка `len(order) < n` — стандартний спосіб виявити цикл і показати, які кроки в ньому застрягли.
why.en: A node enters the queue only after all its dependencies are processed, and in a cycle each waits on another. So `len(order) < n` is the standard cycle check, and it shows which steps are stuck.

#### 6

uk: Ребра графа надходять потоком (10⁶ штук), і після кожного треба знати кількість компонент звʼязності. Що обрати?
en: Graph edges arrive as a stream (10⁶ of them), and after each one you need the number of connected components. What do you choose?

- [ ] uk: Після кожного ребра запускати BFS по всьому графу й рахувати компоненти
  en: Run BFS over the whole graph after each edge and count the components
- [ ] uk: Тримати для кожної вершини `set` сусідів і порівнювати ці множини
  en: Keep a `set` of neighbours per vertex and compare those sets
- [x] uk: Union-find з path compression, union by rank і лічильником компонент
  en: Union-find with path compression and union by rank, plus a counter
- [ ] uk: Topological sort після кожного ребра, бо він групує вершини за компонентами
  en: Topological sort after each edge, since it groups vertices by component

why.uk: Кожен `union` чи `find` коштує майже O(1) амортизовано (обернена функція Аккермана), а лічильник зменшується лише тоді, коли ребро зʼєднує різні корені. BFS після кожного ребра дає O(E·(V+E)), а без цих оптимізацій дерево може виродитися в ланцюжок з O(n) на `find`.
why.en: Each `union` or `find` costs nearly O(1) amortised (the inverse Ackermann function), and the counter drops only when an edge joins two different roots. BFS after each edge gives O(E·(V+E)), and without these optimisations the tree can degenerate into a chain with O(n) per `find`.

#### 7

uk: Рекурсивний DFS рахує острови на сітці 1000×1000, і тест із суцільною сушею падає з `RecursionError`. Що робити?
en: A recursive DFS counts islands on a 1000×1000 grid, and a test with solid land fails with `RecursionError`. What do you do?

- [ ] uk: Додати `@lru_cache` на функцію DFS, щоб зменшити глибину викликів
  en: Add `@lru_cache` to the DFS function to reduce the call depth
- [x] uk: Переписати DFS на явний стек або на BFS з `deque`
  en: Rewrite the DFS with an explicit stack or as BFS with a `deque`
- [ ] uk: Підняти `sys.setrecursionlimit(10**7)`, і це надійно розвʼязує проблему
  en: Raise `sys.setrecursionlimit(10**7)`, which reliably fixes it
- [ ] uk: Обходити сітку по діагоналях, щоб глибина рекурсії не перевищувала 1000
  en: Traverse the grid by diagonals so the recursion depth stays under 1000

why.uk: Глибина рекурсії може сягнути 10⁶, а типовий ліміт CPython — 1000. Підняття ліміту лише ховає проблему: кожен фрейм коштує памʼяті, а поведінка залежить від версії й платформи аж до падіння процесу. Явний стек має ту саму складність O(rows·cols).
why.en: The recursion depth can reach 10⁶, while CPython's default limit is 1000. Raising the limit only hides the problem: every frame costs memory, and the behaviour depends on the version and platform, up to a crashed process. An explicit stack has the same O(rows·cols) complexity.

#### 8

uk: Для одного query-вектора треба знайти top-10 за cosine similarity серед 10⁶ нормалізованих embeddings у NumPy-матриці `M`. Який варіант найкращий без ANN-індексу?
en: For one query vector `q` you need the top 10 by cosine similarity among 10⁶ normalised embeddings in a NumPy matrix `M`. Which option is best without an ANN index?

- [ ] uk: Цикл Python по рядках з `np.dot` і `heapq.nlargest`, бо O(n log k) менше за O(n log n)
  en: A Python loop over rows with `np.dot` and `heapq.nlargest`, since O(n log k) beats O(n log n)
- [ ] uk: `np.argsort` по всіх scores і зріз останніх 10, бо сортування працює на C
  en: `np.argsort` over all scores and slice the last 10, since the sorting runs in C
- [ ] uk: Перетворити матрицю на `list` і відсортувати через `sorted` з `key`
  en: Convert the matrix to a `list` and sort it with `sorted` and a `key`
- [x] uk: `M @ q` одним викликом, `np.argpartition` для 10 кращих, потім сортувати лише їх
  en: `M @ q` in one call, `np.argpartition` for the top 10, then sort only those

why.uk: Матричне множення векторизоване, а `argpartition` знаходить k кращих за O(n) у середньому, тож лишається відсортувати 10 елементів. Цикл Python на мільйон ітерацій повільніший на порядки, хоч асимптотика й краща, ніж у повного сортування; для багатьох запитів беруть ANN-індекс.
why.en: The matrix product is vectorised, and `argpartition` finds the top k in O(n) on average, leaving only 10 elements to sort. A Python loop over a million rows is orders of magnitude slower, even though its asymptotics beat a full sort; for many queries you use an ANN index.

#### 9

uk: 0/1 knapsack стискають до одновимірного `dp` розміру `W + 1`. Чому внутрішній цикл іде `for w in range(W, wt - 1, -1)`, а не за зростанням?
en: A 0/1 knapsack is compressed to a one-dimensional `dp` of size `W + 1`. Why does the inner loop run `for w in range(W, wt - 1, -1)` rather than ascending?

- [ ] uk: Спадний порядок швидший, бо Python оптимізує цикли з відʼємним кроком
  en: The descending order is faster, because Python optimises loops with a negative step
- [x] uk: За зростанням предмет потрапив би в `dp[w - wt]` і брався б кілька разів
  en: Ascending, the item would already be in `dp[w - wt]` and get reused
- [ ] uk: За зростанням індекс `w - wt` став би відʼємним і вийшов би за межі масиву
  en: Ascending, the index `w - wt` would turn negative and go out of bounds
- [ ] uk: Порядок не важливий: це лише питання стилю, а результат буде однаковий
  en: The order does not matter: it is only a style choice, and the final result is identical

why.uk: Спадний обхід читає `dp[w - wt]` ще з попереднього рядка (без поточного предмета), що й дає 0/1. Обхід за зростанням — це саме unbounded knapsack, де кожен предмет можна брати скільки завгодно разів. Памʼять падає з O(n·W) до O(W).
why.en: Descending reads `dp[w - wt]` from the previous row (without the current item), which is what makes it 0/1. Ascending is exactly the unbounded knapsack, where each item can be taken any number of times. Memory drops from O(n·W) to O(W).

#### 10

uk: Треба порахувати кількість неперервних підмасивів із сумою рівно `k`, і масив містить відʼємні числа. Який підхід коректний за O(n)?
en: Count the contiguous subarrays with sum exactly `k`, where the array contains negative numbers. Which approach is correct in O(n)?

- [ ] uk: Sliding window: розширювати праворуч, а коли сума більша за `k`, звужувати зліва
  en: A sliding window: grow to the right and shrink from the left when the sum exceeds `k`
- [ ] uk: Відсортувати масив і застосувати two pointers, як у задачі про пару з сумою
  en: Sort the array and apply two pointers, as in the pair-sum problem
- [ ] uk: Binary search по довжині підмасиву, бо сума монотонно зростає з довжиною
  en: Binary search on the subarray length, since the sum grows with the length
- [x] uk: Prefix sums і `Counter`: для кожного префікса додавати `count[prefix - k]`
  en: Prefix sums and a `Counter`: for each prefix add `count[prefix - k]`

why.uk: З відʼємними числами сума вікна не монотонна, тож звуження зліва може пропустити відповіді. Підмасив `(i, j]` має суму `k`, коли `pre[j] - pre[i] == k`, тому лічильник префіксів (з `count[0] = 1`) дає O(n) часу й памʼяті, а сортування руйнує неперервність.
why.en: With negative numbers the window sum is not monotonic, so shrinking from the left can miss answers. A subarray `(i, j]` sums to `k` when `pre[j] - pre[i] == k`, so a counter of prefixes (with `count[0] = 1`) gives O(n) time and memory, while sorting destroys contiguity.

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
- uk: Для двох завершених L3-проєктів цього трекера написати pitch (~250 слів) і план deep-dive на 15 хвилин (діаграма, 3 trade-offs, eval-метрики, що зробили б інакше), записати pitch на диктофон і перевірити, що він ≤ 2:00.
  en: For two finished L3 projects from this tracker, write a pitch (~250 words) and a 15-minute deep-dive outline (diagram, 3 trade-offs, eval metrics, what you would do differently), record the pitch and check that it is ≤ 2:00.
- uk: Провести 3 mock-сесії по 45 хвилин на теми «RAG по документах компанії», «support-агент», «LLM gateway» і заповнити таблицю оцінок 1–5 за пунктами: вимоги, baseline, eval, вартість, збої, rollout.
  en: Run 3 timed 45-minute mocks on "RAG over company documents", "a support agent" and "an LLM gateway", and fill a 1–5 score table for requirements, baseline, eval, cost, failure modes and rollout.
- uk: До старту записати бриф take-home (наприклад, «FastAPI-сервіс, що відповідає на питання по 20 сторінках документації FastAPI з цитатами») з 3–5 acceptance criteria, виконати за 4 години і здати README з trade-offs і обмеженнями, тести та запуск однією командою (`docker compose up` або `make run`).
  en: Before starting, write a take-home brief (for example "a FastAPI service that answers questions over 20 FastAPI docs pages with citations") with 3–5 acceptance criteria, do it in 4 hours, and deliver a README with trade-offs and limitations, tests and a one-command run (`docker compose up` or `make run`).
- uk: Записати 30-хвилинне відео: відповіді на 8 питань з основ LLM (KV cache, temperature, tokenization тощо) і 5-хвилинний розбір проєкту; переглянути й заповнити таблицю (питання, тривалість, проблема: нечітко/задовго/помилка, краща відповідь у 2 реченнях).
  en: Record a 30-minute video: answers to 8 LLM-fundamentals questions (KV cache, temperature, tokenization, etc.) and a 5-minute project walkthrough; watch it and fill a table (question, duration, issue: unclear/too long/wrong, a better answer in 2 sentences).
- uk: Скласти список з 10 питань до роботодавця (eval, як міряють якість у production, доступ до даних, бюджет на inference) і таблицю для порівняння офферів.
  en: Compile 10 questions for the employer (eval, how quality is measured in production, data access, inference budget) and a table for comparing offers.

### Project

uk: Interview kit у репозиторії чи документі: (1) 6+ STAR-історій з цифрами та вашою роллю і pitch переходу з Ruby в AI на 1 хвилину; (2) deep-dive для кожного завершеного L3- або портфоліо-проєкту з цього трекера (щонайменше 2) з діаграмою, 3 trade-offs і цифрами eval, latency та вартості; (3) нотатки AI system design для 5 класичних задач (RAG над документами компанії, support agent, LLM gateway, витяг даних з документів, рекомендації з LLM), кожна з тими самими розділами: вимоги й метрики успіху, baseline, дані, вибір retrieval і моделі, eval, latency і вартість, failure modes, rollout; (4) банк із 50+ питань з основ LLM, RAG, eval і агентів з відповідями у 2–3 речення; (5) щонайменше 3 mock-інтервʼю з колегами, кожне оцінене інтервʼюером у таблиці 1–5 із Task 3 з письмовим feedback, і середня оцінка останнього mock вища, ніж першого.
en: An interview kit in a repository or document: (1) 6+ STAR stories with numbers and your own role, and a 1-minute pitch of the move from Ruby to AI; (2) a deep-dive for each finished L3 or portfolio project from this tracker (at least 2) with a diagram, 3 trade-offs and eval, latency and cost numbers; (3) AI system design notes for 5 classic prompts (RAG over company documents, a support agent, an LLM gateway, document data extraction, recommendations with LLMs), each with the same sections: requirements and success metrics, baseline, data, retrieval and model choice, eval, latency and cost, failure modes, rollout; (4) a bank of 50+ questions on LLM fundamentals, RAG, eval and agents with 2–3-sentence answers; (5) at least 3 mock interviews with peers, each scored by the interviewer in the 1–5 table from Task 3 with written feedback, and the mean score of the last mock higher than the first.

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

#### 7

uk: Вимоги до support-асистента уточнено. Яке рішення запропонувати першим?
en: The support assistant's requirements are clarified. Which design do you propose first?

- [ ] uk: Multi-agent систему з planner, кількома tools і памʼяттю між сесіями
  en: A multi-agent system with a planner, several tools and memory across sessions
- [x] uk: Простий baseline: RAG над базою знань і один виклик LLM, далі ускладнювати
  en: A simple baseline: RAG over the knowledge base and one LLM call, then add complexity
- [ ] uk: Fine-tuning власної моделі на всій історії тікетів, бо так якість буде найвища
  en: Fine-tuning a custom model on ticket history, because quality is highest that way
- [ ] uk: Одразу вибір vector DB і детальну схему chunking без загальної картини
  en: Picking a vector DB and a detailed chunking scheme straight away, without the big picture

why.uk: Baseline показує, що ви вмієте почати з найпростішого робочого рішення, яке можна виміряти. Ускладнення додають, коли eval показує конкретну проблему, яку воно вирішує.
why.en: A baseline shows you can start from the simplest working solution that can be measured. Complexity is added when eval shows a concrete problem it solves.

#### 8

uk: У behavioral-відповіді ви постійно кажете «ми зробили», «ми вирішили». Чому інтервʼюер може оцінити це низько?
en: In a behavioral answer you keep saying "we did", "we decided". Why might the interviewer score it low?

- [ ] uk: Бо історія має бути про лідерство, а «ми» показує, що командою керували не ви
  en: Because the story must be about leadership, and "we" shows you did not lead the team
- [ ] uk: Бо «ми» звучить надто скромно, а інтервʼюери цінують упевненість більше за деталі
  en: Because "we" sounds too modest, and interviewers value confidence over details
- [ ] uk: Бо відповідь має вкладатися в хвилину, а розповідь про команду її затягує
  en: Because the answer must fit in a minute, and talking about the team drags it out
- [x] uk: Бо оцінюють вашу роль, а з «ми» не видно, що саме зробили ви
  en: Because your role is assessed, and "we" hides what you personally did

why.uk: Контекст команди коротко описують через «ми», а власні рішення й дії — через «я». Без цього інтервʼюер не може віднести результат до вас.
why.en: Describe the team context briefly with "we", and your own decisions and actions with "I". Otherwise the interviewer cannot attribute the result to you.

#### 9

uk: На live coding ви не бачите оптимального рішення одразу. Що робити?
en: In live coding you do not see the optimal solution right away. What do you do?

- [x] uk: Уточнити вхідні дані, проговорити brute force, а тоді оптимізувати вголос
  en: Clarify the input, talk through brute force, then optimise out loud
- [ ] uk: Мовчки думати, доки не знайдеться оптимальне рішення, і лише тоді писати
  en: Think silently until the optimal solution appears, and only then write code
- [ ] uk: Одразу писати код наосліп, щоб показати швидкість, і виправляти помилки по ходу
  en: Start coding blindly at once to show speed, and fix things along the way
- [ ] uk: Сказати, що не знаєте рішення, і попросити підказку, перш ніж щось пробувати
  en: Say you do not know the solution and ask for a hint before trying anything

why.uk: Інтервʼюер оцінює хід думок, а не лише фінальний код. Робочий brute force із названою складністю — гарна база, від якої видно шлях до оптимізації.
why.en: The interviewer assesses your reasoning, not just the final code. A working brute force with its complexity stated is a good base from which the path to optimisation shows.

#### 10

uk: Що має бути в README take-home завдання?
en: What belongs in the README of a take-home assignment?

- [ ] uk: Опис усіх технологій, які ви знаєте, щоб показати широту досвіду
  en: A list of every technology you know, to show the breadth of your experience
- [ ] uk: Лише команда запуску: решту інтервʼюер і так зрозуміє з коду
  en: Only the run command: the interviewer understands the rest from the code
- [x] uk: Запуск однією командою, рішення й trade-offs, обмеження і що далі
  en: A one-command run, decisions and trade-offs, limitations and what comes next
- [ ] uk: Докладний опис кожного файлу й функції, щоб рецензенту не довелося читати код
  en: A detailed walkthrough of every file and function, so the reviewer need not read the code

why.uk: README — це ваш голос, коли вас немає поруч: рецензент має швидко запустити проєкт і зрозуміти, чому ви зробили саме так. Чесні обмеження показують зрілість, а не слабкість.
why.en: The README speaks for you when you are not there: the reviewer must run the project quickly and understand why you built it that way. Honest limitations show maturity, not weakness.

#### 11

uk: Після розбору вашого проєкту питають: «Що б ви зробили інакше?». Яка відповідь найсильніша?
en: After a walkthrough of your project you are asked: "What would you do differently?". Which answer is strongest?

- [ ] uk: «Нічого, проєкт вийшов вдалим і виконав усі вимоги»
  en: "Nothing, the project went well and met all requirements"
- [ ] uk: «Додав би фічі, які не встигли: агентів, памʼять і голос»
  en: "I would add the features we cut: agents, memory and voice"
- [ ] uk: «Мав би більше часу, бо дедлайни були нереалістичні»
  en: "I would have had more time, since the deadlines were unrealistic"
- [x] uk: «Почав би з eval set: без нього я довго не бачив регресій»
  en: "I would start with an eval set: without it I missed regressions"

why.uk: Сильна відповідь називає конкретне рішення, його наслідок і урок, який ви застосовуєте зараз. «Нічого» звучить як відсутність рефлексії, список фіч не показує уроку, а скарги на обставини — як перекладання відповідальності.
why.en: A strong answer names a concrete decision, its consequence and the lesson you apply now. "Nothing" sounds like no reflection, a feature wish list shows no lesson, and blaming circumstances sounds like shifting responsibility.

#### 12

uk: На раунді LLM fundamentals питають: «Коли RAG, а коли fine-tuning?». Яка відповідь точна?
en: In the LLM fundamentals round you are asked: "When RAG, and when fine-tuning?". Which answer is accurate?

- [ ] uk: Fine-tuning — щоб модель вивчила документи компанії, а RAG — для стилю відповідей
  en: Fine-tuning to teach the model the company documents; RAG for the answer style
- [x] uk: RAG — для свіжих і приватних знань; fine-tuning — для формату й поведінки
  en: RAG for fresh or private knowledge; fine-tuning for format and behaviour
- [ ] uk: RAG — для малих моделей, а великим із довгим контекстом досить усього в prompt
  en: RAG is for small models; long-context large ones can take everything in the prompt
- [ ] uk: Fine-tuning, коли документів багато, а RAG, коли їх мало й вони вміщуються в prompt
  en: Fine-tuning when documents are many; RAG when they are few and fit in the prompt

why.uk: RAG дає актуальні дані, посилання на джерела й контроль доступу без перенавчання. Fine-tuning змінює стиль, формат чи поведінку на вузькій задачі, але погано підходить для фактів, що часто змінюються.
why.en: RAG gives current data, source citations and access control without retraining. Fine-tuning changes style, format or behaviour on a narrow task, but suits frequently changing facts poorly.

#### 13

uk: Рекрутер на першому дзвінку просить: «Tell me about yourself». Яка відповідь доречна?
en: On the first call the recruiter asks: "Tell me about yourself". Which answer fits?

- [ ] uk: Хронологія всієї карʼєри від університету, щоб нічого не пропустити
  en: Your whole career chronology since university, so nothing is left out
- [ ] uk: Перелік технологій із резюме, бо рекрутер звіряє ключові слова
  en: The technologies from your CV, since the recruiter matches keywords
- [x] uk: 1–2 хвилини: поточна роль, 2–3 результати, чому AI і що шукаєте
  en: 1–2 minutes: current role, 2–3 results, why AI and what you are looking for
- [ ] uk: Коротко про хобі, бо технічні питання будуть на наступних етапах
  en: A bit about your hobbies, since all technical questions come in later stages

why.uk: Рекрутер перевіряє відповідність ролі й мотивацію, тож потрібен короткий підготовлений pitch, який веде до вакансії. Довга хронологія губить головне.
why.en: The recruiter checks role fit and motivation, so you need a short prepared pitch that leads to the role. A long chronology buries the main point.

#### 14

uk: У system design для support-асистента вас просять назвати метрики успіху. Який набір найкращий?
en: In a system design for a support assistant you are asked for success metrics. Which set is best?

- [x] uk: Частка вирішених без оператора звернень, якість відповідей на eval і CSAT
  en: Share of tickets resolved without an agent, answer quality on eval, CSAT
- [ ] uk: Кількість токенів за день і кількість викликів LLM, бо їх найлегше порахувати
  en: Tokens per day and number of LLM calls, because they are easy to count
- [ ] uk: Розмір vector store і кількість chunks, бо більше даних — краща якість
  en: Vector store size and chunk count, because more data means better quality
- [ ] uk: Лише uptime сервісу, бо якість відповідей неможливо виміряти обʼєктивно
  en: Only service uptime, because answer quality cannot be measured objectively

why.uk: Метрики успіху повʼязують систему з бізнес-цілями та якістю: скільки звернень закрито, чи правильні відповіді, чи задоволені користувачі. Токени й uptime — операційні метрики, а не мета.
why.en: Success metrics tie the system to business goals and quality: how many tickets are closed, whether answers are right, whether users are satisfied. Tokens and uptime are operational metrics, not the goal.

#### 15

uk: Ви закінчуєте відповідь на AI system design. Що сказати про failure modes?
en: You are finishing an AI system design answer. What do you say about failure modes?

- [ ] uk: Нічого: інтервʼюер сам спитає, а час краще віддати архітектурі
  en: Nothing: the interviewer will ask; time is better spent on architecture
- [ ] uk: Перелічити ризики інфраструктури: падіння серверів, БД і мережі
  en: List infrastructure risks: server, database and network failures
- [ ] uk: Що ризики закриє сильніша модель і детальніший system prompt
  en: That a stronger model and a more detailed system prompt cover the risks
- [x] uk: Hallucinations, збій провайдера, prompt injection — і запобіжники
  en: Hallucinations, provider outages, prompt injection, plus mitigations

why.uk: AI-системи мають специфічні способи відмови поверх звичайних інфраструктурних. Назвати їх разом із конкретними запобіжниками (grounding, fallback, валідація вводу й виводу) — ознака production-досвіду.
why.en: AI systems have specific failure modes on top of the usual infrastructure ones. Naming them with concrete mitigations (grounding, fallback, input and output validation) signals production experience.

### Quiz: advanced

#### 1

uk: На AI system design раунді в 45 хвилин ви 30 хвилин описували ingestion і chunking і не встигли до eval та вартості. Який розподіл часу був би кращим?
en: In a 45-minute AI system design round you spent 30 minutes on ingestion and chunking and never reached eval and cost. Which time split would have been better?

- [ ] uk: ~15 хв на ingestion і chunking, бо дані визначають якість, а решту часу порівну на eval, вартість і відповіді на запитання інтервʼюера
  en: ~15 min on ingestion and chunking, since data drives quality, and the rest split evenly between eval, cost and answering the interviewer's follow-up questions
- [ ] uk: ~15 хв на eval і вартість одразу, бо це головне для бізнесу, а архітектуру описати за останні 10 хвилин
  en: ~15 min on eval and cost first, since that is what the business cares about, and describe the architecture in the last 10 minutes
- [x] uk: ~5–10 хв на вимоги, ~10 хв на high-level дизайн, ~15–20 хв на deep dive там, де цікавить інтервʼюера, ~5 хв на trade-offs, eval і вартість
  en: ~5–10 min on requirements, ~10 min on a high-level design, ~15–20 min on a deep dive where the interviewer is interested, ~5 min on trade-offs, eval and cost
- [ ] uk: ~2 хв на вимоги й увесь час на детальний дизайн одного компонента, щоб показати глибину, а не ширину знань
  en: ~2 min on requirements and all the rest on a detailed design of one component, to show depth rather than breadth of knowledge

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

- [ ] uk: Обрати A: різниця в 15% щороку накопичується з кожним підвищенням, а досвід можна надолужити на наступному місці
  en: Choose A: the 15% gap compounds with every raise each year, and experience can be made up at the next job
- [x] uk: Порівняти за таблицею: гроші, реальні задачі й дані, ментори, ризики; зважити різницю в зарплаті проти досвіду з eval і production
  en: Compare with a table: money, real work and data, mentors, risks; weigh the pay gap against the eval and production experience
- [ ] uk: Обрати B завжди, бо production-досвід важливіший за гроші за будь-яких умов і на будь-якому етапі карʼєри
  en: Always choose B, since production experience matters more than money under any conditions and at any career stage
- [ ] uk: Обрати той, де в стеку більше відомих AI-фреймворків, бо вони краще виглядають у резюме й проходять автоматичні фільтри рекрутерів
  en: Choose the one with more well-known AI frameworks in the stack, since they look better on a CV and pass recruiter filters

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

#### 5

uk: Ви запропонували RAG, а інтервʼюер тисне: «Чому не fine-tuning? Він же кращий». Як відповісти?
en: You proposed RAG, and the interviewer pushes: "Why not fine-tuning? It is better". How do you respond?

- [ ] uk: Одразу погодитися й перебудувати дизайн, бо інтервʼюер перевіряє гнучкість
  en: Agree at once and rebuild the design, since the interviewer is testing flexibility
- [ ] uk: Твердо стояти на RAG і пояснити, що fine-tuning — застарілий підхід
  en: Stand firm on RAG and explain that fine-tuning is an outdated approach
- [x] uk: Назвати trade-offs обох і умови, за яких ви б перейшли на fine-tuning
  en: Name both sides' trade-offs and the conditions under which you would switch
- [ ] uk: Сказати, що рішення ухвалює ML-команда, а ви відповідаєте за backend
  en: Say the ML team makes that call, while you are responsible for the backend

why.uk: Pushback часто перевіряє, чи ви розумієте trade-offs, а не чи поступитеся. Сильна відповідь визнає переваги альтернативи й називає, які дані чи метрики змінили б ваше рішення.
why.en: Pushback often tests whether you understand trade-offs, not whether you will give in. A strong answer acknowledges the alternative's strengths and names which data or metrics would change your decision.

#### 6

uk: Вас питають про деталі техніки, з якою ви не працювали (наприклад, speculative decoding). Що робити?
en: You are asked about the details of a technique you have not worked with (e.g. speculative decoding). What do you do?

- [x] uk: Чесно сказати, що знаєте і чого ні, і міркувати від базових принципів
  en: Say honestly what you know and do not, and reason from first principles
- [ ] uk: Впевнено відповісти загальними словами, щоб не показати прогалину
  en: Answer confidently in general terms so as not to reveal the gap
- [ ] uk: Відмовитися відповідати й попросити перейти до наступного питання
  en: Refuse to answer and ask to move on to the next question
- [ ] uk: Перевести розмову на свій проєкт, де ви почуваєтеся значно впевненіше
  en: Steer the conversation to your own project, where you feel much more confident

why.uk: Блеф легко розкрити уточнювальним питанням, і він руйнує довіру до решти відповідей. Чесна межа знань плюс логічне міркування (що обмежує decode, як це можна прискорити) показують інженерне мислення.
why.en: A bluff is easily exposed by a follow-up question and undermines trust in your other answers. An honest limit plus logical reasoning (what bounds decode, how it could be sped up) shows engineering thinking.

#### 7

uk: Інтервʼюер питає: «Як ви випустите цю AI-фічу в production?». Яка відповідь найсильніша?
en: The interviewer asks: "How would you release this AI feature to production?". Which answer is strongest?

- [ ] uk: Випустити на всіх одразу, бо eval уже пройдено, і виправляти за відгуками
  en: Release to everyone at once since eval passed, and fix things from feedback
- [ ] uk: Спершу кілька місяців внутрішнього тестування, доки не зникнуть усі помилки
  en: First several months of internal testing, until all errors disappear
- [ ] uk: Випустити за feature flag і чекати, доки користувачі самі повідомлять про проблеми
  en: Release behind a feature flag and wait for users to report problems themselves
- [x] uk: Eval-гейт, shadow або canary на частці трафіку, моніторинг якості, швидкий rollback
  en: Eval gate, shadow or canary on some traffic, quality monitoring, fast rollback

why.uk: Offline eval не покриває реальний трафік, тож ризик обмежують поступовим rollout з метриками якості та готовим відкатом. Big-bang і «доки не зникнуть усі помилки» — дві крайнощі, які інтервʼюер чекає почути відкинутими.
why.en: Offline eval does not cover real traffic, so risk is limited by a gradual rollout with quality metrics and a ready rollback. Big-bang and "until all errors disappear" are two extremes the interviewer expects you to reject.

#### 8

uk: Інтервʼюер питає: «Скільки коштуватиме 1 млн запитів на день?». Точних цін ви не памʼятаєте. Як відповісти?
en: The interviewer asks: "What would 1 million requests a day cost?". You do not remember exact prices. How do you answer?

- [ ] uk: Відмовитися від оцінки, бо без точних цін провайдера вона безглузда
  en: Decline to estimate, since without exact provider prices it is meaningless
- [x] uk: Назвати припущення про токени й ціну, порахувати порядок і важелі економії
  en: State assumptions on tokens and price, compute the order and the levers to save
- [ ] uk: Одразу назвати місячний рахунок із минулого проєкту, бо навантаження схоже
  en: Quote the monthly bill from a past project at once, since the load is similar
- [ ] uk: Сказати, що вартість не важлива, бо головне — якість і точність відповідей моделі
  en: Say cost does not matter, since the main thing is the quality and accuracy of answers

why.uk: Оцінюють не точну цифру, а метод: явні припущення (токени на запит, ціна за мільйон), правильна арифметика порядку величини й важелі — менша модель, caching, коротший output.
why.en: It is not the exact figure that is assessed but the method: explicit assumptions (tokens per request, price per million), correct order-of-magnitude arithmetic, and the levers: a smaller model, caching, shorter output.

#### 9

uk: Behavioral-питання: «Розкажіть про конфлікт зі старшим колегою щодо технічного рішення». Яка історія найсильніша?
en: Behavioral question: "Tell me about a conflict with a senior colleague over a technical decision". Which story is strongest?

- [ ] uk: Ви публічно довели, що колега помилявся, і ваше рішення прийняли через його голову
  en: You publicly proved the colleague wrong, and your decision was adopted over his head
- [ ] uk: Ви одразу поступилися, бо старший колега завжди має останнє слово
  en: You gave in at once, because a senior colleague always has the final say
- [x] uk: Ви зібрали дані, обговорили trade-offs, і після рішення команди підтримали його
  en: You gathered data, discussed trade-offs, and backed the team's decision once made
- [ ] uk: Ви уникли конфлікту, тихо зробивши по-своєму в окремій гілці
  en: You avoided the conflict by quietly doing it your way in a separate branch

why.uk: Інтервʼюер дивиться, чи ви сперечаєтеся аргументами, а не статусом, і чи вмієте «disagree and commit». Історії про перемогу над колегою чи тихий саботаж — червоні прапорці.
why.en: The interviewer looks at whether you argue with evidence rather than status, and whether you can "disagree and commit". Stories of beating a colleague or quiet sabotage are red flags.

#### 10

uk: У вас є оффер від компанії B, а бажана компанія A пропонує менше. Як діяти?
en: You have an offer from company B, while your preferred company A offers less. How do you act?

- [ ] uk: Вигадати вищу суму оффера B, щоб A напевно підняла свою пропозицію
  en: Invent a higher figure for offer B, so A surely raises its proposal
- [ ] uk: Одразу прийняти оффер A, бо переговори можуть зіпсувати стосунки
  en: Accept offer A at once, since negotiating may spoil the relationship
- [ ] uk: Прийняти оффер B, а потім сказати A, що передумаєте, якщо вони дадуть більшу суму
  en: Accept offer B, then tell A you would change your mind if they paid more money
- [x] uk: Чесно сказати A про оффер B і що A в пріоритеті, спитати про кращі умови
  en: Tell A honestly about offer B and that A is your priority; ask if they can improve

why.uk: Конкурентний оффер — легітимний аргумент, якщо він справжній і поданий із ясною мотивацією. Блеф і відкликання прийнятого оффера шкодять репутації в невеликій індустрії.
why.en: A competing offer is a legitimate argument when it is real and presented with clear motivation. Bluffing and reneging on an accepted offer damage your reputation in a small industry.
