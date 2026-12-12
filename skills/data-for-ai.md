# Data Engineer for AI

uk: Data Engineer for AI
en: Data Engineer for AI
order: 10

## Summary

uk: Будує конвеєри даних, що живлять AI-системи: інкрементальне завантаження з баз, API і файлів, парсинг PDF, HTML і сканів у структурований текст, перевірки якості та синтетичні дані для evals і fine-tuning. Відповідає за свіжість, повноту, якість і відтворюваність даних, на яких працюють RAG, моделі та evals у production.
en: Builds the data pipelines that feed AI systems: incremental loading from databases, APIs and files, parsing PDFs, HTML and scans into structured text, quality checks, and synthetic data for evals and fine-tuning. Owns the freshness, completeness, quality and reproducibility of the data behind RAG, models and evals in production.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| testing | 2 | 3 |
| sql-postgres | 3 | 4 |
| docker-ci | 2 | 3 |
| messaging-event-driven | 2 | 3 |
| llm-basics | 2 | 2 |
| llm-apis | 2 | 3 |
| structured-output | 2 | 3 |
| embeddings | 2 | 2 |
| chunking-ingestion | 2 | 3 |
| fine-tuning-data | 1 | 2 |
| eval-design | 1 | 2 |
| llm-data-privacy | 1 | 3 |
| kubernetes | 0 | 2 |
| vision-language-models | 1 | 2 |
| data-pipelines | 3 | 4 |
| document-parsing | 3 | 4 |
| data-quality | 3 | 4 |
| synthetic-data | 2 | 4 |
| text-to-sql | 1 | 2 |
| vector-search | 1 | 2 |
| rag-pipelines | 1 | 2 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: data-pipelines

uk: Data pipelines для AI
en: Data pipelines for AI
requires: sql-postgres, docker-ci

### Description

uk: Batch та інкрементальне завантаження з баз, API і файлів: watermark (cursor), merge (upsert) проти append, idempotent перезапуски та backfill по партиціях. Оркестрація як граф data assets у Dagster або Airflow 3 (assets, partitions, sensors, dynamic task mapping), колонкове зберігання в Parquet і запити через DuckDB.
en: Batch and incremental loading from databases, APIs and files: watermarks (cursors), merge (upsert) versus append, idempotent reruns and backfills by partition. Orchestration as a graph of data assets in Dagster or Airflow 3 (assets, partitions, sensors, dynamic task mapping), columnar storage in Parquet, and queries with DuckDB.

### Sources

- [Dagster: Assets](https://docs.dagster.io/guides/build/assets)
- [Dagster: Partitions and backfills](https://docs.dagster.io/guides/build/partitions-and-backfills)
- [Apache Airflow: Asset-aware scheduling](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html)
- [Apache Airflow: Dynamic task mapping](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/dynamic-task-mapping.html)
- [dlt: Incremental loading](https://dlthub.com/docs/general-usage/incremental-loading)
- [DuckDB: Parquet files](https://duckdb.org/docs/stable/data/parquet/overview)

### Tasks

- uk: Завантажити публічний REST API (issues репозиторію `fastapi/fastapi` з GitHub API) у PostgreSQL через dlt з `dlt.sources.incremental("updated_at")` і `write_disposition="merge"` з `primary_key`; показати, що другий запуск завантажує лише змінені записи і не створює дублікатів.
  en: Load a public REST API (the issues of `fastapi/fastapi` from the GitHub API) into PostgreSQL with dlt using `dlt.sources.incremental("updated_at")` and `write_disposition="merge"` with a `primary_key`; show that the second run loads only changed records and creates no duplicates.
- uk: Створити в PostgreSQL таблицю `events` з 1M рядків за 30 днів через `generate_series`, вивантажити її в CSV і в Parquet з партиціями `dt=YYYY-MM-DD/` (DuckDB `COPY ... PARTITION_BY`) і вивести таблицю (формат, розмір MB, час запиту за один день у DuckDB).
  en: Create a 1M-row PostgreSQL `events` table over 30 days with `generate_series`, export it to CSV and to Parquet partitioned by `dt=YYYY-MM-DD/` (DuckDB `COPY ... PARTITION_BY`), and print a table (format, size MB, DuckDB one-day query time).
- uk: Описати в Dagster assets `raw_documents` (10 Markdown-сторінок документації FastAPI з теки), `parsed_text` (текст без розмітки) і `chunks` (шматки по 500 символів у Parquet); готово, коли `dagster asset materialize --select '*'` завершується успішно і граф у UI показує ланцюжок із 3 assets.
  en: Define Dagster assets `raw_documents` (10 FastAPI docs Markdown pages from a folder), `parsed_text` (text without markup) and `chunks` (500-character pieces in Parquet); done when `dagster asset materialize --select '*'` succeeds and the UI graph shows the 3-asset chain.
- uk: Партиціювати за днем asset, що читає `events` з Task 2 і пише в Parquet `dt=…/`, запустити backfill за 30 днів, змінити рядки одного дня й перематеріалізувати лише його; скрипт показує, що змінилися mtime і кількість рядків тільки цієї партиції.
  en: Partition by day an asset that reads `events` from Task 2 and writes Parquet `dt=…/`, run a 30-day backfill, change one day's rows and re-materialize only that day; a script shows that only that partition's mtime and row count changed.
- uk: В Airflow 3 producer DAG оновлює Asset `documents`, а consumer DAG з `schedule=[documents]` для кожного файлу з тієї самої теки, що в Task 3, через `.expand()` рахує embedding (sentence-transformers або заглушку); готово, коли в UI consumer-run має тип «asset triggered» і стільки mapped tasks, скільки файлів.
  en: In Airflow 3, a producer DAG updates the `documents` Asset, and a consumer DAG with `schedule=[documents]` computes an embedding (sentence-transformers or a stub) for each file in the same folder as in Task 3 via `.expand()`; done when the consumer run in the UI shows as asset-triggered with as many mapped tasks as files.
- uk: Додати sensor (Dagster або Airflow), який запускає обробку, коли в бакеті S3 або MinIO зʼявляються нові файли, з cursor, щоб після перезапуску файли не пропускалися і не оброблялися вдруге; перевірити перезапуском посеред роботи.
  en: Add a sensor (Dagster or Airflow) that starts processing when new files appear in an S3 or MinIO bucket, with a cursor so that after a restart no file is skipped or processed twice; test it with a restart mid-run.

### Project

uk: Конвеєр, що наповнює базу знань для LLM-асистента з трьох джерел: таблиця `documents` з sql-postgres у PostgreSQL, issues `fastapi/fastapi` з GitHub REST API (як у Task 1; у CI — записані фікстури) і Markdown-сторінки документації FastAPI у bucket MinIO: (1) інкрементальне завантаження: повторний запуск без змін у джерелах завантажує 0 рядків для кожного джерела, що підтверджує тест; (2) дані партиційовані за днями, і backfill будь-якого діапазону дат дає ті самі кількості рядків і content hashes, що й інкрементальне завантаження та повторний такий самий backfill; (3) оркестрація в Dagster або Airflow з retries і сенсором MinIO з курсором (після рестарту жоден файл не пропущено й не оброблено двічі), і збій одного джерела не блокує downstream-обробку інших; (4) усе запускається локально через docker compose (оркестратор, PostgreSQL, MinIO), а CI двічі проганяє конвеєр на фікстурному наборі даних.
en: A pipeline that fills the knowledge base of an LLM assistant from three sources: the sql-postgres `documents` table in PostgreSQL, the issues of `fastapi/fastapi` from the GitHub REST API (as in Task 1; CI uses recorded fixtures) and the FastAPI docs Markdown pages in a MinIO bucket: (1) incremental loading: a rerun with no source changes loads 0 rows for each source, proven by a test; (2) data is partitioned by day, and a backfill of any date range gives the same row counts and content hashes as the incremental load and as a repeat of the same backfill; (3) orchestration in Dagster or Airflow with retries and a MinIO sensor with a cursor (after a restart no file is skipped or processed twice), where a failure of one source does not block downstream processing of the others; (4) everything runs locally with docker compose (orchestrator, PostgreSQL, MinIO), and CI runs the pipeline twice on a fixture dataset.

### Quiz: basic

#### 1

uk: Що таке watermark (cursor) в інкрементальному завантаженні?
en: What is a watermark (cursor) in incremental loading?

- [ ] uk: Хеш усієї таблиці джерела, який порівнюють між запусками, щоб побачити, що в ній щось змінилося
  en: A hash of the whole source table, compared between runs to signal that something in it changed
- [ ] uk: Блокування, яке не дає двом запускам конвеєра одночасно писати в одну й ту саму цільову таблицю
  en: A lock that prevents two pipeline runs from writing to the same target table at the same time
- [x] uk: Збережене максимальне значення колонки на кшталт `updated_at` з останнього успішного запуску
  en: The stored maximum of a column such as `updated_at` from the last successful run
- [ ] uk: Номер версії схеми, записаний у цільовій базі після останньої застосованої міграції
  en: The schema version number recorded in the target database after the last applied migration

why.uk: Наступний запуск запитує лише записи, новіші за збережене значення, замість повного перечитування. Watermark оновлюють лише після успішного запису, інакше збій призведе до втрати даних.
why.en: The next run requests only records newer than the stored value instead of re-reading everything. The watermark is advanced only after a successful write, otherwise a failure leads to lost data.

#### 2

uk: Тікети в джерелі можуть змінюватися після створення. Чому для їх завантаження обирають merge (upsert за primary key), а не append?
en: Tickets in the source can change after creation. Why load them with merge (upsert by primary key) rather than append?

- [x] uk: Оновлений запис замінює стару версію, а не додається як дублікат
  en: An updated record replaces the old version instead of being added as a duplicate
- [ ] uk: Merge завжди швидший за append на великих таблицях, бо записує менше рядків
  en: Merge is always faster than append on large tables, because it writes fewer rows
- [ ] uk: Append не підтримується, якщо ціль — PostgreSQL
  en: Append is not supported when the target is PostgreSQL
- [ ] uk: Merge також видаляє записи, видалені в джерелі, тож ціль завжди віддзеркалює джерело
  en: Merge also removes records deleted in the source, so the target always mirrors it

why.uk: Append дописує кожну нову версію рядка, тож ті самі тікети накопичуються дублікатами. Merge дорожчий за append, а видалення в джерелі він сам не бачить: для них потрібні soft-delete прапорці, CDC або звірка.
why.en: Append writes every new version of a row, so the same tickets pile up as duplicates. Merge costs more than append, and it does not see source deletions on its own: those need soft-delete flags, CDC or reconciliation.

#### 3

uk: Що означає, що крок конвеєра з партиціями idempotent?
en: What does it mean that a partitioned pipeline step is idempotent?

- [ ] uk: Крок ніколи не падає при повторних запусках
  en: The step never fails when it is run again
- [ ] uk: Крок запускається для партиції лише раз і відхиляє повтори
  en: The step runs once per partition and rejects reruns
- [ ] uk: Крок читає лише дані, що надійшли після його попереднього успішного запуску
  en: The step reads only the data that arrived since its previous successful run
- [x] uk: Повторний запуск для тієї ж партиції дає той самий результат без дублікатів
  en: A rerun for the same partition gives the same result without duplicates

why.uk: Idempotent крок можна безпечно перезапустити після збою чи виправлення логіки: він перезаписує свою партицію (delete+insert, overwrite або merge), а не дописує її вдруге. Саме це робить retries і backfills безпечними.
why.en: An idempotent step can be safely rerun after a failure or a logic fix: it overwrites its partition (delete+insert, overwrite or merge) instead of appending it a second time. That is what makes retries and backfills safe.

#### 4

uk: Чому для аналітичних і проміжних даних конвеєра зазвичай обирають Parquet, а не CSV?
en: Why are Parquet files usually chosen over CSV for a pipeline's analytical and intermediate data?

- [ ] uk: Parquet — простий текстовий формат, який легше переглядати очима й порівнювати в git
  en: Parquet is a plain text format that is easier to inspect by eye and diff in git
- [x] uk: Колонкове зберігання з типами і стисненням: читаються лише потрібні колонки
  en: Columnar storage with types and compression: only the needed columns are read
- [ ] uk: Parquet дозволяє оновлювати окремі рядки на місці, тож merge не перезаписує файли
  en: Parquet allows updating individual rows in place, so merges never rewrite files
- [ ] uk: Parquet не потребує схеми, тож колонки джерел можуть вільно змінюватися між завантаженнями
  en: Parquet needs no schema, so source columns can change freely between loads

why.uk: Parquet — бінарний колонковий формат зі схемою, стисненням і статистикою по row groups, тому рушії на кшталт DuckDB читають лише потрібні колонки й пропускають зайві блоки. Файли незмінні: оновлення означає перезапис файлу чи партиції.
why.en: Parquet is a binary columnar format with a schema, compression and per-row-group statistics, so engines such as DuckDB read only the needed columns and skip irrelevant blocks. Files are immutable: an update means rewriting a file or partition.

#### 5

uk: Що таке asset у Dagster?
en: What is an asset in Dagster?

- [ ] uk: Python-функція, що запускається за розкладом і передає результат наступному кроку
  en: A Python function that runs on a schedule and passes its result to the next step
- [ ] uk: Файл в обʼєктному сховищі, який хтось вручну реєструє через веб-UI Dagster
  en: A file in object storage that someone registers manually through the Dagster UI
- [ ] uk: Ресурс кластера, наприклад CPU чи GPU, який оркестратор виділяє для кроку
  en: A cluster resource, such as CPU or GPU, that the orchestrator allocates to a step
- [x] uk: Обʼєкт даних, оголошений разом із кодом і залежностями, що його будують
  en: A data object declared together with the code and dependencies that build it

why.uk: Asset описує, які дані мають існувати (таблиця, файл, модель) і з яких upstream assets вони обчислюються. З цього Dagster будує граф lineage, знає, що застаріло, і може матеріалізувати окремі assets чи партиції.
why.en: An asset describes which data should exist (a table, a file, a model) and which upstream assets it is computed from. From this Dagster builds the lineage graph, knows what is stale, and can materialize individual assets or partitions.

#### 6

uk: Що таке backfill?
en: What is a backfill?

- [x] uk: Запуск конвеєра для минулих партицій, наприклад після виправлення логіки
  en: Running the pipeline for past partitions, for example after a logic fix
- [ ] uk: Заповнення пропущених значень у таблиці значеннями за замовчуванням або інтерпольованими із сусідніх
  en: Filling missing values in a table with defaults or values interpolated from neighbours
- [ ] uk: Відновлення бази даних з останньої резервної копії після збою в production
  en: Restoring a database from the latest backup after a failure in production
- [ ] uk: Копіювання production-даних у staging-середовище для безпечного тестування конвеєра
  en: Copying production data into a staging environment to test the pipeline safely

why.uk: Backfill перераховує історичні партиції: після зміни логіки, додавання нового джерела чи пропущених запусків. Він безпечний лише тоді, коли кроки idempotent і параметризовані партицією, а не поточним часом.
why.en: A backfill recomputes historical partitions: after a logic change, a new source or missed runs. It is safe only when steps are idempotent and parameterised by the partition rather than by the current time.

#### 7

uk: База знань асистента оновлюється нічним batch-завантаженням, а продукт хоче, щоб нові тікети ставали доступними для пошуку за кілька хвилин. Яке твердження правильне?
en: The assistant's knowledge base is updated by a nightly batch load, and the product wants new tickets to become searchable within a few minutes. Which statement is right?

- [ ] uk: Streaming завжди дешевший за batch, тож на нього варто переходити незалежно від вимог до свіжості й обсягу даних
  en: Streaming is always cheaper than batch, so it is worth switching regardless of freshness requirements and data volume
- [x] uk: Потрібні micro-batch або streaming: їх виправдовує саме вимога до затримки, ціною складнішої експлуатації
  en: Micro-batch or streaming is needed: the latency requirement justifies it, at the price of harder operations
- [ ] uk: Досить запускати той самий нічний batch із повним перезавантаженням щокілька хвилин, нічого не змінюючи
  en: It is enough to run the same nightly batch with its full reload every few minutes, changing nothing else
- [ ] uk: Streaming-конвеєр не потребує idempotency, бо кожна подія в ньому обробляється рівно один раз
  en: A streaming pipeline needs no idempotency, because every event in it is processed exactly once

why.uk: Вибір між batch і streaming визначає потрібна свіжість даних: години терпить batch, хвилини вимагають частих інкрементів або потоку подій. Streaming додає постійно запущені сервіси, обробку порядку подій і повторних доставок, тож без такої вимоги він зайвий.
why.en: The required data freshness decides between batch and streaming: hours are fine for batch, minutes need frequent increments or an event stream. Streaming adds always-on services and handling of event order and redelivery, so without such a requirement it is overhead.

#### 8

uk: Інкрементальне завантаження бере рядки за `updated_at`, а джерело видаляє рядки фізично (`DELETE`). Що дає log-based CDC (наприклад, Debezium або logical replication у PostgreSQL), чого не дає такий запит?
en: Incremental loading picks rows by `updated_at`, and the source deletes rows physically (`DELETE`). What does log-based CDC (for example, Debezium or PostgreSQL logical replication) give that such a query does not?

- [ ] uk: Він стискає зміни перед передачею, тож мережевий трафік до цільової бази стає меншим
  en: It compresses changes before transfer, so there is less network traffic to the target database
- [ ] uk: Він не потребує primary key, бо порядок рядків у журналі однозначно їх ідентифікує
  en: It needs no primary key, because row order in the log identifies rows unambiguously
- [ ] uk: Він гарантує, що ціль ніколи не відстає від джерела більше ніж на одну транзакцію
  en: It guarantees that the target never lags behind the source by more than one transaction
- [x] uk: Він читає журнал транзакцій, тож бачить і видалення, і кожну проміжну зміну рядка
  en: It reads the transaction log, so it sees deletes and every intermediate change of a row

why.uk: Видалений рядок просто зникає з результатів запиту за `updated_at`, а в WAL видалення записане як подія. CDC передає insert, update і delete у порядку комітів; затримка ж залежить від споживача і може рости.
why.en: A deleted row simply disappears from an `updated_at` query, while the WAL records the deletion as an event. CDC delivers inserts, updates and deletes in commit order; lag depends on the consumer and can grow.

#### 9

uk: Parquet-файли лежать як `docs/dt=2026-12-01/part-0.parquet`, `docs/dt=2026-12-02/...` тощо. Що робить DuckDB із запитом `SELECT count(*) FROM read_parquet('docs/*/*.parquet', hive_partitioning = true) WHERE dt = '2026-12-01'`?
en: Parquet files are stored as `docs/dt=2026-12-01/part-0.parquet`, `docs/dt=2026-12-02/...` and so on. What does DuckDB do with `SELECT count(*) FROM read_parquet('docs/*/*.parquet', hive_partitioning = true) WHERE dt = '2026-12-01'`?

- [x] uk: Бере `dt` зі шляху і читає лише файли з каталогу потрібної дати
  en: Takes `dt` from the path and reads only the files in that date's directory
- [ ] uk: Читає всі файли повністю, а потім відкидає рядки інших дат у памʼяті
  en: Reads every file in full, then discards rows of other dates in memory
- [ ] uk: Повертає помилку, бо колонки `dt` немає всередині самих Parquet-файлів
  en: Returns an error, because the `dt` column does not exist inside the Parquet files
- [ ] uk: Спершу будує індекс за `dt` і зберігає його поруч із файлами для наступних запитів
  en: First builds an index on `dt` and stores it next to the files for later queries

why.uk: Hive partitioning перетворює сегменти шляху `key=value` на віртуальні колонки, і фільтр за ними відкидає цілі файли ще до читання (partition pruning). Тому дані партиціюють за колонками, якими найчастіше фільтрують.
why.en: Hive partitioning turns `key=value` path segments into virtual columns, and a filter on them skips whole files before reading (partition pruning). That is why data is partitioned by the columns most often used in filters.

#### 10

uk: Чим sensor в оркестраторі (Dagster або Airflow) відрізняється від schedule?
en: How does a sensor in an orchestrator (Dagster or Airflow) differ from a schedule?

- [ ] uk: Sensor стежить за якістю даних після кроку і зупиняє весь конвеєр, коли перевірка не проходить
  en: A sensor watches data quality after a step and stops the whole pipeline when a check fails
- [ ] uk: Sensor збирає метрики CPU і памʼяті workers, щоб оркестратор міг масштабувати кластер
  en: A sensor collects CPU and memory metrics of workers so the orchestrator can scale the cluster
- [x] uk: Sensor перевіряє зовнішню умову (нові файли, подію) і запускає роботу, коли вона справджується
  en: A sensor checks an external condition (new files, an event) and starts work when it holds
- [ ] uk: Sensor — це той самий schedule, лише заданий інтервалом у секундах замість cron-виразу
  en: A sensor is the same as a schedule, only defined by an interval in seconds instead of a cron expression

why.uk: Schedule запускає роботу за часом, навіть коли нових даних немає, а sensor — за станом світу: появою файлу в бакеті, оновленням таблиці чи зовнішньою подією. Щоб не обробляти ті самі файли вдруге, sensor зберігає cursor.
why.en: A schedule starts work by time, even when there is no new data, while a sensor starts it by the state of the world: a file appearing in a bucket, a table update or an external event. To avoid processing the same files twice, a sensor keeps a cursor.

#### 11

uk: В Airflow 3 задача `list_files()` повертає список з 40 шляхів, а далі викликається `parse.expand(path=list_files())`. Що відбувається?
en: In Airflow 3, the task `list_files()` returns a list of 40 paths, and then `parse.expand(path=list_files())` is called. What happens?

- [ ] uk: Одна задача `parse` отримує весь список і обробляє шляхи послідовно в циклі
  en: One `parse` task receives the whole list and processes the paths sequentially in a loop
- [x] uk: Під час виконання створюється 40 екземплярів `parse`, по одному на шлях, з окремими retries
  en: At runtime 40 `parse` instances are created, one per path, each with its own retries
- [ ] uk: Airflow під час парсингу DAG-файлу генерує 40 окремих задач і показує їх як статичні вузли графа
  en: Airflow generates 40 separate tasks while parsing the DAG file and shows them as static nodes
- [ ] uk: Список ділиться на стільки частин, скільки є workers, і кожен worker отримує одну частину
  en: The list is split into as many parts as there are workers, and each worker gets one part

why.uk: Dynamic task mapping розгортає задачу в mapped task instances під час виконання, коли вже відомий вихід upstream-задачі, тож кількість файлів не треба знати наперед. Кожен екземпляр має власний статус, логи й retries, тож збій одного файлу не перезапускає інші.
why.en: Dynamic task mapping expands a task into mapped task instances at runtime, once the upstream task's output is known, so the number of files need not be known in advance. Each instance has its own status, logs and retries, so a failure on one file does not rerun the others.

#### 12

uk: В Airflow 3 DAG оголошено з `schedule=[Asset("s3://kb/documents")]`. Коли він запуститься?
en: In Airflow 3 a DAG is declared with `schedule=[Asset("s3://kb/documents")]`. When will it run?

- [ ] uk: Коли scheduler, періодично опитуючи цей шлях у S3, помітить там нові чи змінені файли
  en: When the scheduler, periodically polling that S3 path, notices new or changed files there
- [x] uk: Коли успішно завершиться задача, що має цей asset в `outlets`, тобто оновила його
  en: When a task that lists this asset in its `outlets` completes successfully, marking it updated
- [ ] uk: Щодня за розкладом за замовчуванням, але лише якщо файли за цим шляхом змінилися
  en: Daily on the default schedule, but only if the files at that path have changed
- [ ] uk: Одразу після будь-якого запуску producer-DAG, навіть якщо його задачі впали
  en: Right after any run of the producer DAG, even if its tasks failed

why.uk: Airflow не зазирає в сам бакет: asset — це логічне імʼя, а подію оновлення створює успішне завершення задачі з цим asset в `outlets` (або виклик REST API); упала чи пропущена задача оновлення не дає. Тому producer має позначати asset лише тоді, коли дані записано повністю.
why.en: Airflow does not look into the bucket itself: an asset is a logical name, and the update event comes from a task with that asset in its `outlets` finishing successfully (or from the REST API); a failed or skipped task produces no update. So the producer should mark the asset only once the data is fully written.

#### 13

uk: Довідник на 5 тис. рядків не має колонки `updated_at`, а рядки в ньому видаляють фізично. Який спосіб завантаження найпростіший і коректний?
en: A 5k-row lookup table has no `updated_at` column, and rows in it are deleted physically. Which loading method is the simplest correct one?

- [x] uk: Full refresh: щоразу повністю перезаписувати цільову таблицю
  en: Full refresh: replace the whole target table on every run
- [ ] uk: Append нових рядків за зростанням `id`, бо він завжди лише збільшується
  en: Append new rows by increasing `id`, since it only ever goes up
- [ ] uk: Merge за primary key, який сам прибере рядки, видалені в джерелі
  en: Merge by primary key, which removes rows deleted in the source on its own
- [ ] uk: Інкрементальне завантаження з watermark за часом запуску конвеєра
  en: Incremental loading with a watermark on the pipeline's run time

why.uk: Без надійного cursor інкремент не побачить ні оновлень, ні видалень, а повне перечитування малої таблиці дешеве і завжди дає точну копію. Заміну роблять атомарно (staging-таблиця і перейменування в одній транзакції), щоб читачі не бачили порожньої таблиці.
why.en: Without a reliable cursor an increment sees neither updates nor deletes, while re-reading a small table in full is cheap and always gives an exact copy. The replacement is done atomically (a staging table and a rename in one transaction) so readers never see an empty table.

#### 14

uk: Consumer читає події з Kafka з гарантією at-least-once і пише їх у PostgreSQL. Яким має бути запис у ціль?
en: A consumer reads events from Kafka with at-least-once delivery and writes them to PostgreSQL. What should the write to the target be like?

- [ ] uk: Простий `INSERT` кожної події: at-least-once означає, що кожна подія приходить рівно один раз
  en: A plain `INSERT` of every event: at-least-once means every event arrives exactly once
- [ ] uk: Будь-який запис, якщо offset комітиться до обробки події, а не після неї
  en: Any kind of write, as long as the offset is committed before processing the event, not after
- [x] uk: Idempotent: upsert за ключем події, щоб повторна доставка не створила дубліката
  en: Idempotent: an upsert by event key, so a redelivery does not create a duplicate
- [ ] uk: Запис пакетами по 1000 подій, бо пакетний `INSERT` не може записати дублікат
  en: Batched writes of 1000 events, since a batched `INSERT` cannot write a duplicate

why.uk: At-least-once означає, що після збою подію можуть доставити ще раз, тож запис мусить бути idempotent (upsert або унікальний ключ). Коміт offset до обробки перетворює гарантію на at-most-once: consumer, що впав, втратить подію.
why.en: At-least-once means an event can be delivered again after a failure, so the write must be idempotent (an upsert or a unique key). Committing the offset before processing turns the guarantee into at-most-once: a consumer that crashes loses the event.

#### 15

uk: Що додає table format на кшталт Apache Iceberg або Delta Lake поверх Parquet-файлів в обʼєктному сховищі?
en: What does a table format such as Apache Iceberg or Delta Lake add on top of Parquet files in object storage?

- [ ] uk: Власний рядковий формат файлів, що замінює Parquet і дозволяє змінювати рядки на місці
  en: Its own row-based file format that replaces Parquet and allows updating rows in place
- [x] uk: Метадані таблиці: атомарні коміти, snapshots із time travel і контрольовану зміну схеми
  en: Table metadata: atomic commits, snapshots with time travel and controlled schema evolution
- [ ] uk: Серверний рушій запитів, без якого Parquet-файли не можна прочитати з DuckDB чи Spark
  en: A server query engine without which the Parquet files cannot be read from DuckDB or Spark
- [ ] uk: Автоматичну дедуплікацію рядків під час кожного запису, тож merge за ключем стає непотрібним
  en: Automatic deduplication of rows on every write, so a merge by key is no longer needed

why.uk: Сам каталог Parquet-файлів не знає, які файли складають узгоджену версію таблиці, тож читач може побачити напівзаписаний результат. Iceberg і Delta ведуть журнал метаданих: кожен запис — атомарний новий snapshot, можна читати попередні версії й безпечно змінювати схему, а дані лишаються в Parquet.
why.en: A plain directory of Parquet files does not know which files form a consistent version of the table, so a reader can see a half-written result. Iceberg and Delta keep a metadata log: every write is an atomic new snapshot, earlier versions can be read and the schema can evolve safely, while the data stays in Parquet.

### Quiz: advanced

#### 1

uk: Конвеєр embeddings запускається cron-ом щогодини о :00, а upstream-експорт документів інколи завершується о :10. Через це документи години то пропускаються, то читаються недописаними. Яке рішення найкраще?
en: The embedding pipeline runs by cron every hour at :00, while the upstream document export sometimes finishes at :10. As a result, the hour's documents are either skipped or read half-written. What is the best fix?

- [ ] uk: Перенести cron на :30, щоб мати 20 хвилин запасу після звичайного завершення експорту
  en: Move the cron to :30 so there is a 20-minute buffer after the usual finish time
- [x] uk: Запускати за завершенням upstream: asset-aware scheduling або sensor на маркер успіху
  en: Trigger on upstream completion: asset-aware scheduling or a sensor on a success marker
- [ ] uk: Запускати щохвилини, щоб жодне оновлення не загубилося, хоч як пізно завершиться експорт
  en: Run every minute so that no update is ever missed, however late the export finishes
- [ ] uk: Читати експорт під час запису і повторювати при помилках парсингу
  en: Read the export while it is being written and retry on parse errors

why.uk: Звʼязок через час крихкий: будь-яка затримка знову ламає його. Assets в Airflow 3 чи sensors у Dagster запускають споживача, коли producer успішно опублікував повний результат, а сам producer пише атомарно (тимчасовий файл і rename або маркер `_SUCCESS`).
why.en: Coupling through time is fragile: any delay breaks it again. Assets in Airflow 3 or sensors in Dagster start the consumer when the producer has successfully published a complete result, and the producer writes atomically (a temp file and rename, or a `_SUCCESS` marker).

#### 2

uk: Інкрементальне завантаження бере рядки з `updated_at > last_max`, але частина змін губиться: довгі транзакції комітять рядки з `updated_at`, меншим за вже збережений watermark. Що виправить проблему?
en: Incremental loading takes rows with `updated_at > last_max`, but some changes are lost: long transactions commit rows whose `updated_at` is lower than the already saved watermark. What fixes the problem?

- [ ] uk: Замінити умову на `updated_at >= last_max` і більше нічого не міняти
  en: Change the condition to `updated_at >= last_max` and change nothing else
- [ ] uk: Раз на місяць робити повне перезавантаження, щоб наздогнати все, що втратили інкременти
  en: Do a full reload once a month to catch up on whatever the increments have lost
- [ ] uk: Використати як cursor автоінкрементний `id` замість часу
  en: Use the auto-increment `id` as the cursor instead of the timestamp
- [x] uk: Перечитувати вікно нижче watermark з merge за ключем або перейти на CDC
  en: Re-read a lookback window below the watermark with merge by key, or switch to CDC

why.uk: Час у колонці — це не час коміту, тож рядок може стати видимим уже після того, як watermark пішов далі. Lookback-вікно з merge перечитує перекриття без дублікатів, а CDC (logical replication, Debezium) читає зміни з WAL у порядку комітів. `id` має ту саму проблему й не бачить оновлень.
why.en: The column's time is not the commit time, so a row can become visible after the watermark has moved on. A lookback window with merge re-reads the overlap without duplicates, while CDC (logical replication, Debezium) reads changes from the WAL in commit order. `id` has the same problem and does not see updates.

#### 3

uk: Після зміни embedding-моделі треба переобчислити 5M чанків, а пошук має працювати весь час. Як організувати цю роботу?
en: After an embedding model change, 5M chunks have to be re-embedded while search keeps working. How do you organise the work?

- [x] uk: Backfill по партиціях у нову версію індексу, потім перемкнути читання
  en: Backfill by partitions into a new index version, then switch reads over
- [ ] uk: Перезаписувати вектори в робочому індексі, щоб нова модель вводилася поступово
  en: Overwrite vectors in the live index so the new model rolls out gradually
- [ ] uk: Запустити одну велику задачу на всі чанки, щоб стан був в одному місці
  en: Run one large task over all chunks so the state lives in one place
- [ ] uk: Переобчислювати лише ті документи, які користувачі реально шукають
  en: Re-embed lazily only the documents that users actually search for

why.uk: Вектори двох моделей в одному індексі непорівнювані, тож змішування ламає пошук. Партиції дають retries і продовження після збою з дотриманням rate limits провайдера, а перемикання на готову версію індексу атомарне й дозволяє rollback.
why.en: Vectors from two models in one index are not comparable, so mixing them breaks search. Partitions give retries and resumption after a failure while respecting the provider's rate limits, and switching to a finished index version is atomic and allows rollback.

#### 4

uk: Команда парсить документи на GPU (30 хвилин на батч) прямо у workers Airflow і передає розпарсений текст між задачами через XCom. Metadata DB росте, scheduler сповільнюється. Як правильно?
en: A team parses documents on GPUs (30 minutes per batch) directly in Airflow workers and passes the parsed text between tasks via XCom. The metadata DB grows and the scheduler slows down. What is the right approach?

- [ ] uk: Збільшити metadata DB і дати scheduler більше ресурсів, щоб витримати додаткове навантаження
  en: Scale up the metadata DB and give the scheduler more resources to handle the extra load
- [ ] uk: Обʼєднати всі кроки в одну велику задачу, щоб дані взагалі не передавалися між задачами Airflow
  en: Merge all steps into one large task so that no data is ever passed between Airflow tasks
- [x] uk: Дані в обʼєктному сховищі, між задачами лише шляхи; важку роботу — в окремі контейнери
  en: Keep data in object storage and pass only paths; run heavy work in separate containers
- [ ] uk: Стискати текст перед записом у XCom, щоб він вміщався в ліміти розміру рядка metadata DB
  en: Compress the text before writing it to XCom so it stays under the metadata DB limits

why.uk: XCom зберігається в metadata DB і призначений для невеликих значень, а оркестратор має координувати роботу, а не виконувати важкі обчислення. Дані йдуть в S3 чи GCS, а GPU-кроки — у KubernetesPodOperator або окремий compute.
why.en: XCom is stored in the metadata DB and meant for small values, and the orchestrator should coordinate work rather than run heavy compute. Data goes to S3 or GCS, and GPU steps go to KubernetesPodOperator or separate compute.

#### 5

uk: Streaming-job щокілька секунд пише в S3 новий Parquet-файл з кількома сотнями рядків. За місяць запити DuckDB до цих даних стали дуже повільними. Що найімовірніше і що робити?
en: A streaming job writes a new Parquet file with a few hundred rows to S3 every few seconds. After a month, DuckDB queries over this data became very slow. What is most likely, and what do you do?

- [ ] uk: Parquet не підходить для streaming; перейти на CSV, який дописується в один файл без перезапису
  en: Parquet does not fit streaming; switch to CSV, which can be appended to one file without rewriting
- [ ] uk: DuckDB не розрахований на обʼєктне сховище; копіювати всі файли на локальний диск перед запитами
  en: DuckDB is not designed for object storage; copy all files to a local disk before querying
- [x] uk: Проблема дрібних файлів: накладні витрати на запити й метадані; компактувати у великі файли
  en: The small-files problem: per-file request and metadata overhead; compact into larger files
- [ ] uk: Забагато row groups у кожному файлі; зменшити розмір row group, щоб файли читалися швидше
  en: Too many row groups in each file; reduce the row group size so the files are read faster

why.uk: Кожен файл — це окремі HTTP-запити до S3 і читання footer, а крихітні файли погано стискаються й не дають пропускати дані за статистикою. Рішення — буферизувати запис або регулярно компактувати партиції (Iceberg і Delta мають для цього вбудовані операції).
why.en: Every file means separate HTTP requests to S3 and a footer read, and tiny files compress poorly and do not let the engine skip data by statistics. The fix is to buffer writes or regularly compact partitions (Iceberg and Delta have built-in operations for this).

#### 6

uk: Backfill за рік запустили як 365 денних партицій одночасно. Джерельна PostgreSQL перевантажилася, а embedding API почав повертати `429`. Як правильно?
en: A backfill for a year was launched as 365 daily partitions at once. The source PostgreSQL got overloaded, and the embedding API started returning `429`. What is the right approach?

- [x] uk: Обмежити паралельність (pools, concurrency limits) і додати retries з backoff на `429`
  en: Limit concurrency (pools, concurrency limits) and add retries with backoff on `429`
- [ ] uk: Обʼєднати рік в одну партицію, щоб запускалася лише одна задача і ніщо не конкурувало
  en: Merge the year into one partition so that only a single task runs and nothing competes
- [ ] uk: Запускати backfill лише вручну по одному дню, щоб людина стежила за кожним запуском
  en: Run the backfill only by hand, one day at a time, so a person watches every run
- [ ] uk: Вимкнути retries, щоб партиції, що впали, не створювали ще більше навантаження на джерело
  en: Disable retries so that failed partitions do not put even more load on the source

why.uk: Партиції потрібні, щоб керувати роботою, а не щоб запускати все разом: ліміт паралельності в Dagster чи Airflow тримає навантаження на джерело й API в межах їхніх квот. Одна гігантська партиція втрачає продовження з місця збою, а retries з backoff переживають тимчасові `429`.
why.en: Partitions exist to control the work, not to launch everything at once: a concurrency limit in Dagster or Airflow keeps the load on the source and the API within their quotas. One giant partition loses resumption from the point of failure, and retries with backoff survive transient `429`s.

#### 7

uk: Debezium читає зміни з PostgreSQL через logical replication slot. Connector не працював два дні, і на primary закінчується диск. Чому і що робити?
en: Debezium reads changes from PostgreSQL through a logical replication slot. The connector was down for two days, and the primary is running out of disk. Why, and what do you do?

- [ ] uk: Під час простою Debezium пише свої offsets у таблицю джерела; очистити її і перезапустити connector
  en: During downtime Debezium writes its offsets into a source table; truncate it and restart the connector
- [ ] uk: PostgreSQL дублює кожну зміну в окрему чергу для connector; збільшити диск, бо інших варіантів немає
  en: PostgreSQL duplicates every change into a queue for the connector; grow the disk, there is no other option
- [ ] uk: Logical replication вимикає autovacuum на час простою споживача; запустити `VACUUM FULL` на всіх таблицях
  en: Logical replication disables autovacuum while the consumer is down; run `VACUUM FULL` on all tables
- [x] uk: Slot утримує WAL, доки споживач його не прочитає; моніторити lag слота й обмежити `max_slot_wal_keep_size`
  en: The slot retains WAL until the consumer reads it; monitor slot lag and cap `max_slot_wal_keep_size`

why.uk: Replication slot гарантує, що жодна зміна не загубиться, тому PostgreSQL не видаляє WAL, поки слот не підтвердить прочитання. `max_slot_wal_keep_size` захищає primary, але слот, що перевищив ліміт, стає непридатним, і connector доведеться запускати заново з новим snapshot.
why.en: A replication slot guarantees that no change is lost, so PostgreSQL keeps WAL until the slot confirms it has been read. `max_slot_wal_keep_size` protects the primary, but a slot that exceeds the limit becomes unusable, and the connector has to start over with a new snapshot.

#### 8

uk: Подія потрапляє в денну партицію за часом події (`event_date`), а партицію матеріалізують о 00:30 наступного дня. Частина подій приходить із запізненням до двох днів, і дані в старих партиціях неповні. Яке рішення?
en: An event goes into a daily partition by its event time (`event_date`), and the partition is materialized at 00:30 the next day. Some events arrive up to two days late, and older partitions end up incomplete. What is the fix?

- [ ] uk: Відкидати запізнілі події, бо партиція вже матеріалізована і її не можна змінювати
  en: Drop late events, since the partition is already materialized and must not be changed
- [x] uk: Щоразу перематеріалізувати й останні кілька партицій (вікно запізнення) idempotent-перезаписом
  en: Re-materialize the last few partitions (the lateness window) on every run, idempotently
- [ ] uk: Записувати запізнілі події в поточну партицію, хоч їхній `event_date` і належить до іншого дня
  en: Write late events into the current partition, even though their `event_date` belongs to another day
- [ ] uk: Перенести матеріалізацію на тиждень пізніше, щоб гарантовано дочекатися всіх подій
  en: Move materialization a week later so that all events are guaranteed to have arrived

why.uk: Вікно перерахунку покриває відоме запізнення, а idempotent-перезапис партиції не створює дублікатів. Запис у чужу партицію ламає семантику `event_date`, а тижнева затримка шкодить свіжості й теж нічого не гарантує.
why.en: The recompute window covers the known lateness, and an idempotent partition overwrite creates no duplicates. Writing into another day's partition breaks the meaning of `event_date`, and a week's delay hurts freshness and still guarantees nothing.

#### 9

uk: Кілька паралельних consumers застосовують CDC-події до цільової таблиці через upsert за `id`. Інколи стара версія рядка перезаписує новішу. Як це виправити?
en: Several parallel consumers apply CDC events to a target table with upserts by `id`. Sometimes an older version of a row overwrites a newer one. How do you fix it?

- [x] uk: Партиціювати потік за ключем і робити upsert лише тоді, коли версія події (LSN) новіша за збережену
  en: Partition the stream by key and upsert only when the event's version (LSN) is newer than the stored one
- [ ] uk: Перейти з upsert на append, щоб жодна версія рядка не губилася, і брати останню за часом вставки
  en: Switch from upsert to append so no row version is lost, and take the latest one by insert time
- [ ] uk: Залишити один consumer на весь потік, бо паралельно обробляти CDC-події без втрати порядку неможливо в принципі
  en: Keep a single consumer for the whole stream, since parallel processing of CDC events is impossible in principle
- [ ] uk: Додати до upsert затримку в кілька секунд, щоб попередні події встигли застосуватися першими
  en: Add a delay of a few seconds to the upsert so that earlier events get applied first

why.uk: Порядок гарантовано лише в межах партиції (наприклад, у Kafka), тому події одного ключа мають іти в одну партицію. Умовний upsert за монотонною версією (LSN, номер версії) відкидає застарілі події навіть після повторної доставки, а час вставки відображає порядок обробки, а не порядок змін.
why.en: Order is guaranteed only within a partition (in Kafka, for example), so events for one key must go to one partition. A conditional upsert on a monotonic version (LSN, version number) rejects stale events even after redelivery, while insert time reflects processing order, not the order of changes.

#### 10

uk: Користувач вимагає видалити свої дані. Рядки видалили з Iceberg-таблиці, з якої будують чанки, але дані досі можна прочитати через time travel. Чого бракує?
en: A user requests deletion of their data. The rows were deleted from the Iceberg table that chunks are built from, but the data can still be read via time travel. What is missing?

- [ ] uk: Нічого: time travel доступний лише адміністраторам, тож формально дані вже видалено
  en: Nothing: time travel is available only to admins, so formally the data is already deleted
- [ ] uk: Видалити всю таблицю і завантажити її з джерела заново, бо інакше старі файли даних не прибрати
  en: Drop the whole table and reload it from the source, since there is no other way to get rid of old files
- [x] uk: Expire старих snapshots з видаленням файлів, а видалення пронести в чанки й векторний індекс
  en: Expire old snapshots and remove their files, and propagate the deletion to chunks and the vector index
- [ ] uk: Переобчислити embeddings для всіх документів, і старі дані зникнуть з усіх сховищ самі
  en: Re-embed all documents, and the old data will disappear from every store by itself

why.uk: Видалення в Iceberg чи Delta створює новий snapshot, а старі файли даних лишаються, доки snapshots не expire (у Delta — `VACUUM` після retention). Крім того, похідні дані (чанки, вектори, кеші) треба знайти за lineage і почистити за id документа.
why.en: A delete in Iceberg or Delta creates a new snapshot, while the old data files stay until the snapshots are expired (in Delta, `VACUUM` after the retention period). Derived data (chunks, vectors, caches) also has to be found through lineage and cleaned up by document id.

## Skill: document-parsing

uk: Парсинг документів
en: Document parsing
requires: python, llm-apis

### Description

uk: Витяг тексту і структури з PDF, HTML, Office-документів і сканів: текстовий шар проти скану, порядок читання та багатоколонкова верстка, заголовки, списки й таблиці. Інструменти (pypdf, PyMuPDF, pdfplumber, Docling, Unstructured, trafilatura), OCR через Tesseract, сучасні OCR/VLM-парсери (olmOCR, MinerU, PaddleOCR) і керовані сервіси (Mistral OCR, AWS Textract, Azure AI Document Intelligence), парсинг через vision LLM і вимірювання якості парсингу на еталонних даних.
en: Extracting text and structure from PDFs, HTML, Office documents and scans: text layer versus scan, reading order and multi-column layout, headings, lists and tables. Tools (pypdf, PyMuPDF, pdfplumber, Docling, Unstructured, trafilatura), OCR with Tesseract, modern OCR/VLM parsers (olmOCR, MinerU, PaddleOCR) and managed services (Mistral OCR, AWS Textract, Azure AI Document Intelligence), parsing with vision LLMs, and measuring parsing quality against ground truth.

### Sources

- [Docling documentation](https://docling-project.github.io/docling/)
- [PyMuPDF documentation](https://pymupdf.readthedocs.io/en/latest/)
- [pdfplumber](https://github.com/jsvine/pdfplumber)
- [Tesseract: Improving the quality of the output](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)
- [MinerU repository](https://github.com/opendatalab/MinerU)
- [Trafilatura documentation](https://trafilatura.readthedocs.io/en/latest/)
- [OmniDocBench: benchmarking document parsing (arXiv)](https://arxiv.org/abs/2412.07626)

### Tasks

- uk: Взяти 15 цифрових PDF з arXiv і 5 сканованих з Internet Archive, записати для кожної сторінки CSV (`file,page,chars,images,verdict`) за правилом на `page.get_text()` і `page.get_images()` у PyMuPDF і вивести точність проти ручної розмітки 30 сторінок.
  en: Take 15 digital PDFs from arXiv and 5 scanned ones from the Internet Archive, write a per-page CSV (`file,page,chars,images,verdict`) using a rule on PyMuPDF's `page.get_text()` and `page.get_images()`, and print the accuracy against hand labels for 30 pages.
- uk: Витягти текст однієї двоколонкової статті з arXiv через `get_text()` і через Docling у два `.md` і записати таблицю з 5+ місць (сторінка, що зламалося, чи правильно в Docling).
  en: Extract one two-column arXiv paper with `get_text()` and with Docling into two `.md` files, and record a table of 5+ spots (page, what broke, whether Docling got it right).
- uk: Витягти 5 таблиць з фінансових звітів через `extract_tables()` у pdfplumber і через Docling, порівняти точність на рівні клітинок з еталоном, складеним вручну, і окремо описати обʼєднані клітинки та багаторядкові заголовки.
  en: Extract 5 tables from financial reports with pdfplumber's `extract_tables()` and with Docling, compare cell-level accuracy against a hand-made ground truth, and separately describe merged cells and multi-row headers.
- uk: Відрендерити 10 сторінок цифрового PDF у PNG при 150 і 300 DPI (текстовий шар — еталон), розпізнати Tesseract з `--psm` 3, 4 і 6 і вивести таблицю (DPI, psm, середній CER через `jiwer`).
  en: Render 10 pages of a digital PDF to PNG at 150 and 300 DPI (the text layer is the reference), OCR them with Tesseract at `--psm` 3, 4 and 6, and print a table (DPI, psm, mean CER via `jiwer`).
- uk: Завантажити по 10 статей з 5 новинних або блог-сайтів, витягти текст trafilatura і `get_text()` з BeautifulSoup і для кожного інструмента вивести середню частку символів у рядках, що повторюються на ≥3 сторінках того самого сайту (proxy boilerplate).
  en: Download 10 articles from each of 5 news or blog sites, extract text with trafilatura and BeautifulSoup's `get_text()`, and print for each tool the mean share of characters in lines that repeat on ≥3 pages of the same site (a boilerplate proxy).
- uk: Розпарсити 10 сторінок з таблицями й форм через платний vision LLM (наприклад, `gpt-4.1-mini` або Claude, ~$0.5) у Markdown з таблицями у форматі GFM, порівняти з Docling за CER і точністю клітинок проти еталону з Task 3 і записати таблицю (сторінка, інструмент, CER, точність таблиць, $ і секунди на сторінку).
  en: Parse 10 table and form pages with a paid vision LLM (for example `gpt-4.1-mini` or Claude, ~$0.5) into Markdown with GFM tables, compare with Docling by CER and cell accuracy against the Task 3 ground truth, and record a table (page, tool, CER, table accuracy, $ and seconds per page).
- uk: Прогнати сторінки з Task 4 і Task 6 через MinerU на CPU або Mistral OCR API (платно, ~$0.02) і через Docling і записати таблицю (сторінка, парсер, CER, точність таблиць, помилки порядку читання, секунди та $ на сторінку) з позначкою програшного парсера на кожній сторінці.
  en: Run the pages from Task 4 and Task 6 through MinerU on CPU or the Mistral OCR API (paid, ~$0.02) and through Docling, and record a table (page, parser, CER, table accuracy, reading-order errors, seconds and $ per page) marking the losing parser on each page.

### Project

uk: Сервіс конвертації документів у структурований Markdown для RAG-ingestion: (1) приймає PDF (цифрові та скановані), DOCX і HTML і повертає Markdown та JSON із заголовками, таблицями й номерами сторінок для кожного блоку; (2) маршрутизує сторінки за правилами на профілі сторінки (кількість символів тексту, частка зображень, ознаки таблиць і колонок): з текстовим шаром — у PyMuPDF, скани — в Tesseract OCR, складні (таблиці, кілька колонок, форми) — у vision LLM, і логує для кожної сторінки обраний маршрут та ознаку, що його визначила; (3) eval-набір з 30+ сторінок з еталоном, взятих з L2-задач (статті arXiv, скани з Internet Archive, таблиці фінансових звітів із Task 3), виводить таблицю (маршрут, сторінки, CER, точність клітинок таблиць, помилки порядку читання), і CI падає, коли метрика не досягає порогів з конфігу; (4) пошкоджений або захищений паролем файл отримує явний статус помилки і не зупиняє обробку батча. (Платний API, ~$0.5 за повний eval-прогін.)
en: A document-to-structured-Markdown service for RAG ingestion: (1) it accepts PDFs (digital and scanned), DOCX and HTML and returns Markdown and JSON with headings, tables and the page number of every block; (2) it routes pages by rules on the page profile (text characters, image coverage, table and column signals): pages with a text layer go to PyMuPDF, scans to Tesseract OCR, hard pages (tables, multi-column, forms) to a vision LLM, and the chosen route and the signal that decided it are logged per page; (3) an eval set of 30+ pages with ground truth, taken from the L2 tasks (arXiv papers, Internet Archive scans, the financial-report tables from Task 3), reports a table (route, pages, CER, table cell accuracy, reading-order errors), and CI fails when a metric misses the thresholds in the config; (4) a corrupted or password-protected file gets an explicit error status and does not stop the batch. (Paid API, ~$0.5 per full eval run.)

### Quiz: basic

#### 1

uk: `page.get_text()` повертає порожній рядок для сторінки PDF, на якій текст добре видно. Яка найімовірніша причина?
en: `page.get_text()` returns an empty string for a PDF page where text is clearly visible. What is the most likely cause?

- [ ] uk: PDF використовує вбудований шрифт, який Python не вміє декодувати в текст
  en: The PDF uses an embedded font that Python cannot decode into text
- [x] uk: Сторінка — скановане зображення без текстового шару, потрібен OCR
  en: The page is a scanned image without a text layer, so OCR is needed
- [ ] uk: Текст надто дрібний, щоб бібліотека його помітила
  en: The text is too small for the library to notice
- [ ] uk: Бібліотека читає лише першу сторінку документа, якщо не вказати інше
  en: The library reads only the first page of a document unless told otherwise

why.uk: Текстові бібліотеки читають текстовий шар PDF; у скані є лише картинка, тож витягати нічого. Таку сторінку треба розпізнати через OCR або vision-модель.
why.en: Text libraries read the PDF's text layer; a scan contains only an image, so there is nothing to extract. Such a page has to be recognised with OCR or a vision model.

#### 2

uk: Чому простий витяг тексту з двоколонкової статті часто дає переплутані рядки?
en: Why does naive text extraction from a two-column paper often produce jumbled lines?

- [ ] uk: PDF зберігає кожну колонку в окремому потоці, який читається у зворотному порядку
  en: A PDF keeps each column in a separate stream that is read in reverse order
- [ ] uk: Екстрактори пропускають кожен другий рядок у багатоколонковій верстці
  en: Extractors drop every second line in a multi-column layout
- [ ] uk: Кожна колонка має інше кодування тексту, і ці кодування змішуються при читанні
  en: Each column uses a different text encoding, and the encodings get mixed up when read
- [x] uk: PDF зберігає текст із координатами, а не порядок читання, тож його треба відновлювати
  en: A PDF stores text with coordinates, not reading order, so the order must be reconstructed

why.uk: PDF — формат для друку: він описує, де намалювати символи, а не логічний потік тексту. Layout-aware парсери (Docling, моделі layout analysis) визначають блоки та колонки й відновлюють порядок читання.
why.en: PDF is a print format: it describes where to draw glyphs, not the logical flow of text. Layout-aware parsers (Docling, layout analysis models) detect blocks and columns and reconstruct the reading order.

#### 3

uk: Що насамперед робить trafilatura?
en: What does trafilatura primarily do?

- [x] uk: Витягає основний текст і метадані вебсторінки, відкидаючи boilerplate
  en: Extracts a web page's main text and metadata, dropping boilerplate
- [ ] uk: Рендерить JavaScript-сторінки в headless-браузері перед тим, як їх парсити
  en: Renders JavaScript-heavy pages in a headless browser before parsing them
- [ ] uk: Конвертує HTML-таблиці у файли Excel зі збереженням усього форматування
  en: Converts HTML tables into Excel files with their formatting preserved
- [ ] uk: Перекладає вебсторінки англійською перед витягом їхнього основного тексту
  en: Translates web pages into English before extracting their main text

why.uk: trafilatura працює з уже отриманим HTML: знаходить основний вміст, прибирає меню, футери й рекламу та витягає метадані (заголовок, автор, дата). Для сторінок, що будуються JavaScript-ом, HTML спершу рендерять окремим інструментом.
why.en: trafilatura works on HTML you already have: it finds the main content, removes menus, footers and ads, and extracts metadata (title, author, date). For pages built by JavaScript, the HTML is rendered first with a separate tool.

#### 4

uk: Яку роздільність сканів зазвичай рекомендують для Tesseract?
en: What scan resolution is usually recommended for Tesseract?

- [ ] uk: 72 DPI, як на екрані, щоб розпізнавання працювало помітно швидше
  en: 72 DPI, as on screen, so that recognition runs noticeably faster
- [ ] uk: 1200 DPI, бо більше пікселів завжди підвищує точність розпізнавання
  en: 1200 DPI, because more pixels always improve recognition accuracy
- [x] uk: Близько 300 DPI: при меншій роздільності точність помітно падає
  en: About 300 DPI: at lower resolution accuracy drops noticeably
- [ ] uk: DPI взагалі не важливий, значення має лише глибина кольору скану
  en: DPI does not matter at all; only the colour depth of the scan does

why.uk: Документація Tesseract рекомендує щонайменше 300 DPI: при дрібних символах точність різко падає. Надмірна роздільність не допомагає і лише сповільнює обробку; важливіші бінаризація, вирівнювання нахилу та правильний `--psm`.
why.en: The Tesseract docs recommend at least 300 DPI: with small glyphs accuracy drops sharply. Excessive resolution does not help and only slows processing; binarisation, deskewing and the right `--psm` matter more.

#### 5

uk: Навіщо перетворювати документи на Markdown або структурований JSON, а не на плоский текст, перед chunking?
en: Why convert documents into Markdown or structured JSON rather than plain text before chunking?

- [ ] uk: Markdown завжди займає менше токенів, ніж той самий плоский текст, у будь-якій моделі й tokenizer
  en: Markdown always takes fewer tokens than the same plain text, in any model and tokenizer
- [ ] uk: LLM не вміють читати плоский текст без розмітки
  en: LLMs cannot read plain text without markup
- [x] uk: Зберігаються заголовки, списки й таблиці, тож chunking і цитати спираються на структуру
  en: Headings, lists and tables survive, so chunking and citations can rely on structure
- [ ] uk: Markdown зберігає номери сторінок прямо в тексті, тож окремі метадані сторінок стають непотрібні
  en: Markdown keeps page numbers inline in the text, which removes the need for separate metadata

why.uk: Плоский текст втрачає межі розділів і рядки таблиць. Структурований вихід дає змогу різати за заголовками, тримати таблицю цілою і вказувати в цитаті розділ і сторінку, які все одно зберігають у метаданих.
why.en: Plain text loses section boundaries and table rows. Structured output lets you split at headings, keep a table whole, and point a citation to a section and page, which are still stored in metadata.

#### 6

uk: Що таке CER у оцінюванні OCR і парсингу?
en: What is CER in evaluating OCR and parsing?

- [ ] uk: Частка документів у батчі, на яких парсер кинув виняток або впав за таймаутом
  en: The share of documents in a batch on which the parser raised an exception or timed out
- [x] uk: Character error rate: кількість правок до еталону, поділена на його довжину
  en: Character error rate: edits needed to reach the reference, divided by its length
- [ ] uk: Ступінь стиснення витягнутого тексту відносно розміру вихідного файлу документа
  en: The compression ratio of the extracted text relative to the size of the source file
- [ ] uk: Частка сторінок у батчі без текстового шару, які через це довелося пропускати через OCR
  en: The share of pages in a batch that had no text layer and therefore had to go through OCR

why.uk: CER рахує вставки, видалення та заміни символів (відстань Левенштейна) відносно довжини еталонного тексту. Для таблиць і порядку читання потрібні окремі метрики, бо CER їх майже не бачить.
why.en: CER counts character insertions, deletions and substitutions (Levenshtein distance) relative to the reference text length. Tables and reading order need separate metrics, because CER barely sees them.

#### 7

uk: Tesseract з налаштуваннями за замовчуванням погано розпізнає вирізаний фрагмент, на якому лише один рядок тексту (номер рахунку). Що змінити насамперед?
en: Tesseract with default settings poorly recognises a cropped image that holds a single line of text (an invoice number). What do you change first?

- [ ] uk: Перемкнути `--oem` на legacy-рушій, бо LSTM-рушій не працює з одиночними рядками
  en: Switch `--oem` to the legacy engine, because the LSTM engine does not handle single lines
- [ ] uk: Зменшити зображення до 72 DPI, щоб рядок займав менше пікселів і мав менше шуму
  en: Downscale the image to 72 DPI so the line takes fewer pixels and carries less noise
- [x] uk: Задати `--psm 7`, щоб Tesseract розглядав зображення як один рядок тексту
  en: Set `--psm 7` so Tesseract treats the image as a single line of text
- [ ] uk: Додати `-l osd`, щоб Tesseract спершу визначив мову цього рядка
  en: Add `-l osd` so Tesseract first detects the language of the line

why.uk: Режим за замовчуванням (`--psm 3`) шукає на сторінці блоки й колонки, і на маленькому фрагменті цей аналіз верстки помиляється. `--psm 7` (один рядок) чи `--psm 6` (один блок) пропускають сегментацію сторінки; `osd` визначає орієнтацію і писемність, а не мову.
why.en: The default mode (`--psm 3`) looks for blocks and columns on a page, and on a small crop this layout analysis goes wrong. `--psm 7` (one line) or `--psm 6` (one block) skip page segmentation; `osd` detects orientation and script, not language.

#### 8

uk: Українські скани з англійськими термінами розпізнали командою `tesseract page.png out` без параметрів, і кирилиця перетворилася на латинське сміття. Що виправить ситуацію?
en: Ukrainian scans with English terms were recognised with `tesseract page.png out` without options, and the Cyrillic text turned into Latin garbage. What fixes it?

- [x] uk: Указати мови `-l ukr+eng` і встановити traineddata для української
  en: Specify the languages `-l ukr+eng` and install the Ukrainian traineddata
- [ ] uk: Перетворити скан на чорно-білий, бо колір заважає розпізнавати кирилицю
  en: Convert the scan to black and white, because colour hinders recognising Cyrillic
- [ ] uk: Перекодувати вихідний файл з UTF-8 у Windows-1251 після розпізнавання
  en: Re-encode the output file from UTF-8 to Windows-1251 after recognition
- [ ] uk: Підняти роздільність скану до 1200 DPI, щоб кирилиця стала чіткішою
  en: Raise the scan resolution to 1200 DPI so the Cyrillic glyphs become sharper

why.uk: Без `-l` Tesseract використовує модель `eng` і бачить латиницю навіть там, де її немає. Мовна модель визначає набір символів і словник, тож для змішаних документів указують кілька мов через `+`.
why.en: Without `-l`, Tesseract uses the `eng` model and sees Latin letters even where there are none. The language model defines the character set and dictionary, so mixed documents list several languages joined with `+`.

#### 9

uk: `get_text()` повертає для цифрового PDF рядки з випадкових символів, хоча на екрані текст читається нормально. Яка найімовірніша причина?
en: For a digital PDF, `get_text()` returns strings of random characters, although the text reads fine on screen. What is the most likely cause?

- [ ] uk: Сторінка — скан без текстового шару, і бібліотека повертає шум замість порожнього рядка
  en: The page is a scan without a text layer, and the library returns noise instead of an empty string
- [ ] uk: Бібліотека читає файл у неправильному кодуванні, тож треба передати `encoding="utf-8"`
  en: The library reads the file in the wrong encoding, so `encoding="utf-8"` must be passed
- [ ] uk: Документ зашифрований паролем, тому текст повертається в зашифрованому вигляді
  en: The document is password-encrypted, so the text comes back in encrypted form
- [x] uk: Шрифти не мають мапінгу гліфів у Unicode (ToUnicode), тож коди не стають літерами
  en: The fonts lack a glyph-to-Unicode mapping (ToUnicode), so glyph codes do not become letters

why.uk: PDF малює гліфи за кодами шрифту, а для витягу тексту потрібна таблиця відповідності цих кодів символам Unicode; без неї бібліотека бачить лише коди. Такі сторінки виявляють перевіркою якості тексту (частка словникових слів) і відправляють в OCR.
why.en: A PDF draws glyphs by font codes, and text extraction needs a table mapping those codes to Unicode characters; without it the library sees only codes. Such pages are detected by a text-quality check (the share of dictionary words) and sent to OCR.

#### 10

uk: У тексті, витягнутому з PDF, слова розірвані на кінцях рядків: `інфор-\nмація`. Чому це варто виправити перед chunking і embeddings?
en: Text extracted from a PDF has words split at line ends: `infor-\nmation`. Why fix this before chunking and embedding?

- [ ] uk: Переноси ламають Markdown-розмітку, і splitter відмовляється різати такий текст
  en: Hyphenation breaks the Markdown markup, and the splitter then refuses to cut such text
- [x] uk: Розірване слово не збігається із запитом у BM25 і гірше передається в embedding
  en: A split word does not match the query in BM25 and is captured worse by the embedding
- [ ] uk: Символ `-` у тексті змушує tokenizer повертати помилку для всього документа
  en: The `-` character makes the tokenizer return an error for the whole document
- [ ] uk: Переноси додають лише кілька символів і ніяк не впливають на пошук
  en: Hyphenation adds only a few characters and does not affect search at all

why.uk: Пошук за ключовими словами шукає `інформація`, а в індексі є `інфор` і `мація`, тож збіг губиться; embedding теж бачить два уламки замість слова. Переноси склеюють обережно: дефіси в словах на кшталт `state-of-the-art` мають лишитися.
why.en: Keyword search looks for `information`, while the index holds `infor` and `mation`, so the match is lost; the embedding also sees two fragments instead of a word. Hyphens are joined carefully: those in words such as `state-of-the-art` must stay.

#### 11

uk: Що Docling робить з PDF понад простий витяг текстового шару?
en: What does Docling do with a PDF beyond plain text-layer extraction?

- [x] uk: Моделями розбирає верстку й таблиці та дає DoclingDocument з експортом у Markdown і JSON
  en: Runs layout and table-structure models; builds a DoclingDocument for Markdown/JSON export
- [ ] uk: Надсилає кожну сторінку у хмарний vision LLM і повертає його відповідь як Markdown
  en: Sends every page to a cloud vision LLM and returns its answer as Markdown
- [ ] uk: Лише прибирає колонтитули й номери сторінок з тексту від pypdf, не змінюючи решти виходу
  en: Only removes headers and footers from the text returned by pypdf, leaving the rest unchanged
- [ ] uk: Перетворює PDF на зображення і завжди розпізнає всі сторінки через Tesseract
  en: Converts the PDF into images and always OCRs every page with Tesseract

why.uk: Docling локально запускає моделі layout analysis (блоки, заголовки, порядок читання) і розпізнавання структури таблиць, а результат зберігає в єдиній моделі документа DoclingDocument. OCR застосовують до растрових ділянок, а VLM-pipeline — опція, а не режим за замовчуванням.
why.en: Docling runs layout analysis models (blocks, headings, reading order) and table structure recognition locally, and stores the result in a single document model, DoclingDocument. OCR is applied to raster regions, and the VLM pipeline is an option, not the default mode.

#### 12

uk: Що повертає `partition()` з бібліотеки Unstructured?
en: What does `partition()` from the Unstructured library return?

- [ ] uk: Один рядок з усім текстом документа, без жодної структури, типів чи метаданих
  en: One string with the whole document's text, without any structure, types or metadata
- [ ] uk: Готові чанки фіксованого розміру в токенах разом з уже обчисленими для кожного embeddings
  en: Ready chunks of a fixed token size together with embeddings already computed for them
- [x] uk: Список типізованих елементів (`Title`, `Table`...) з метаданими на кшталт номера сторінки
  en: A list of typed elements (`Title`, `Table`...) with metadata such as the page number
- [ ] uk: Словник, де ключі — номери сторінок, а значення — зображення цих сторінок
  en: A dictionary whose keys are page numbers and whose values are images of those pages

why.uk: `partition()` визначає тип файлу і розбиває документ на елементи з категоріями (`Title`, `NarrativeText`, `ListItem`, `Table`) та метаданими (сторінка, файл, мова). Далі їх можна різати за структурою (`chunk_by_title`), а embeddings рахують окремим кроком.
why.en: `partition()` detects the file type and splits the document into elements with categories (`Title`, `NarrativeText`, `ListItem`, `Table`) and metadata (page, file, language). They can then be chunked by structure (`chunk_by_title`), and embeddings are computed in a separate step.

#### 13

uk: `extract_tables()` у pdfplumber з налаштуваннями за замовчуванням не знаходить таблицю у звіті, де колонки вирівняні пробілами, а ліній сітки немає. Що спробувати?
en: pdfplumber's `extract_tables()` with default settings finds no table in a report where columns are aligned by whitespace and there are no grid lines. What do you try?

- [ ] uk: Підняти роздільність рендерингу сторінки, щоб pdfplumber побачив тонкі лінії
  en: Raise the page rendering resolution so that pdfplumber can see thin lines
- [ ] uk: Спершу розпізнати сторінку через OCR, бо таблиці без ліній завжди є зображеннями
  en: OCR the page first, because tables without lines are always images
- [ ] uk: Обрізати сторінку через `crop()` до області таблиці, бо defaults шукають таблиці лише на всій сторінці
  en: Crop the page with `crop()` to the table area, since the defaults only search the whole page
- [x] uk: Стратегію `"text"` у `table_settings`: межі колонок за вирівнюванням слів, а не за лініями
  en: The `"text"` strategy in `table_settings`: column edges from word alignment, not from lines

why.uk: За замовчуванням pdfplumber будує таблицю з намальованих ліній і прямокутників (стратегія `"lines"`), тож таблиця без сітки для нього невидима. Стратегія `"text"` виводить межі з вирівнювання слів; для складних випадків краще працюють моделі структури таблиць (наприклад, у Docling).
why.en: By default pdfplumber builds tables from drawn lines and rectangles (the `"lines"` strategy), so a table without a grid is invisible to it. The `"text"` strategy infers edges from word alignment; for hard cases table structure models (for example, in Docling) work better.

#### 14

uk: Чому структуру (заголовки, списки, таблиці) з DOCX зазвичай витягти простіше, ніж з PDF?
en: Why is structure (headings, lists, tables) usually easier to extract from DOCX than from PDF?

- [ ] uk: DOCX завжди менший за PDF, тож парсер встигає проаналізувати його повніше й точніше
  en: DOCX is always smaller than PDF, so the parser has time to analyse it more fully
- [x] uk: DOCX — це XML з абзацами, стилями заголовків і таблицями, а не координати гліфів
  en: DOCX is XML with paragraphs, heading styles and tables, not glyph coordinates
- [ ] uk: DOCX зберігає готову Markdown-версію документа поряд з основним вмістом
  en: DOCX stores a ready Markdown version of the document next to the main content
- [ ] uk: Word вбудовує в DOCX текстовий шар OCR, тож розпізнавання вже виконане
  en: Word embeds an OCR text layer in DOCX, so recognition has already been done

why.uk: DOCX (Office Open XML) зберігає логічну структуру: абзаци зі стилями на кшталт `Heading 1`, списки, таблиці з рядками й клітинками, тож відновлювати верстку не треба. Пастки інші: «заголовки», зроблені жирним шрифтом замість стилю, і вміст у колонтитулах, виносках чи текстових полях.
why.en: DOCX (Office Open XML) stores the logical structure: paragraphs with styles such as `Heading 1`, lists, tables with rows and cells, so there is no layout to reconstruct. The pitfalls are different: "headings" made with bold text instead of a style, and content in headers, footnotes or text boxes.

#### 15

uk: Навіщо зберігати для кожного розпарсеного блоку номер сторінки й bounding box (bbox)?
en: Why store the page number and bounding box (bbox) of every parsed block?

- [ ] uk: Без bbox LLM не зможе прочитати текст чанка, коли він потрапить у контекст
  en: Without a bbox, the LLM cannot read the chunk's text once it reaches the context
- [ ] uk: Bbox замінює embeddings: пошук іде за координатами блоків на сторінці
  en: The bbox replaces embeddings: search runs on the block coordinates on the page
- [x] uk: Щоб цитата вела до місця в оригіналі й щоб налагоджувати помилки парсера
  en: So a citation leads to the spot in the original, and to debug parser errors
- [ ] uk: Bbox потрібен, щоб стиснути PDF перед збереженням в обʼєктному сховищі
  en: The bbox is needed to compress the PDF before storing it in object storage

why.uk: Відповідь RAG може послатися на конкретну сторінку й підсвітити блок у PDF, а при помилці одразу видно, що саме парсер витяг з цієї області. Ці метадані зберігають разом із чанком у vector store.
why.en: A RAG answer can link to a specific page and highlight the block in the PDF, and on an error you can see right away what the parser extracted from that area. This metadata is stored with the chunk in the vector store.

### Quiz: advanced

#### 1

uk: Корпус — 2M сторінок, переважно цифрові PDF, близько 5% сканів і складних таблиць. Vision LLM на кожній сторінці дає найкращу якість, але дорогий і повільний. Яка стратегія розумна?
en: The corpus is 2M pages, mostly digital PDFs, with about 5% scans and complex tables. A vision LLM on every page gives the best quality but is expensive and slow. What strategy is sensible?

- [ ] uk: Пропустити всі сторінки через vision LLM, щоб якість була однаковою по всьому корпусу
  en: Run every page through a vision LLM so that quality is uniform across the corpus
- [ ] uk: Лише швидкий текстовий парсер: RAG усе одно терпить шум
  en: Use only a fast text parser: RAG tolerates noise anyway
- [ ] uk: Розпізнати всі сторінки через Tesseract, щоб мати один передбачуваний конвеєр
  en: OCR every page with Tesseract for one predictable pipeline across all pages
- [x] uk: Маршрутизувати посторінково: швидкий парсер для текстового шару, OCR чи VLM лише для складних
  en: Route per page: a fast parser for the text layer, OCR or a VLM only for hard pages

why.uk: Для цифрових сторінок текстовий шар точніший і в тисячі разів дешевший за VLM, а OCR цифрового PDF лише додає помилок. Класифікатор сторінок (немає тексту, таблиці, низька впевненість) відправляє на дорогий шлях лише малу частку.
why.en: For digital pages the text layer is more accurate and thousands of times cheaper than a VLM, and OCR on a digital PDF only adds errors. A page classifier (no text, tables, low confidence) sends only a small share down the expensive path.

#### 2

uk: Парсинг сканованих рахунків через vision LLM інколи повертає правдоподібні суми, яких немає на сторінці. У чому ризик і як його контролювати?
en: Parsing scanned invoices with a vision LLM sometimes returns plausible amounts that are not on the page. What is the risk, and how do you control it?

- [x] uk: Галюцинації; звіряти з текстом OCR і сумами, розбіжності — на ручну перевірку
  en: Hallucination; cross-check against OCR text and totals, send mismatches to review
- [ ] uk: Низька роздільність; завжди збільшувати зображення сторінок учетверо перед відправкою в модель
  en: Low resolution; always upscale page images fourfold before sending them to the model
- [ ] uk: Висока temperature; з temperature 0 модель не може вигадати значення, яких немає на сторінці
  en: High temperature; at temperature 0 the model cannot invent values that are not on the page
- [ ] uk: Неправильний формат; JSON mode повністю прибирає проблему
  en: Wrong format; JSON mode removes the problem completely

why.uk: Класичний OCR помиляється помітно (сміттєві символи), а генеративна модель — гладко й правдоподібно, тому такі помилки важче побачити. Перевірки узгодженості (сума рядків дорівнює total, значення є в тексті OCR) ловлять їх; temperature і формат виходу проти цього не захищають.
why.en: Classic OCR fails visibly (garbage characters), while a generative model fails fluently and plausibly, so its errors are harder to spot. Consistency checks (line items sum to the total, values appear in the OCR text) catch them; temperature and output format do not protect against this.

#### 3

uk: Команда обирає PDF-бібліотеку для комерційного SaaS із закритим кодом і схиляється до PyMuPDF. Що треба перевірити насамперед?
en: A team is choosing a PDF library for a closed-source commercial SaaS and leans towards PyMuPDF. What must be checked first?

- [ ] uk: Лише швидкість, бо всі PDF-бібліотеки мають permissive-ліцензії
  en: Only speed, because all PDF libraries have permissive licences
- [ ] uk: Лише підтримку потрібної версії Python
  en: Only support for the required Python version
- [x] uk: Ліцензію: PyMuPDF доступний під AGPL або комерційною ліцензією
  en: The licence: PyMuPDF is available under AGPL or a commercial licence
- [ ] uk: Чи є бібліотека на PyPI, бо це гарантує ліцензію MIT
  en: Whether the library is on PyPI, as that guarantees an MIT licence

why.uk: AGPL вимагає відкрити код і для мережевих сервісів, тож для закритого продукту потрібна комерційна ліцензія Artifex або інша бібліотека (pypdf, pdfplumber, Docling мають permissive-ліцензії). Ліцензії залежностей перевіряють до вибору, а не перед релізом.
why.en: AGPL requires releasing source code even for network services, so a closed product needs a commercial Artifex licence or another library (pypdf, pdfplumber and Docling have permissive licences). Dependency licences are checked before choosing, not right before release.

#### 4

uk: Нова версія Docling змінює вихід для 8% документів, а від нього залежать чанки та embeddings. Як оновлюватися?
en: A new Docling version changes the output for 8% of documents, and chunks and embeddings depend on it. How do you upgrade?

- [ ] uk: Оновити одразу й перепарсити все, бо новіші версії завжди кращі
  en: Upgrade right away and re-parse everything, since newer versions are always better
- [x] uk: Зафіксувати версію, порівняти на eval-наборі й переобробити контрольовано
  en: Pin the version, compare on the eval set, then reprocess in a controlled way
- [ ] uk: Ніколи не оновлювати парсер, щоб індекс не змінювався несподівано
  en: Never upgrade the parser so the index never changes unexpectedly
- [ ] uk: Тихо оновити парсер і застосовувати нову версію лише до нових документів
  en: Upgrade the parser quietly and apply the new version only to new documents

why.uk: Парсер — частина даних: зміна його виходу змінює чанки, embeddings і відповіді. Версія парсера в метаданих і порівняння на еталоні показують, чи це покращення, а контрольований reprocess не лишає індекс у змішаному стані.
why.en: The parser is part of the data: a change in its output changes chunks, embeddings and answers. The parser version in metadata and a comparison on the ground truth show whether it is an improvement, and a controlled reprocess does not leave the index in a mixed state.

#### 5

uk: Eval парсера показує низький середній CER на 300 сторінках, але відповіді RAG про цифри з таблиць часто хибні. Що змінити в оцінюванні?
en: The parser eval shows a low average CER on 300 pages, but RAG answers about numbers from tables are often wrong. What do you change in the evaluation?

- [ ] uk: Посилити поріг CER у CI, бо низький середній CER означає, що всі таблиці теж розпарсені достатньо добре
  en: Tighten the CER threshold in CI, since a low average CER means all tables are parsed well enough too
- [x] uk: Окремі метрики за типами елементів: для таблиць структурну (наприклад, TEDS), для тексту CER
  en: Separate metrics per element type: a structural one for tables (such as TEDS), CER for text
- [ ] uk: Замінити CER на WER, бо помилки в числах краще видно на рівні слів
  en: Replace CER with WER, since errors in numbers are easier to see at word level
- [ ] uk: Оцінювати лише кінцеві відповіді RAG, бо метрики парсингу не повʼязані з якістю відповідей
  en: Evaluate only the final RAG answers, since parsing metrics are unrelated to answer quality

why.uk: Таблиці — мала частка символів, тож зсунуті клітинки чи злиті колонки майже не змінюють середній CER. TEDS порівнює дерево таблиці (рядки, колонки, клітинки) з еталоном, так таблиці оцінюють і бенчмарки на кшталт OmniDocBench; метрики за типами елементів показують, що саме зламалося.
why.en: Tables are a small share of characters, so shifted cells or merged columns barely change the average CER. TEDS compares the table's tree (rows, columns, cells) with the ground truth, which is how benchmarks such as OmniDocBench score tables; per-element-type metrics show exactly what broke.

#### 6

uk: Корпус — тисячі PDF від різних організацій, і в кожної свої колонтитули. Як прибирати їх без ручних правил для кожного шаблону?
en: The corpus has thousands of PDFs from different organisations, each with its own headers and footers. How do you remove them without manual rules per template?

- [ ] uk: Видаляти перший і останній рядок кожної сторінки, бо колонтитули завжди займають саме їх
  en: Drop the first and last line of every page, since headers and footers always occupy exactly those
- [ ] uk: Видаляти рядки, коротші за 50 символів, бо колонтитули майже завжди короткі
  en: Drop lines shorter than 50 characters, since headers and footers are almost always short
- [ ] uk: Залишити їх: embedding-модель сама навчиться ігнорувати текст, що повторюється на багатьох сторінках
  en: Keep them: the embedding model learns by itself to ignore text that repeats across pages
- [x] uk: Класи page header/footer з layout-моделі або рядки, що повторюються в тій самій зоні сторінок
  en: Page header/footer classes from a layout model, or lines repeating in the same zone across pages

why.uk: Колонтитул — текст, що зʼявляється в однаковому місці на багатьох сторінках, часто з номером сторінки, який при порівнянні нормалізують. Layout-моделі (наприклад, у Docling) прямо класифікують такі блоки, а правила «перший рядок» чи «короткий рядок» зрізають і заголовки розділів.
why.en: A header or footer is text that appears in the same place on many pages, often with a page number that is normalised before comparing. Layout models (for example, in Docling) classify such blocks directly, while "first line" or "short line" rules also cut section headings.

#### 7

uk: Router відправляє сторінки з текстовим шаром у швидкий парсер, а без нього — в OCR. Частина сканів приходить уже «searchable» з невидимим шаром старого OCR, повним помилок, і цей текст іде в індекс. Як виправити маршрутизацію?
en: A router sends pages with a text layer to a fast parser and pages without one to OCR. Some scans arrive already "searchable", with an invisible layer from an old OCR full of errors, and that text goes into the index. How do you fix the routing?

- [x] uk: Перевіряти якість шару (словникові слова, невидимий текст над зображенням), погані — на OCR
  en: Check the layer's quality (dictionary words, invisible text over an image); re-OCR bad pages
- [ ] uk: Розпізнавати через OCR усі сторінки без винятку, щоб не довіряти жодному текстовому шару
  en: OCR every page without exception, so that no text layer is ever trusted
- [ ] uk: Відкидати всі searchable PDF, бо їхній текстовий шар ненадійний за визначенням
  en: Reject all searchable PDFs, since their text layer is unreliable by definition
- [ ] uk: Пропускати такі сторінки через той самий парсер удруге і брати довший із двох отриманих результатів
  en: Run such pages through the same parser a second time and keep the longer of the two resulting outputs

why.uk: «Є текст» не означає «текст якісний»: OCR-шар зазвичай невидимий (render mode 3) і лежить над зображенням сторінки, тож такі сторінки легко помітити. Оцінка якості (словникові слова, сміттєві символи) спрямовує на повторний OCR лише погані сторінки, а OCR цифрових PDF лише додав би помилок.
why.en: "Has text" does not mean "good text": an OCR layer is usually invisible (render mode 3) and sits over the page image, so such pages are easy to spot. A quality score (dictionary words, garbage characters) sends only the bad pages to re-OCR, while OCR on digital PDFs would only add errors.

#### 8

uk: Документи парсять посторінково через VLM, кожна сторінка стає окремим Markdown-файлом, який потім ріжуть на чанки. Чанкам з початку сторінок часто бракує контексту: розділ почався на попередній сторінці, а таблиця продовжується з неї. Що змінити?
en: Documents are parsed page by page with a VLM, and every page becomes a separate Markdown file that is then chunked. Chunks from the top of pages often lack context: the section started on the previous page, and a table continues from it. What do you change?

- [ ] uk: Збільшити overlap між чанками в межах сторінки, щоб кожен чанк містив більше сусіднього тексту
  en: Increase the overlap between chunks within a page so every chunk holds more neighbouring text
- [ ] uk: Робити кожну сторінку одним чанком, бо сторінка — природна смислова одиниця документа
  en: Make every page a single chunk, since a page is the natural semantic unit of a document
- [x] uk: Зшити сторінки в один документ, протягнути ієрархію заголовків і злити таблиці-продовження
  en: Stitch pages into one document, carry the heading hierarchy over and merge continued tables
- [ ] uk: Передавати у VLM по дві сторінки одночасно і зберігати обидві версії кожної сторінки
  en: Send the VLM two pages at a time and keep both versions of every page

why.uk: Межа сторінки — артефакт друку, а не межа змісту. Після посторінкового парсингу документ збирають назад: шлях заголовків переходить через сторінки, таблицю з повтореним заголовком на наступній сторінці зливають, а номери сторінок лишаються в метаданих кожного блоку.
why.en: A page boundary is a print artefact, not a content boundary. After page-level parsing the document is reassembled: the heading path carries across pages, a table with a repeated header on the next page is merged, and page numbers stay in each block's metadata.

#### 9

uk: На батчі зі 100k PDF кілька файлів змушують парсер зависати на години або зʼїдати десятки гігабайтів памʼяті, і worker падає разом з усією чергою. `try/except` навколо виклику не допомагає. Як ізолювати такі файли?
en: In a batch of 100k PDFs, a few files make the parser hang for hours or eat tens of gigabytes of memory, and the worker dies along with its whole queue. A `try/except` around the call does not help. How do you isolate such files?

- [ ] uk: Ловити `BaseException` замість `Exception`, щоб перехоплювати і зависання, і нестачу памʼяті
  en: Catch `BaseException` instead of `Exception` to intercept both hangs and memory exhaustion
- [x] uk: Парсити кожен файл в окремому процесі з timeout і лімітом памʼяті, вбиті — позначати failed
  en: Parse each file in its own process with a timeout and memory cap; mark killed ones failed
- [ ] uk: Збільшити памʼять worker у кілька разів, щоб будь-який PDF гарантовано вміщався
  en: Give the worker several times more memory so any PDF is guaranteed to fit
- [ ] uk: Перед парсингом перевіряти розмір файлу і пропускати всі PDF, більші за кілька мегабайтів
  en: Check the file size before parsing and skip all PDFs larger than a few megabytes

why.uk: Зависання в нативному коді не кидає винятку, а OOM killer завершує процес без шансу на `except`. Окремий процес (або контейнер) з timeout і лімітом памʼяті можна вбити ззовні, тож проблемний файл отримує статус помилки, а батч іде далі; розмір файлу погано передбачає складність.
why.en: A hang in native code raises no exception, and the OOM killer ends the process with no chance to reach `except`. A separate process (or container) with a timeout and memory limit can be killed from outside, so the bad file gets an error status and the batch moves on; file size is a poor predictor of difficulty.

#### 10

uk: Юридична фірма хоче парсити договори клієнтів через керований сервіс (наприклад, Mistral OCR або AWS Textract) замість self-hosted Docling. Що треба зважити, крім якості й ціни за сторінку?
en: A law firm wants to parse client contracts with a managed service (for example, Mistral OCR or AWS Textract) instead of self-hosted Docling. What must be weighed besides quality and price per page?

- [ ] uk: Шифрування PDF паролем перед відправкою, щоб провайдер не бачив вмісту договорів
  en: Password-encrypting the PDFs before upload so the provider cannot see the contracts
- [ ] uk: Сертифікат SOC 2 провайдера: він сам по собі покриває зобовʼязання фірми перед клієнтами
  en: The provider's SOC 2 report: on its own it covers the firm's obligations to its clients
- [ ] uk: Анонімізацію назв файлів, бо провайдер бачить лише метадані запиту, а не текст
  en: Anonymising file names, since the provider sees only request metadata, not the text
- [x] uk: Умови обробки даних: регіон, зберігання й використання для навчання, договори з клієнтами
  en: Data processing terms: region, retention and use for training, and contracts with clients

why.uk: Документи клієнтів залишають периметр компанії, тож треба перевірити DPA провайдера, регіон обробки, термін зберігання, чи йдуть дані на навчання, а також що дозволяють договори з клієнтами. Парсер мусить бачити текст, тож шифрування не допоможе, а SOC 2 не замінює DPA. Якщо умови не підходять, лишається self-hosted парсер (Docling, MinerU, olmOCR) ціною власної інфраструктури, часто з GPU.
why.en: Client documents leave the company's perimeter, so you check the provider's DPA, processing region, retention period and whether data is used for training, as well as what the client contracts allow. The parser has to see the text, so encryption does not help, and SOC 2 does not replace a DPA. If the terms do not fit, a self-hosted parser (Docling, MinerU, olmOCR) remains, at the cost of your own infrastructure, often with GPUs.

## Skill: data-quality

uk: Якість даних, контракти та lineage
en: Data quality, contracts and lineage
requires: data-pipelines

### Description

uk: Перевірки даних на межах конвеєра: схема, null, унікальність, діапазони, свіжість і обсяг; dbt data tests і model contracts, Great Expectations і Pandera. Data contracts між producers і consumers (ODCS), lineage через OpenLineage і фільтри якості для текстових даних під LLM: мова, довжина, boilerplate, частка сміттєвих символів.
en: Data checks at pipeline boundaries: schema, nulls, uniqueness, ranges, freshness and volume; dbt data tests and model contracts, Great Expectations and Pandera. Data contracts between producers and consumers (ODCS), lineage with OpenLineage, and quality filters for text data for LLMs: language, length, boilerplate, share of junk characters.

### Sources

- [Great Expectations: GX Core introduction](https://docs.greatexpectations.io/docs/core/introduction/)
- [dbt: Data tests](https://docs.getdbt.com/docs/build/data-tests)
- [dbt: Model contracts](https://docs.getdbt.com/docs/mesh/govern/model-contracts)
- [Open Data Contract Standard (ODCS)](https://bitol-io.github.io/open-data-contract-standard/latest/)
- [OpenLineage documentation](https://openlineage.io/docs/)
- [datatrove](https://github.com/huggingface/datatrove)
- [Pandera documentation](https://pandera.readthedocs.io/)

### Tasks

- uk: Скриптом заповнити PostgreSQL `documents` 1 000 коректними і 5 зламаними рядками, написати GX Core Expectation Suite з 4 правилами і запускати checkpoint в asset перед `chunks` з data-pipelines Task 3; готово, коли зі зламаними рядками `chunks` не матеріалізується, а результат GX показує 4 провалені expectations.
  en: Seed a PostgreSQL `documents` table with 1,000 valid and 5 broken rows via a script, write a GX Core Expectation Suite with the 4 rules, and run the checkpoint in an asset before `chunks` from data-pipelines Task 3; done when, with the broken rows, `chunks` does not materialize and the GX result shows 4 failed expectations.
- uk: Описати Pandera `DataFrameModel` для DataFrame з розпарсеними документами (типи, `nullable`, `unique`, `isin`, `in_range`) і викликати `validate(df, lazy=True)` у кроці конвеєра так, щоб некоректні рядки потрапляли у звіт `SchemaErrors.failure_cases`, а крок падав.
  en: Write a Pandera `DataFrameModel` for a DataFrame of parsed documents (types, `nullable`, `unique`, `isin`, `in_range`) and call `validate(df, lazy=True)` in a pipeline step so that bad rows land in the `SchemaErrors.failure_cases` report and the step fails.
- uk: Створити dbt-проєкт на PostgreSQL з моделями `stg_issues` і `issues_by_author` над таблицею issues з data-pipelines Task 1, додати 4 generic tests і `contract: {enforced: true}` до `stg_issues`; показати, що зміна типу однієї колонки валить `dbt build`.
  en: Create a dbt project on PostgreSQL with models `stg_issues` and `issues_by_author` over the issues table from data-pipelines Task 1, add the 4 generic tests and `contract: {enforced: true}` to `stg_issues`, and show that changing one column's type fails `dbt build`.
- uk: Додати два Dagster `@asset_check` до денного asset з data-pipelines Task 4 (свіжість > N годин; рядків менше ніж 70% медіани за 7 днів), підкласти день з удвічі меншою кількістю рядків і показати, що в UI перевірка FAILED, а на нормальних даних PASSED.
  en: Add two Dagster `@asset_check`s to the daily asset from data-pipelines Task 4 (freshness > N hours; rows < 70% of the 7-day median), plant a day with half the rows, and show the check FAILED in the UI and PASSED on normal data.
- uk: Скриптом завантажити 1 000 звернень з набору Bitext customer-support у PostgreSQL-таблицю `tickets`, описати `tickets.odcs.yaml` (схема, власник, правила якості, SLA свіжості) і GitHub Actions job з `datacontract test` проти Postgres service container; готово, коли job зелений, а перейменування колонки робить його червоним.
  en: Load 1,000 tickets from the Bitext customer-support dataset into a PostgreSQL `tickets` table with a script, write `tickets.odcs.yaml` (schema, owner, quality rules, freshness SLA) and a GitHub Actions job running `datacontract test` against a Postgres service container; done when the job is green and renaming a column turns it red.
- uk: Надсилати події OpenLineage (START, COMPLETE, FAIL) з кроку конвеєра через Python-клієнт або OpenLineage-провайдер Airflow у Marquez і знайти в графі lineage всі downstream-набори для однієї вихідної таблиці.
  en: Emit OpenLineage events (START, COMPLETE, FAIL) from a pipeline step via the Python client or the Airflow OpenLineage provider to Marquez, and find all downstream datasets of one source table in the lineage graph.
- uk: Взяти 10k документів з `HuggingFaceFW/fineweb` (sample), застосувати 4 фільтри через datatrove або власний код, вивести таблицю (фільтр, відкинуто, %) і в 30 випадкових відкинутих позначити хибні спрацювання з підсумковою кількістю на фільтр.
  en: Take 10k documents from `HuggingFaceFW/fineweb` (sample), apply the 4 filters with datatrove or your own code, print a table (filter, removed, %), and mark false positives in 30 random removed documents with a count per filter.

### Project

uk: Шар якості для конвеєра бази знань із проєкту data-pipelines (його джерела, assets `raw_documents → parsed_text → chunks` з data-pipelines Task 3 і таблиця embeddings як індекс, як у data-pipelines Task 5): (1) кожна межа (сирі дані, розпарсений текст, чанки) має версіоновані перевірки (схема, унікальність, свіжість, обсяг, якість тексту), і провал блокуючої перевірки зупиняє публікацію в індекс; (2) для кожного джерела в репозиторії лежить data contract у форматі ODCS, і CI падає на несумісній зміні схеми; (3) lineage від вихідної таблиці до індексу видно в Marquez або схожому UI; (4) відкинуті записи потрапляють у quarantine-таблицю з назвою перевірки, версією і причиною, а щоденний звіт показує кількість за кожною перевіркою.
en: A quality layer for the knowledge-base pipeline from the data-pipelines project (its sources, the `raw_documents → parsed_text → chunks` assets of data-pipelines Task 3 and an embeddings table as the index, as in data-pipelines Task 5): (1) every boundary (raw data, parsed text, chunks) has versioned checks (schema, uniqueness, freshness, volume, text quality), and a failing blocking check stops publishing to the index; (2) every source has an ODCS data contract in the repository, and CI fails on an incompatible schema change; (3) lineage from the source table to the index is visible in Marquez or a similar UI; (4) rejected records go to a quarantine table with the check name, version and reason, and a daily report shows counts per check.

### Quiz: basic

#### 1

uk: Що таке data contract?
en: What is a data contract?

- [ ] uk: Юридична угода компанії з постачальником даних про ціну та умови постачання
  en: A legal agreement between the company and a data vendor on price and delivery terms
- [ ] uk: Набір обмежень у базі даних, що забороняють NULL і дублікати в ключових колонках
  en: A set of database constraints that forbid NULLs and duplicates in key columns
- [ ] uk: Дашборд з метриками якості даних і сповіщеннями для всіх таблиць у сховищі
  en: A dashboard with data quality metrics and alerts for all tables in the warehouse
- [x] uk: Версіонована угода producer-а і consumers про схему, правила якості та SLA
  en: A versioned producer-consumer agreement on schema, quality rules and SLA

why.uk: Контракт фіксує, що саме producer обіцяє (колонки, типи, значення, свіжість, власник), і робить зміни явними: несумісну зміну ловить CI ще до того, як вона зламає consumers. Обмеження в БД і дашборди — лише окремі засоби його перевірки.
why.en: A contract records exactly what the producer promises (columns, types, values, freshness, owner) and makes changes explicit: CI catches an incompatible change before it breaks consumers. Database constraints and dashboards are just individual means of checking it.

#### 2

uk: Що перевіряє freshness check?
en: What does a freshness check verify?

- [ ] uk: Що жодна колонка таблиці не містить NULL після останнього завантаження
  en: That no column in the table contains NULL values after the latest load
- [x] uk: Що найновіші дані не старші за погоджений поріг
  en: That the newest data is no older than an agreed threshold
- [ ] uk: Що таблицю створено з актуальною версією схеми з реєстру
  en: That the table was created with the current schema version from the registry
- [ ] uk: Що закешовані результати запитів інвалідовано після останнього завантаження
  en: That cached query results were invalidated after the latest load

why.uk: Конвеєр може «успішно» нічого не завантажувати, якщо джерело зупинилося. Перевірка часу останнього запису чи завантаження проти SLA ловить такі тихі збої, які перевірки схеми не бачать.
why.en: A pipeline can "succeed" while loading nothing if the source has stopped. Checking the time of the latest record or load against the SLA catches such silent failures that schema checks do not see.

#### 3

uk: Навіщо розділяти перевірки на блокуючі (error) і попереджувальні (warning)?
en: Why split checks into blocking (error) and warning ones?

- [x] uk: Щоб критичні поломки зупиняли публікацію, а дрібні відхилення лише сповіщали
  en: So critical breakage stops publishing while minor deviations only alert
- [ ] uk: Бо warnings виконуються швидше, а errors — на окремому виділеному кластері
  en: Because warnings run faster and errors run on a separate, dedicated cluster
- [ ] uk: Бо в історії запусків зберігаються лише результати блокуючих перевірок
  en: Because only the results of blocking checks are kept in the check run history
- [ ] uk: Щоб конвеєр міг пропускати перевірки у вихідні
  en: So the pipeline can skip checks at weekends

why.uk: Якщо все блокує, дані постійно застрягають через дрібниці; якщо нічого не блокує, зламані дані доходять до індексу. Рівень серйозності відображає, яку шкоду завдасть порушення consumers.
why.en: If everything blocks, data constantly gets stuck over trifles; if nothing blocks, broken data reaches the index. Severity reflects how much harm a violation does to consumers.

#### 4

uk: Що описують події OpenLineage?
en: What do OpenLineage events describe?

- [ ] uk: Фізичне розміщення Parquet-файлів в обʼєктному сховищі
  en: The physical layout of Parquet files in object storage
- [ ] uk: Права доступу до кожного набору даних і колонки
  en: Access rights to every dataset and column
- [x] uk: Запуски jobs і те, які набори даних вони читали та писали
  en: Runs of jobs and which datasets they read and wrote
- [ ] uk: Відмінності SQL-діалектів між сховищами даних
  en: Differences between SQL dialects across warehouses

why.uk: OpenLineage — відкритий стандарт подій про run, job і input/output datasets з розширеннями (facets) на кшталт схеми чи статистики. З цих подій бекенд (наприклад, Marquez) будує граф, що показує вплив змін і джерело проблем.
why.en: OpenLineage is an open standard for events about runs, jobs and input/output datasets with extensions (facets) such as schema or statistics. From these events a backend (for example, Marquez) builds a graph that shows the impact of changes and the source of problems.

#### 5

uk: Що робить dbt model contract з `enforced: true`?
en: What does a dbt model contract with `enforced: true` do?

- [x] uk: Валить build, якщо колонки або типи моделі відрізняються від оголошених
  en: Fails the build if the model's columns or types differ from the declared ones
- [ ] uk: Перевіряє значення в кожному рядку, наприклад діапазони, унікальність і дозволені значення
  en: Checks the values in every row, such as ranges, uniqueness and accepted values
- [ ] uk: Блокує таблицю, щоб інші jobs не могли в неї писати
  en: Locks the table so other jobs cannot write to it
- [ ] uk: Надсилає downstream consumers сповіщення щоразу, коли змінюються дані моделі
  en: Sends downstream consumers a notification whenever the model's data changes

why.uk: Контракт перевіряє «форму» моделі (назви колонок, типи, а на деяких платформах і constraints) до її побудови. Значення в рядках перевіряють data tests, які запускаються після побудови.
why.en: A contract checks the model's "shape" (column names, types, and on some platforms constraints) before it is built. Row values are checked by data tests, which run after the build.

#### 6

uk: Навіщо застосовувати до текстових корпусів прості евристичні фільтри (мінімальна довжина, частка символів, повторювані рядки)?
en: Why apply simple heuristic filters (minimum length, symbol ratio, repeated lines) to text corpora?

- [ ] uk: Щоб зменшити кількість токенів, які tokenizer дає для всього корпусу
  en: To reduce the number of tokens that the tokenizer produces for the whole corpus
- [ ] uk: Щоб гарантовано прибрати з корпусу всі персональні дані перед навчанням
  en: To guarantee that all personal data is removed from the corpus before training
- [x] uk: Щоб дешево відкинути boilerplate, сміття і зламаний витяг до дорогих кроків
  en: To cheaply drop boilerplate, junk and broken extraction before costly steps
- [ ] uk: Щоб гарантувати, що всі тексти, які лишилися, фактично правильні й актуальні
  en: To guarantee that all the remaining texts are factually correct and up to date

why.uk: Евристики на кшталт правил Gopher і C4 швидко прибирають очевидно непридатні документи, перш ніж витрачати гроші на embeddings, LLM-фільтри чи навчання. PII і фактичну правильність вони не перевіряють, а пороги варто звіряти вручну на відкинутих прикладах.
why.en: Heuristics such as the Gopher and C4 rules quickly remove obviously unusable documents before money is spent on embeddings, LLM filters or training. They do not check PII or factual correctness, and thresholds should be checked by hand on removed samples.

#### 7

uk: Що змінює `lazy=True` у виклику Pandera `schema.validate(df, lazy=True)`?
en: What does `lazy=True` change in the Pandera call `schema.validate(df, lazy=True)`?

- [ ] uk: Валідація відкладається до моменту, коли DataFrame уперше прочитають downstream
  en: Validation is deferred until the DataFrame is first read downstream
- [x] uk: Збирає всі порушення в `SchemaErrors` замість падіння на першому
  en: Collects all violations into `SchemaErrors` instead of failing on the first
- [ ] uk: Перевіряє лише випадкову вибірку рядків, щоб пришвидшити великі DataFrame
  en: Checks only a random sample of rows to speed up large DataFrames
- [ ] uk: Логує порушення як warnings і повертає DataFrame без жодного винятку
  en: Logs violations as warnings and returns the DataFrame without any exception

why.uk: Без `lazy` Pandera кидає `SchemaError` на першій невдалій перевірці. З `lazy=True` вона виконує всі перевірки й кидає один `SchemaErrors`, де `failure_cases` містить усі проблемні значення, що зручно для звіту чи quarantine.
why.en: Without `lazy`, Pandera raises `SchemaError` at the first failed check. With `lazy=True` it runs every check and raises one `SchemaErrors` whose `failure_cases` holds all the offending values, which is handy for a report or quarantine.

#### 8

uk: Що перевіряє dbt generic test `relationships` на колонці `tickets.customer_id` з `to: ref('customers')` і `field: id`?
en: What does the dbt generic test `relationships` on `tickets.customer_id` with `to: ref('customers')` and `field: id` check?

- [ ] uk: Що в базі даних створено foreign key constraint між двома таблицями
  en: That a foreign key constraint exists in the database between the two tables
- [ ] uk: Що кожен `id` з `customers` має хоча б один тікет у `tickets`
  en: That every `id` in `customers` has at least one ticket in `tickets`
- [ ] uk: Що `customer_id` і `id` мають однаковий тип даних в обох моделях
  en: That `customer_id` and `id` have the same data type in both models
- [x] uk: Що кожен непорожній `customer_id` існує серед `customers.id`
  en: That every non-null `customer_id` exists among `customers.id`

why.uk: Це перевірка referential integrity запитом: тест шукає «осиротілі» значення в дочірній колонці. Напрям лише від child до parent, NULL порушенням не вважаються (для них є `not_null`), а constraint у базі тест не створює.
why.en: It is a referential integrity check done with a query: the test looks for "orphan" values in the child column. It only goes from child to parent, NULLs do not count as violations (`not_null` covers them), and the test creates no constraint in the database.

#### 9

uk: dbt test `not_null` на колонці `email` проходить, але третина значень у ній — порожні рядки `''`. Чому?
en: A dbt `not_null` test on the `email` column passes, but a third of its values are empty strings `''`. Why?

- [x] uk: Порожній рядок — це не NULL; потрібна окрема перевірка формату чи довжини
  en: An empty string is not NULL; a separate format or length check is needed
- [ ] uk: `not_null` перевіряє лише вибірку рядків, тож пропустив частину порожніх
  en: `not_null` checks only a sample of rows, so it missed some of the empty ones
- [ ] uk: Тест кешує результат попереднього запуску, поки схема моделі не зміниться
  en: The test caches the previous run's result until the model's schema changes
- [ ] uk: dbt автоматично перетворює `''` на NULL лише під час побудови таблиць
  en: dbt automatically converts `''` to NULL only when building tables

why.uk: `not_null` шукає саме `IS NULL`, а `''`, `'N/A'` чи пробіли — це значення. Completeness перевіряють з урахуванням таких «псевдопорожніх» значень, наприклад regex для email або мінімальною довжиною.
why.en: `not_null` looks for `IS NULL` only, while `''`, `'N/A'` or whitespace are values. Completeness is checked with such "pseudo-empty" values in mind, for example with an email regex or a minimum length.

#### 10

uk: Нічне завантаження завершилося успішно, перевірки схеми і `not_null` зелені, але рядків на 60% менше, ніж зазвичай. Яка перевірка це ловить?
en: The nightly load finished successfully, the schema and `not_null` checks are green, but there are 60% fewer rows than usual. Which check catches this?

- [ ] uk: Перевірка унікальності первинного ключа в щойно завантаженому батчі
  en: A primary key uniqueness check on the newly loaded batch
- [ ] uk: Enforced model contract на типи всіх колонок цільової таблиці
  en: An enforced model contract on the types of all the target table's columns
- [x] uk: Перевірка обсягу проти історичної норми, наприклад медіани за 7 днів
  en: A volume check against the historical norm, such as the 7-day median
- [ ] uk: Перевірка `accepted_values` на колонці зі статусом кожного запису
  en: An `accepted_values` check on the status column of every record

why.uk: Часткове завантаження дає рядки, валідні за схемою, тож перевірки форми й значень мовчать. Лише порівняння кількості рядків з історією показує, що даних бракує.
why.en: A partial load produces rows that are valid against the schema, so shape and value checks stay silent. Only comparing the row count with history shows that data is missing.

#### 11

uk: Команда хоче видалити колонку `legacy_score` з таблиці `documents`. Як lineage допомагає перед цим?
en: A team wants to drop the `legacy_score` column from the `documents` table. How does lineage help before doing so?

- [ ] uk: Автоматично переписує SQL усіх downstream jobs без цієї колонки
  en: It automatically rewrites the SQL of all downstream jobs without the column
- [x] uk: Показує downstream jobs і набори даних, яких зачепить зміна
  en: It shows the downstream jobs and datasets the change will affect
- [ ] uk: Відновлює видалену колонку з історії, якщо щось зламається
  en: It restores the dropped column from history if something breaks
- [ ] uk: Блокує видалення, доки його не погодять усі власники таблиць
  en: It blocks the drop until all table owners have approved it

why.uk: Це impact analysis: за графом lineage видно всіх consumers, яких треба попередити або оновити. Column-level lineage (в OpenLineage — facet `columnLineage`) показує навіть залежності конкретної колонки; сам lineage нічого не блокує й не переписує.
why.en: This is impact analysis: the lineage graph shows every consumer that has to be warned or updated. Column-level lineage (the `columnLineage` facet in OpenLineage) even shows the dependencies of a specific column; lineage itself blocks and rewrites nothing.

#### 12

uk: Що оцінює MinHash під час пошуку майже-дублікатів документів?
en: What does MinHash estimate when searching for near-duplicate documents?

- [x] uk: Jaccard-схожість множин shingles (n-грам) двох документів
  en: The Jaccard similarity of two documents' sets of shingles (n-grams)
- [ ] uk: Косинусну схожість dense embeddings двох документів
  en: The cosine similarity between the two documents' dense embeddings
- [ ] uk: Кількість символьних правок, що перетворюють один документ на інший
  en: The number of character edits that turn one document into another
- [ ] uk: Чи збігаються SHA-256 хеші нормалізованого тексту документів
  en: Whether the SHA-256 hashes of the documents' normalised text match

why.uk: Імовірність збігу мінімальних хешів двох множин дорівнює їхній Jaccard-схожості, тож набір із десятків чи сотень хешів дає компактний підпис документа. LSH над підписами знаходить пари-кандидати без порівняння всіх пар; edit distance і embeddings — інші, дорожчі метрики.
why.en: The probability that two sets share the same minimum hash equals their Jaccard similarity, so tens or hundreds of hashes give a compact document signature. LSH over the signatures finds candidate pairs without comparing every pair; edit distance and embeddings are other, costlier measures.

#### 13

uk: Два анотатори незалежно розмітили ті самі 300 тікетів за категоріями. Що показує Cohen's kappa між ними?
en: Two annotators independently labelled the same 300 tickets by category. What does Cohen's kappa between them show?

- [ ] uk: Частку міток, які збігаються з правильними відповідями експерта
  en: The share of labels that match an expert's correct answers
- [ ] uk: Наскільки швидко кожен анотатор розмічає один тікет
  en: How fast each annotator labels a single ticket
- [ ] uk: Наскільки рівномірно тікети розподілені між категоріями
  en: How evenly the tickets are spread across all the categories
- [x] uk: Узгодженість анотаторів з поправкою на випадковий збіг
  en: Agreement between annotators corrected for chance agreement

why.uk: Kappa порівнює спостережену узгодженість з очікуваною випадково, тож за домінантного класу вона не завищується так, як сирий відсоток збігів. Низька kappa зазвичай вказує на нечітку інструкцію чи категорії, а не лише на неуважність людей.
why.en: Kappa compares observed agreement with the agreement expected by chance, so with a dominant class it is not inflated the way the raw match percentage is. A low kappa usually points to unclear guidelines or categories, not just to careless annotators.

#### 14

uk: У базі знань RAG лежать політики повернення 2023 і 2025 років, і асистент часто цитує стару. Яку проблему якості корпусу треба виправити?
en: A RAG knowledge base holds the 2023 and 2025 return policies, and the assistant often quotes the old one. Which corpus quality problem needs fixing?

- [ ] uk: Замалий розмір чанків, через який retriever губить дату документа
  en: Chunks too small, so the retriever loses the document's date
- [ ] uk: Застаріла embedding-модель, яка не розрізняє роки
  en: An outdated embedding model that cannot tell years apart
- [x] uk: Застарілі версії в індексі без метаданих чинності
  en: Superseded versions in the index without validity metadata
- [ ] uk: Забагато документів, через що top-k заповнюється випадковими чанками
  en: Too many documents, so top-k fills up with random chunks

why.uk: Для корпусу RAG актуальність — вимога якості: кожен документ має метадані версії й чинності, а замінені версії виключають з індексу або відфільтровують під час пошуку. Інакше retriever не має як відрізнити чинну політику від старої з майже тим самим текстом.
why.en: For a RAG corpus currency is a quality requirement: every document carries version and validity metadata, and superseded versions are removed from the index or filtered out at search time. Otherwise the retriever has no way to tell the current policy from an old one with almost the same text.

#### 15

uk: Яка зміна схеми producer-а зазвичай сумісна для наявних consumers?
en: Which change to a producer's schema is usually compatible for existing consumers?

- [ ] uk: Перейменування колонки на зрозумілішу назву
  en: Renaming a column to a clearer name
- [x] uk: Додавання нової nullable колонки
  en: Adding a new nullable column
- [ ] uk: Зміна типу колонки з `string` на `integer`
  en: Changing a column's type from `string` to `integer`
- [ ] uk: Видалення колонки, яку producer більше не заповнює
  en: Removing a column the producer no longer fills

why.uk: Нова необовʼязкова колонка не ламає наявних запитів, а перейменування, видалення чи звуження типу ламають consumers, які на них покладаються. Такі зміни потребують нової major-версії контракту і періоду переходу.
why.en: A new optional column breaks no existing queries, while renaming, removing or narrowing a type breaks the consumers that rely on them. Such changes need a new major contract version and a transition period.

### Quiz: advanced

#### 1

uk: Upstream-команда перейменувала колонку `body` на `content`, і три дні конвеєр тихо писав в індекс порожній текст. Що найкраще запобігло б цьому?
en: An upstream team renamed the `body` column to `content`, and for three days the pipeline silently wrote empty text into the index. What would have prevented this best?

- [ ] uk: Детальніше логування на кроці embeddings, щоб було видно кожен оброблений документ
  en: More detailed logging in the embedding step, so that every processed document is visible
- [x] uk: Контракт у CI producer-а і перевірка схеми та частки null перед публікацією
  en: A contract in the producer's CI plus a schema and null-rate check before publishing
- [ ] uk: Щотижневий ручний перегляд випадкової вибірки чанків, узятих з production-індексу
  en: A weekly manual review of a random sample of the chunks taken from the production index
- [ ] uk: Три повтори завантаження з backoff при будь-якій помилці
  en: Three load retries with backoff on any error

why.uk: Помилки не було, тож retries і логи не допомогли б, а ручний перегляд знайде проблему із запізненням. Контракт ловить зміну ще в producer-а, а перевірка на межі (колонка є, частка порожніх текстів у нормі) — якщо зміна все ж прослизнула.
why.en: There was no error, so retries and logs would not help, and manual review finds the problem late. A contract catches the change at the producer, and a boundary check (the column exists, the share of empty texts is normal) catches it if the change slips through anyway.

#### 2

uk: Перевірки щодня дають десятки warnings, і команда перестала на них зважати. Що робити?
en: Checks produce dozens of warnings every day, and the team has stopped paying attention to them. What should you do?

- [ ] uk: Перетворити всі warnings на блокуючі errors, щоб їх довелося виправляти
  en: Turn all warnings into blocking errors so they have to be fixed
- [ ] uk: Вимкнути перевірки, які спрацьовують частіше ніж раз на тиждень
  en: Disable checks that fire more than once a week
- [ ] uk: Удвічі послабити всі пороги, щоб сповіщень стало менше
  en: Loosen every threshold twofold so there are fewer alerts
- [x] uk: Переглянути кожну перевірку: власник, дія при провалі, поріг з історії
  en: Review each check: owner, action on failure, a threshold from history

why.uk: Alert fatigue — це проблема дизайну перевірок, а не порогів загалом. У кожної перевірки має бути власник і зрозуміла дія; пороги на основі історичного розподілу дають менше хибних спрацювань, ніж підібрані навмання.
why.en: Alert fatigue is a problem of check design, not of thresholds in general. Every check needs an owner and a clear action; thresholds based on the historical distribution give fewer false alarms than ones picked at random.

#### 3

uk: Перевірки запускаються лише на фінальній таблиці чанків, і коли вони падають, пошук причини триває години. Що краще?
en: Checks run only on the final chunks table, and when they fail, finding the cause takes hours. What is better?

- [ ] uk: Перенести всі перевірки на самий початок конвеєра, щоб вони працювали лише на сирих даних
  en: Move all checks to the very start of the pipeline so that they run on raw data only
- [ ] uk: Додати ще більше перевірок на фінальну таблицю, щоб звузити причину
  en: Add even more checks on the final table to narrow down the cause
- [x] uk: Перевіряти на кожній межі (сирі, розпарсені, чанки) і мати lineage для локалізації
  en: Check at every boundary (raw, parsed, chunks) and keep lineage to localise failures
- [ ] uk: Замінити перевірки даних на end-to-end eval відповідей RAG, який охоплює всі кроки одразу
  en: Replace data checks with an end-to-end eval of RAG answers, which covers every step at once

why.uk: Перевірка на межі показує, на якому кроці дані зіпсувалися, а lineage — які upstream-джерела та запуски до цього причетні. Лише сирі дані не ловлять помилок парсингу і chunking, а eval відповідей реагує надто пізно й неточно.
why.en: A boundary check shows at which step the data broke, and lineage shows which upstream sources and runs were involved. Raw-only checks miss parsing and chunking bugs, and an answer eval reacts too late and too vaguely.

#### 4

uk: У батчі зі 100k документів 0.3% не проходять перевірки якості тексту. Як обробити батч?
en: In a batch of 100k documents, 0.3% fail the text-quality checks. How do you handle the batch?

- [x] uk: Відкласти погані записи в quarantine з причиною, решту опублікувати, падати вище порогу
  en: Quarantine bad records with a reason, publish the rest, fail above a threshold
- [ ] uk: Зупинити весь батч, щоб жоден неідеальний запис ніколи не потрапив в індекс
  en: Stop the whole batch so that not a single imperfect record can ever reach the index
- [ ] uk: Опублікувати все зараз, а погані записи пізніше виправити вручну прямо в індексі
  en: Publish everything now and fix the bad records later, by hand, directly in the index
- [ ] uk: Тихо відкинути погані записи, щоб конвеєр лишався зеленим
  en: Silently drop bad records to keep the pipeline green

why.uk: Блокування всього батча через малу частку зупиняє свіжість даних для всіх, а тихе відкидання приховує upstream-баги. Quarantine зберігає докази для розбору, а поріг частки браку ловить системну поломку.
why.en: Blocking the whole batch over a small share stops data freshness for everyone, while silently dropping records hides upstream bugs. Quarantine keeps the evidence for analysis, and a threshold on the reject share catches a systemic failure.

#### 5

uk: Перевірка обсягу з фіксованим порогом «не менше 80% від медіани за 7 днів» щонеділі піднімає хибну тривогу, бо у вихідні тікетів утричі менше. Що краще?
en: A volume check with a fixed threshold of "at least 80% of the 7-day median" raises a false alarm every Sunday, because there are three times fewer tickets at weekends. What is better?

- [ ] uk: Знизити поріг до 30%, щоб недільний обсяг завжди проходив
  en: Lower the threshold to 30% so that the Sunday volume always passes
- [ ] uk: Вимкнути перевірку обсягу на всі вихідні та державні свята
  en: Disable the volume check at weekends and on holidays
- [x] uk: Порівнювати з тим самим днем тижня або моделлю із сезонністю
  en: Compare with the same weekday or a model with seasonality
- [ ] uk: Перевіряти обсяг раз на тиждень за сумою за весь тиждень
  en: Check volume once a week against the whole week's total

why.uk: Норма має враховувати відомі цикли: baseline за тим самим днем тижня або сезонна модель прибирає хибні тривоги, не сліпнучи до справжніх провалів. Поріг 30% пропустить у будні втрату двох третин даних, а тижнева сума виявить проблему на дні пізніше.
why.en: The norm has to account for known cycles: a same-weekday baseline or a seasonal model removes false alarms without going blind to real drops. A 30% threshold would let a weekday loss of two thirds of the data pass, and a weekly total finds the problem days later.

#### 6

uk: Дедуплікація MinHash з порогом Jaccard 0.8 прибрала 40% корпусу договорів. Перегляд показав, що відкинуто різні договори з одного шаблону, які відрізняються сторонами й сумами. Що робити?
en: MinHash dedup with a Jaccard threshold of 0.8 removed 40% of a contracts corpus. A review shows that it dropped distinct contracts from one template that differ in parties and amounts. What do you do?

- [x] uk: Підняти поріг, ігнорувати шаблонний текст, переглядати відкинуте
  en: Raise the threshold, ignore template text, review the rejects
- [ ] uk: Залишити як є: майже-дублікати завжди шкодять якості retrieval у RAG
  en: Keep it as is: near-duplicates always hurt retrieval quality
- [ ] uk: Замінити MinHash на SHA-256, щоб видаляти лише точні копії
  en: Replace MinHash with SHA-256 so only exact copies are removed
- [ ] uk: Знизити поріг до 0.5, щоб групи дублікатів стали стабільнішими
  en: Lower the threshold to 0.5 so duplicate groups become more stable

why.uk: У шаблонних документах текстова схожість висока, а значущі відмінності (сторони, суми) малі за обсягом. Поріг і ознаки підбирають під домен і перевіряють на відкинутих прикладах; SHA-256 не прибере справжніх майже-копій, а нижчий поріг лише погіршить ситуацію.
why.en: In templated documents textual similarity is high while the meaningful differences (parties, amounts) are small in volume. The threshold and features are tuned to the domain and checked on removed samples; SHA-256 would not remove real near-copies, and a lower threshold only makes things worse.

#### 7

uk: Аналіз помилок класифікатора показав, що в багатьох «помилках» неправильна саме мітка в eval-наборі. Як виправити набір?
en: An error analysis of a classifier shows that in many "errors" it is the label in the eval set that is wrong. How do you fix the set?

- [ ] uk: Замінити мітки на передбачення моделі там, де вона впевнена понад 0.9
  en: Replace labels with the model's predictions wherever it is over 0.9 confident
- [ ] uk: Видалити з eval-набору всі приклади, на яких модель помиляється
  en: Remove from the eval set all examples on which the model is wrong
- [ ] uk: Нічого не змінювати: шум у мітках однаково впливає на всі моделі
  en: Change nothing: label noise affects every model equally
- [x] uk: Пріоритезувати розбіжності для повторної розмітки людьми з арбітражем
  en: Prioritise disagreements for human relabelling with adjudication

why.uk: Розбіжності моделі з міткою (як у confident learning, наприклад у cleanlab) добре знаходять кандидатів, але рішення ухвалюють люди за інструкцією, інакше eval підганяється під модель. Видалення «складних» прикладів чи автозаміна міток завищують метрику.
why.en: Model-label disagreements (as in confident learning, for example cleanlab) are good at finding candidates, but people decide by the guidelines, otherwise the eval gets fitted to the model. Removing "hard" examples or auto-replacing labels inflates the metric.

#### 8

uk: Аудит вимагає довести, що колонка `customers.email` не потрапляє у векторний індекс. Lineage є лише на рівні наборів даних, і `customers` — серед upstream індексу. Що потрібно?
en: An audit requires proof that the `customers.email` column does not reach the vector index. Lineage exists only at the dataset level, and `customers` is among the index's upstream. What is needed?

- [ ] uk: Нічого: lineage на рівні наборів уже доводить, що колонка потрапляє в індекс
  en: Nothing: dataset-level lineage already proves that the column reaches the index
- [x] uk: Column-level lineage від `email` до полів індексу і перевірка самих даних
  en: Column-level lineage from `email` to the index fields and a check of the data
- [ ] uk: Видалити `customers` з upstream і перебудувати індекс з нуля
  en: Remove `customers` from the upstream and rebuild the index from scratch
- [ ] uk: Перевірити, що в схемі індексу немає поля з назвою `email`
  en: Check that the index schema has no field named `email`

why.uk: Lineage між наборами каже лише, що таблиця кудись впливає, але не які колонки. Column-level lineage (в OpenLineage — facet `columnLineage`) показує шлях конкретної колонки, а сканування тексту чанків на emails ловить витоки, яких граф не бачить; назва поля нічого не доводить, бо email може сидіти в тексті чанка.
why.en: Dataset-level lineage only says that a table influences something, not which columns. Column-level lineage (the `columnLineage` facet in OpenLineage) shows the path of a specific column, and scanning chunk text for emails catches leaks the graph cannot see; a field name proves nothing, since an email can sit inside chunk text.

#### 9

uk: Перевірки якості запускаються на production-таблиці вже після запису, і dashboards та RAG-індекс встигають прочитати поганий батч до провалу перевірки. Яка схема це усуває?
en: Quality checks run on the production table after the write, and dashboards and the RAG index manage to read a bad batch before the check fails. Which pattern removes this?

- [x] uk: Write-audit-publish: запис у staging, перевірки, потім атомарна публікація
  en: Write-audit-publish: write to staging, run checks, then publish atomically
- [ ] uk: Запускати перевірки частіше, щоб скоротити вікно ризику до кількох хвилин
  en: Run the checks more often to shrink the exposure window to a few minutes
- [ ] uk: Додати більше перевірок на production-таблицю, щоб поганий батч ловився надійніше
  en: Add more checks on the production table so that a bad batch is caught more reliably
- [ ] uk: Видаляти поганий батч з production-таблиці одразу після провалу перевірки
  en: Delete the bad batch from the production table right after a check fails

why.uk: У write-audit-publish consumers бачать лише перевірені дані: батч пишуть в окрему staging-таблицю чи гілку (наприклад, branch в Iceberg), перевіряють і публікують атомарною заміною. Частіші перевірки й видалення постфактум лише скорочують вікно, у якому поганий батч уже прочитано.
why.en: With write-audit-publish consumers only see checked data: the batch is written to a separate staging table or branch (for example, an Iceberg branch), checked, and published with an atomic swap. More frequent checks and deleting after the fact only shrink the window in which the bad batch has already been read.

#### 10

uk: Таблиця має 2 млрд рядків, і повна перевірка унікальності ключа триває годину. Хтось пропонує перевіряти випадкову вибірку 1% рядків. Що не так?
en: A table has 2 billion rows, and a full key uniqueness check takes an hour. Someone suggests checking a random 1% sample of rows. What is wrong?

- [ ] uk: Вибірка покаже ту саму частку дублікатів, лише з ширшим довірчим інтервалом
  en: The sample shows the same duplicate share, only with a wider confidence interval
- [ ] uk: Вибірка завищить частку дублікатів, тож перевірка хибно падатиме на чистих даних
  en: The sample inflates the duplicate share, so the check fails falsely on clean data
- [x] uk: У вибірку 1% обидві копії дубліката майже ніколи не потрапляють разом
  en: In a 1% sample both copies of a duplicate almost never appear together
- [ ] uk: Випадкова вибірка зміщена до старих партицій, тож нових дублікатів не побачить
  en: A random sample is biased towards old partitions, so it misses new duplicates

why.uk: Пара дублікатів потрапляє у вибірку цілком з імовірністю близько 0.01² = 0.0001, тож вибірка майже не бачить дублікатів. Вибірки годяться для розподілів (частка null, діапазони), а унікальність перевіряють інкрементально: нові ключі проти наявних.
why.en: A duplicate pair lands in the sample whole with a probability of about 0.01² = 0.0001, so the sample almost never sees duplicates. Samples suit distributions (null share, ranges), while uniqueness is checked incrementally: new keys against existing ones.

## Skill: synthetic-data

uk: Синтетичні дані
en: Synthetic data
requires: llm-apis, data-quality

### Description

uk: Генерація даних через LLM для evals, fine-tuning і тестів: seeds і persona-driven генерація, Self-Instruct, Evol-Instruct, генерація пар питання-відповідь з документів для оцінювання RAG. Контроль різноманітності та якості (дедуплікація, фільтрація judge-ем, ручний перегляд), безпечні замінники production-даних з PII, вартість через Batch API, ризик model collapse і умови провайдерів щодо використання outputs.
en: Generating data with LLMs for evals, fine-tuning and tests: seeds and persona-driven generation, Self-Instruct, Evol-Instruct, generating question-answer pairs from documents for RAG evaluation. Controlling diversity and quality (deduplication, judge filtering, manual review), safe stand-ins for production data with PII, cost via Batch APIs, the risk of model collapse, and provider terms on using outputs.

### Sources

- [Self-Instruct (arXiv)](https://arxiv.org/abs/2212.10560)
- [WizardLM: Evol-Instruct (arXiv)](https://arxiv.org/abs/2304.12244)
- [Scaling Synthetic Data Creation with 1,000,000,000 Personas (arXiv)](https://arxiv.org/abs/2406.20094)
- [AI models collapse when trained on recursively generated data (Nature)](https://www.nature.com/articles/s41586-024-07566-y)
- [distilabel documentation](https://distilabel.argilla.io/latest/)
- [Ragas: Testset generation for RAG](https://docs.ragas.io/en/stable/getstarted/rag_testset_generation/)

### Tasks

- uk: Для вигаданого SaaS (наприклад, застосунку нотаток) згенерувати 200 питань 200 викликами одного й того самого prompt і 200 через сітку persona × намір × складність (`gpt-4.1-mini` або аналог) і вивести таблицю (метод, частка унікальних біграм, середня попарна cosine similarity з `all-MiniLM-L6-v2`). (Платний API, < $0.5.)
  en: For a made-up SaaS (for example a notes app), generate 200 questions with 200 calls of one identical prompt and 200 with a persona × intent × complexity grid (`gpt-4.1-mini` or similar), and print a table (method, share of distinct bigrams, mean pairwise cosine similarity with `all-MiniLM-L6-v2`). (Paid API, < $0.5.)
- uk: Реалізувати цикл Self-Instruct: 20 seed-задач, на кожному кроці 8 кандидатів, відкидання з ROUGE-L > 0.7 (`rouge-score`), до пулу 200 задач або 50 кроків; зберегти пул у JSONL і графік «частка прийнятих на крок» у PNG.
  en: Implement a Self-Instruct loop: 20 seed tasks, 8 candidates per step, reject ROUGE-L > 0.7 (`rouge-score`), until the pool reaches 200 tasks or 50 steps; save the pool as JSONL and an "acceptance rate per step" plot as a PNG.
- uk: Згенерувати трійки «питання, відповідь, контекст» з 30 Markdown-сторінок документації FastAPI (репозиторій на GitHub) через генератор Ragas або власний prompt і вручну перевірити 50: вивести частки «лише з контексту», «тривіальна копія», «хибна». (Платний API, < $0.5.)
  en: Generate question-answer-context triples from 30 Markdown pages of the FastAPI docs (its GitHub repo) with the Ragas generator or your own prompt, manually check 50, and print the shares "context-only", "trivial copy" and "wrong". (Paid API, < $0.5.)
- uk: Взяти 50 інструкцій з пулу Task 2, еволюціонувати кожну одним з 3 операторів (обмеження, поглиблення, конкретизація) і заповнити таблицю (інструкція, оператор, вердикт judge, вердикт людини); вивести кількість нерозвʼязних/суперечливих і частку збігів judge з людиною. (Платний API, < $0.2.)
  en: Take 50 instructions from the Task 2 pool, evolve each with one of 3 operators (constraints, deepen, concretise), and fill a table (instruction, operator, judge verdict, human verdict); print the count of unsolvable/contradictory ones and the judge–human agreement rate. (Paid API, < $0.2.)
- uk: Взяти таблиці `customer`, `address` і `rental`/`payment` (як замовлення) з демо-бази Pagila як «реальні», замінити імена, emails і адреси через Faker зі збереженням форматів і foreign keys; скрипт перевіряє, що перетин реальних і синтетичних значень порожній, а всі FK резолвляться.
  en: Use the `customer`, `address` and `rental`/`payment` (as orders) tables of the Pagila demo database as the "real" data, replace names, emails and addresses with Faker keeping formats and foreign keys; a script asserts that the overlap of real and synthetic values is empty and that all FKs resolve.
- uk: Згенерувати 5k прикладів через Batch API (OpenAI або Anthropic, дешева модель, ~$1) з `custom_id` на запит, навмисно додати 10 невалідних запитів, повторно надіслати лише невдалі/прострочені і зберегти в метаданих модель, версію prompt і id seed-прикладу; скрипт перевіряє 5 000 унікальних `custom_id` без пропусків.
  en: Generate 5k examples via a Batch API (OpenAI or Anthropic, a cheap model, ~$1) with a `custom_id` per request, deliberately include 10 invalid requests, resubmit only the failed/expired ones, and store the model, prompt version and seed-example id in metadata; a script checks for 5,000 unique `custom_id`s with no gaps.

### Project

uk: Генератор синтетичного набору для eval і fine-tuning асистента підтримки на основі датасету Bitext customer-support: (1) конфіг генерації (виміри на кшталт category × persona × складність, seeds з Bitext, модель, версії prompts) версіонований, і кожне з 1000+ згенерованих питань з міткою `category` має метадані про походження; (2) конвеєр дедуплікує і фільтрує приклади LLM-judge-ем, у якого TPR і TNR проти 50+ ручних міток ≥ 0.8, і звітує частку тих, що пройшли кожен фільтр; (3) 100 випадкових прикладів переглянуто вручну із записаною часткою прийнятих, а набір не перетинається з held-out набором із 500 реальних питань Bitext; (4) таблиця порівнює macro F1 на held-out наборі одного простого класифікатора (наприклад, TF-IDF + logistic regression), навченого на 200 реальних прикладах і на 200 реальних плюс синтетичні, на 3+ seeds з 95% bootstrap-інтервалами. (Платний API, ~$2–5 з дешевою моделлю на кшталт Haiku 5.5 для генерації та judge.)
en: A synthetic dataset generator for the eval and fine-tuning of a support assistant, based on the Bitext customer-support dataset: (1) the generation config (dimensions such as category × persona × complexity, seeds taken from Bitext, model, prompt versions) is versioned, and every one of 1,000+ generated questions with its `category` label carries provenance metadata; (2) the pipeline deduplicates and filters examples with an LLM judge whose TPR and TNR against 50+ hand labels are ≥ 0.8, and reports the pass rate of every filter; (3) 100 random examples are reviewed by hand with the acceptance rate recorded, and the set does not overlap a held-out set of 500 real Bitext questions; (4) a table compares the held-out macro F1 of one simple classifier (for example TF-IDF + logistic regression) trained on 200 real examples versus 200 real plus the synthetic ones, over 3+ seeds with 95% bootstrap intervals. (Paid API, ~$2–5 with a cheap model such as Haiku 5.5 for generation and the judge.)

### Quiz: basic

#### 1

uk: Що таке Self-Instruct?
en: What is Self-Instruct?

- [ ] uk: Fine-tuning моделі на її ж згенерованих відповідях без жодної фільтрації чи перевірки
  en: Fine-tuning a model on its own generated answers without any filtering or human review
- [ ] uk: Метод, у якому люди вручну пишуть усі інструкції, а модель лише виконує їх по черзі
  en: A method where people write all the instructions by hand and the model follows them in turn
- [x] uk: Нарощування нових задач моделлю з малого seed-набору з відсіюванням схожих
  en: Growing new tasks with a model from a small seed set, filtering out similar ones
- [ ] uk: Prompting, у якому модель критикує й переписує власні відповіді під час inference
  en: Prompting where the model critiques and rewrites its own answers at inference time

why.uk: Self-Instruct починає зі 175 написаних людьми задач, модель генерує нові інструкції та приклади, а фільтри відкидають надто схожі (за ROUGE-L) і невалідні. Отримані дані потім використовують для instruction tuning.
why.en: Self-Instruct starts from 175 human-written tasks, the model generates new instructions and examples, and filters drop overly similar (by ROUGE-L) and invalid ones. The resulting data is then used for instruction tuning.

#### 2

uk: Навіщо persona-driven генерація (як у Persona Hub)?
en: Why use persona-driven generation (as in Persona Hub)?

- [x] uk: Різні personas штовхають модель до різних тем і стилів, і різноманітність зростає
  en: Different personas push the model to different topics and styles, raising diversity
- [ ] uk: Personas дозволяють моделі-генератору обходити фільтри безпеки провайдера під час генерації
  en: Personas let the generating model bypass the provider's safety filters during generation
- [ ] uk: Personas зменшують кількість токенів на один приклад
  en: Personas reduce the number of tokens per example
- [ ] uk: Personas гарантують фактичну правильність кожного згенерованого прикладу, тож перевірка не потрібна
  en: Personas guarantee the factual correctness of every generated example, so no review is needed

why.uk: Однаковий prompt дає схожі між собою приклади. Додавання різних personas до того самого запиту змінює перспективу, лексику й контекст, що масштабує різноманітність без ручного написання seeds; правильність усе одно треба перевіряти.
why.en: The same prompt yields examples that resemble each other. Adding different personas to the same request changes perspective, vocabulary and context, which scales diversity without hand-written seeds; correctness still has to be checked.

#### 3

uk: Що таке model collapse?
en: What is model collapse?

- [ ] uk: Збій або відмова моделі, коли все її контекстне вікно заповнено синтетичним текстом
  en: A model crash or refusal when its whole context window is filled with synthetic text
- [x] uk: Навчання поколінь моделей на згенерованих даних стирає рідкісні випадки розподілу
  en: Training model generations on generated data erases the distribution's rare cases
- [ ] uk: Ситуація, коли LLM-judge завжди віддає перевагу синтетичному тексту над написаним людьми
  en: A situation where an LLM judge always prefers synthetic text over human-written text
- [ ] uk: Квантизована модель з часом починає давати однакові відповіді на зовсім різні запити
  en: A quantized model starts giving identical answers to different requests over time

why.uk: Shumailov et al. (Nature, 2024) показали: якщо кожне наступне покоління навчається на виходах попереднього, хвости розподілу зникають, а вихід стає однорідним. Тому синтетику змішують з реальними даними, а не замінюють їх.
why.en: Shumailov et al. (Nature, 2024) showed that if each generation trains on the outputs of the previous one, the tails of the distribution vanish and the output becomes uniform. That is why synthetic data is mixed with real data rather than replacing it.

#### 4

uk: Навіщо зберігати для кожного синтетичного прикладу модель-генератор, версію prompt і seed?
en: Why store the generator model, prompt version and seed for every synthetic example?

- [ ] uk: Провайдер вимагає цих полів для білінгу й аудиту batch-запитів
  en: The provider requires these fields to bill and audit batch requests
- [ ] uk: Так приклади стають коротшими для навчання
  en: It makes examples shorter for training
- [ ] uk: Без цих полів tokenizer не зможе коректно обробити набір даних
  en: Without these fields the tokenizer cannot process the dataset correctly
- [x] uk: Щоб відстежити і прибрати поганий батч та відтворити генерацію
  en: To trace and remove a bad batch and to reproduce the generation

why.uk: Коли знаходять систематичну помилку (поганий prompt, збій моделі), provenance дозволяє точно знайти й прибрати уражені приклади, а не викидати весь набір. Він же робить набір відтворюваним і пояснюваним.
why.en: When a systematic error is found (a bad prompt, a model glitch), provenance lets you find and remove exactly the affected examples instead of discarding the whole set. It also makes the set reproducible and explainable.

#### 5

uk: Що треба перевірити, перш ніж навчати власну модель на outputs комерційної LLM?
en: What must you check before training your own model on a commercial LLM's outputs?

- [ ] uk: Лише те, чи outputs написані англійською
  en: Only whether the outputs are in English
- [x] uk: Умови провайдера щодо outputs, наприклад заборону навчати конкурентні моделі
  en: The provider's terms on outputs, for example a ban on training competing models
- [ ] uk: Що для кожного output використано найновішу доступну версію моделі
  en: That the newest available model version was used for every single output
- [ ] uk: Що всі outputs коротші за `max_length`, заданий у вашому конфігу навчання
  en: That all outputs are shorter than the `max_length` set in your training config

why.uk: Умови використання провайдерів (зокрема OpenAI) обмежують використання outputs для розробки конкурентних моделей. Це юридичне питання, яке вирішують до генерації, а не після навчання.
why.en: Provider terms of use (OpenAI's among them) restrict using outputs to develop competing models. It is a legal question to settle before generation, not after training.

#### 6

uk: Що дає генерація 50k прикладів через Batch API порівняно з синхронними викликами?
en: What does generating 50k examples through a Batch API give compared with synchronous calls?

- [ ] uk: Меншу latency для кожного окремого запиту, надісланого всередині батчу
  en: Lower latency for every individual request sent in the batch
- [ ] uk: Вищі rate limits, але за подвійною звичайною ціною за токен
  en: Higher rate limits, but at double the usual price per token
- [x] uk: Приблизно вдвічі нижчу ціну з результатами протягом до 24 годин
  en: Roughly half the price, with results within up to 24 hours
- [ ] uk: Гарантовано однакові outputs для однакових prompts у батчі
  en: Guaranteed identical outputs for identical prompts in a batch

why.uk: Batch API в OpenAI та Anthropic дають знижку 50% в обмін на асинхронну обробку з вікном до 24 годин. Для офлайн-генерації даних latency не важлива, тож це найпростіша економія; детермінізму batch не гарантує.
why.en: The OpenAI and Anthropic Batch APIs give a 50% discount in exchange for asynchronous processing within a window of up to 24 hours. For offline data generation latency does not matter, so it is the easiest saving; batch does not guarantee determinism.

#### 7

uk: Що робить Evol-Instruct з інструкцією «Напиши функцію, яка сортує список»?
en: What does Evol-Instruct do with the instruction "Write a function that sorts a list"?

- [x] uk: Переписує її у складнішу: додає обмеження, кроки міркування або конкретику
  en: Rewrites it into a harder one: adds constraints, reasoning steps or specifics
- [ ] uk: Генерує до неї кілька відповідей і залишає ту, яку люди оцінили найвище
  en: Generates several answers to it and keeps the one that people rated the highest
- [ ] uk: Перекладає її кількома мовами, щоб збільшити обсяг навчального набору
  en: Translates it into several languages to increase the training set's size
- [ ] uk: Спрощує її до базової форми, щоб модель легше й швидше вивчила патерн
  en: Simplifies it to a basic form so the model learns the pattern more easily

why.uk: Підхід WizardLM крок за кроком «еволюціонує» інструкції: in-depth (обмеження, поглиблення, конкретизація, більше кроків міркування) та in-breadth (нові теми). Невдалі еволюції, наприклад нерозвʼязні чи скопійовані, відкидаються.
why.en: The WizardLM approach "evolves" instructions step by step: in-depth (constraints, deepening, concretising, more reasoning steps) and in-breadth (new topics). Failed evolutions, such as unsolvable or copied ones, are discarded.

#### 8

uk: Ви згенерували 1000 питань до підтримки. Яка метрика найпростіше покаже, що вони повторюють одне одного?
en: You generated 1000 support questions. Which metric most simply shows that they repeat each other?

- [ ] uk: Середня довжина питання в токенах і її стандартне відхилення
  en: The mean question length in tokens and its standard deviation
- [ ] uk: Середня оцінка judge-а за граматичністю та ясністю питань
  en: The judge's mean score for the questions' grammar and clarity
- [x] uk: Частка унікальних n-грам і попарна схожість embeddings
  en: The share of distinct n-grams and pairwise embedding similarity
- [ ] uk: Середня perplexity питань під самою моделлю-генератором
  en: The questions' mean perplexity under the generator model itself

why.uk: Повтори видно саме за перетином: низька частка унікальних n-грам (distinct-n) і висока середня схожість embeddings означають mode collapse генерації. Довжина, граматика чи perplexity можуть бути чудовими й у тисячі майже однакових питань.
why.en: Repetition shows up as overlap: a low share of distinct n-grams (distinct-n) and a high mean embedding similarity mean the generation has mode-collapsed. Length, grammar or perplexity can look great even for a thousand near-identical questions.

#### 9

uk: Ви генеруєте задачі з кодом разом з розвʼязками й unit-тестами. Чому фільтр «розвʼязок проходить тести в sandbox» надійніший за оцінку LLM-judge-а?
en: You generate coding tasks with solutions and unit tests. Why is the filter "the solution passes the tests in a sandbox" more reliable than an LLM judge's score?

- [ ] uk: Бо sandbox автоматично виправляє помилки в згенерованому коді
  en: Because the sandbox automatically fixes errors in the generated code
- [x] uk: Бо виконання дає обʼєктивний сигнал, а judge може пропустити баг
  en: Because execution gives an objective signal, while a judge can miss a bug
- [ ] uk: Бо тести гарантують, що задача й розвʼязок повністю правильні
  en: Because tests guarantee that the task and solution are fully correct
- [ ] uk: Бо LLM-judge узагалі не вміє читати код і оцінює лише текстові пояснення
  en: Because an LLM judge cannot read code at all and only grades the text explanations

why.uk: Запуск коду перевіряє поведінку, а не правдоподібність, тож відсіює розвʼязки, які лише «виглядають» правильними. Проте тести теж згенеровані й можуть бути слабкими чи хибними, тому повної правильності вони не гарантують.
why.en: Running the code checks behaviour rather than plausibility, so it filters out solutions that merely "look" right. The tests are generated too and can be weak or wrong, so they do not guarantee full correctness.

#### 10

uk: Команда взяла питання зі свого eval-набору як few-shot seeds для генерації навчальних даних. Чим це загрожує?
en: A team used questions from its eval set as few-shot seeds to generate training data. What is the risk?

- [ ] uk: Генератор відмовиться працювати з прикладами, взятими з eval-набору
  en: The generator will refuse to work with examples taken from the eval set
- [ ] uk: Навчальні дані стануть надто різноманітними, і модель не зійдеться
  en: The training data will become too diverse and the model will not converge
- [ ] uk: Нічим: seeds впливають лише на формат, а не на зміст прикладів
  en: None: seeds affect only the format, not the content of the examples
- [x] uk: Train міститиме перефрази eval-питань, і метрики будуть завищені
  en: Train will contain paraphrases of eval questions, inflating the metrics

why.uk: Згенеровані приклади наслідують seeds за темою й формулюванням, тож eval перестає бути held-out: модель бачила майже ті самі питання. Seeds беруть лише з train-частини, а перевірка перетину з eval за n-грамами чи embeddings ловить решту.
why.en: Generated examples follow the seeds in topic and wording, so the eval stops being held out: the model has seen nearly the same questions. Seeds come only from the train split, and an n-gram or embedding overlap check against the eval catches the rest.

#### 11

uk: Генеративну модель (наприклад, із SDV) навчили на таблиці клієнтів і отримали синтетичну таблицю. Чи можна вважати її анонімною без додаткових перевірок?
en: A generative model (for example, from SDV) was trained on a customer table to produce a synthetic table. Can it be considered anonymous without further checks?

- [ ] uk: Так, бо жоден рядок синтетичної таблиці не відповідає реальній особі
  en: Yes, because no row of the synthetic table corresponds to a real person
- [ ] uk: Так, якщо прибрати з таблиці колонки з іменами та emails
  en: Yes, if the name and email columns are removed from the table
- [x] uk: Ні: модель може відтворити рідкісні записи; потрібен тест на близькість
  en: No: the model can reproduce rare records; a closeness test is needed
- [ ] uk: Ні, бо синтетичні дані за законом завжди вважаються персональними даними
  en: No, because synthetic data is by law always considered personal data

why.uk: Модель запамʼятовує викиди: унікальна комбінація віку, міста й професії може вийти майже без змін і вказати на конкретну людину. Потрібні перевірки на кшталт distance to closest record, а формальну гарантію дає лише навчання з differential privacy.
why.en: The model memorises outliers: a unique combination of age, city and occupation can come out almost unchanged and point to a specific person. Checks such as distance to closest record are needed, and only training with differential privacy gives a formal guarantee.

#### 12

uk: Аналітикам потрібна синтетична таблиця, у якій зберігається звʼязок між віком клієнта і сумою покупок. Чи підходить Faker?
en: Analysts need a synthetic table that preserves the relationship between customer age and purchase amount. Is Faker suitable?

- [x] uk: Ні: Faker дає правдоподібні за форматом значення, але не кореляції
  en: No: Faker gives format-realistic values but not the correlations
- [ ] uk: Так, якщо задати `Faker.seed()`, щоб значення відтворювалися
  en: Yes, if you set `Faker.seed()` so that the values are reproducible
- [ ] uk: Так: Faker вивчає розподіли з реальної таблиці під час ініціалізації
  en: Yes: Faker learns the distributions from the real table on initialisation
- [ ] uk: Ні: Faker уміє генерувати лише імена та адреси, а числа не вміє
  en: No: Faker can only generate names and addresses, not numbers

why.uk: Faker не бачить реальних даних: кожне значення генерується незалежно за шаблоном провайдера, тож він добрий для тестів і демо, але не для аналітики. Для збереження розподілів і звʼязків потрібні моделі, навчені на даних (наприклад, синтезатори SDV), з усіма ризиками приватності.
why.en: Faker never sees real data: each value is generated independently from a provider's template, so it suits tests and demos but not analytics. Preserving distributions and relationships takes models trained on the data (for example, SDV synthesizers), with all the privacy risks that brings.

#### 13

uk: Питання для eval RAG згенеровано з окремих чанків, і retrieval на них має recall@5 майже 100%. Чому на реальних запитах він може бути значно нижчим?
en: Questions for a RAG eval were generated from individual chunks, and retrieval on them gets almost 100% recall@5. Why can it be much lower on real queries?

- [ ] uk: Бо recall@5 на синтетичних питаннях рахується за іншою формулою
  en: Because recall@5 on synthetic questions is computed with a different formula
- [x] uk: Бо питання повторюють слова чанка, а користувачі формулюють інакше
  en: Because questions reuse the chunk's wording, and users phrase things differently
- [ ] uk: Бо реальні запити довші, а embedding-моделі погано працюють з довгими
  en: Because real queries are longer and embedding models handle long ones poorly
- [ ] uk: Бо генератор бачив увесь корпус і створив питання до всіх документів
  en: Because the generator saw the whole corpus and wrote questions for all documents

why.uk: Генератор бере лексику просто з чанка, тож і BM25, і embeddings легко знаходять джерело. Реальні запити коротші, розмовні й без термінів документа; допомагають перефразування іншою лексикою і перевірка на вибірці справжніх запитів.
why.en: The generator takes its vocabulary straight from the chunk, so both BM25 and embeddings find the source easily. Real queries are shorter, conversational and lack the document's terms; paraphrasing with different vocabulary and checking on a sample of real queries help.

#### 14

uk: Конвеєр генерує 100k прикладів у JSON і фільтрує їх. У якому порядку найрозумніше ставити перевірки?
en: A pipeline generates 100k JSON examples and filters them. In what order is it most sensible to place the checks?

- [ ] uk: Спершу LLM-judge, бо він ловить усе, а прості правила після нього вже зайві
  en: The LLM judge first, since it catches everything and simple rules become redundant
- [ ] uk: Спершу ручний перегляд усіх прикладів, далі автоматичні фільтри
  en: Manual review of all examples first, then the automated filters
- [ ] uk: Порядок не важливий, бо всі фільтри зрештою однаково застосовуються до всього
  en: Order does not matter, since every filter is eventually applied to everything
- [x] uk: Дешеві правила (схема, довжина, мова, дедуп), далі judge, далі вибірка людям
  en: Cheap rules (schema, length, language, dedup), then the judge, then a human sample

why.uk: Кожен етап зменшує обсяг для наступного, дорожчого: правила й дедуплікація майже безкоштовні, judge коштує виклику моделі, а люди переглядають лише вибірку. Порядок впливає на вартість, навіть якщо набір прийнятих прикладів той самий.
why.en: Each stage shrinks the volume for the next, costlier one: rules and dedup are almost free, the judge costs a model call, and people review only a sample. Order drives the cost even when the set of accepted examples is the same.

#### 15

uk: Меншу модель донавчають (fine-tuning) на відповідях сильнішої моделі-вчителя. Що з цього правда?
en: A smaller model is fine-tuned on the answers of a stronger teacher model. Which of these is true?

- [ ] uk: Учень гарантовано перевершить учителя, бо вчиться на відібраних відповідях
  en: The student is guaranteed to surpass the teacher because it learns from selected answers
- [ ] uk: Помилки вчителя не передаються, бо учень вчить лише стиль, а не факти
  en: The teacher's errors do not transfer, since the student learns only style, not facts
- [x] uk: Учень успадковує помилки й упередження вчителя, тож дані треба фільтрувати
  en: The student inherits the teacher's errors and biases, so the data must be filtered
- [ ] uk: Fine-tuning на чужих відповідях можливий лише для моделей однієї родини
  en: Fine-tuning on another model's answers is only possible within one model family

why.uk: Учень імітує розподіл відповідей учителя разом з його галюцинаціями, упередженнями та манерою. Тому відповіді вчителя перевіряють і фільтрують так само, як будь-яку синтетику, а метрики рахують на реальних даних.
why.en: The student imitates the teacher's answer distribution along with its hallucinations, biases and manner. So the teacher's answers are checked and filtered like any synthetic data, and metrics are computed on real data.

### Quiz: advanced

#### 1

uk: Класифікатор навчено на 95% синтетичних і 5% реальних прикладів. На синтетичному тесті він чудовий, у production — слабкий. Що найімовірніше і що робити?
en: A classifier was trained on 95% synthetic and 5% real examples. It is excellent on a synthetic test set and weak in production. What is most likely, and what do you do?

- [x] uk: Синтетика не схожа на production; оцінювати на реальних held-out даних
  en: Synthetic data differs from production; evaluate on real held-out data
- [ ] uk: Модель замала; перейти на більшу базову модель тієї самої родини
  en: The model is too small; switch to a larger base model of the same family
- [ ] uk: Замало епох; навчати ще кілька епох на точно тій самій суміші даних
  en: Too few epochs; train for several more epochs on exactly the same data mix
- [ ] uk: У синтетиці забагато різноманітності; перегенерувати все з temperature 0
  en: The synthetic data is too diverse; regenerate it all with temperature 0

why.uk: Тест із того самого генератора вимірює, як модель вивчила синтетичний розподіл, а не production. Метрики рахують лише на реальних held-out даних, а розбіжності (лексика, довжина, шум, рідкісні класи) показують, що змінити в генерації.
why.en: A test set from the same generator measures how well the model learned the synthetic distribution, not production. Metrics are computed only on real held-out data, and the gaps (vocabulary, length, noise, rare classes) show what to change in generation.

#### 2

uk: Щомісяця команда генерує дані останньою fine-tuned моделлю і навчає наступну версію лише на них, замінюючи попередні. Після кількох раундів відповіді стали одноманітними, а рідкісні випадки ламаються. Що допоможе найбільше?
en: Every month the team generates data with the latest fine-tuned model and trains the next version only on it, replacing the previous data. After several rounds answers have become uniform, and rare cases break. What helps most?

- [ ] uk: Підвищити temperature семплінгу, щоб наступне покоління даних було різноманітнішим
  en: Raise the sampling temperature so that the next generation of data is more varied
- [ ] uk: Генерувати щораунду вдвічі більше даних тією самою моделлю
  en: Generate twice as much data with the same model every round
- [x] uk: Зберігати реальні дані й накопичувати синтетику разом з ними, а не замінювати
  en: Keep the real data and accumulate synthetic data alongside it instead of replacing it
- [ ] uk: Щораунду робити поріг judge-фільтра суворішим, щоб лишалися лише найкращі дані
  en: Make the judge filter's threshold stricter every round so only the best data survives

why.uk: Це класичний model collapse при заміні даних: кожне покоління втрачає частину хвостів. Дослідження показують, що накопичення даних разом з реальними уникає колапсу, а temperature, обсяг і суворіший фільтр не повертають втрачені випадки.
why.en: This is classic model collapse under data replacement: each generation loses part of the tails. Research shows that accumulating data together with real data avoids collapse, while temperature, volume and a stricter filter do not bring back the lost cases.

#### 3

uk: Judge-фільтр відкидає 60% згенерованих прикладів, а прийнятий набір складається переважно з простих кейсів. Що відбувається?
en: A judge filter rejects 60% of the generated examples, and the accepted set is mostly easy cases. What is happening?

- [ ] uk: Judge надто мʼякий; зробити його рубрику суворішою, щоб відсіювати більше слабких прикладів
  en: The judge is too lenient; make its rubric stricter so that more weak examples are dropped
- [ ] uk: Генератор надто сильний; взяти слабшу модель
  en: The generator is too strong; use a weaker model
- [ ] uk: Усе гаразд: висока частка відкинутих завжди означає високу якість прийнятого набору
  en: Everything is fine: a high reject rate always means the accepted set is of high quality
- [x] uk: Фільтр упереджений до простих кейсів; дивитися відсів за сегментами й калібрувати judge
  en: The filter is biased towards easy cases; check rejects per segment and calibrate the judge

why.uk: Фільтр змінює розподіл: якщо складні кейси частіше відкидаються, набір збіднюється саме там, де він найпотрібніший. Частка відсіву за сегментами та калібрування judge на людських мітках показують, чи відкинуто погані приклади, чи складні.
why.en: A filter changes the distribution: if hard cases are rejected more often, the set is depleted exactly where it is needed most. The reject rate per segment and calibrating the judge on human labels show whether bad or merely hard examples were dropped.

#### 4

uk: Потрібно 200k прикладів, а генерація frontier-моделлю в синхронному режимі виходить задорогою. Що розумно зробити?
en: You need 200k examples, and generating them synchronously with a frontier model is too expensive. What is a sensible plan?

- [ ] uk: Взяти найменшу модель для всього: перевірки якості відсіють помилки
  en: Use the smallest model for everything: quality checks will filter out the errors
- [x] uk: Налаштувати prompts на вибірці, далі Batch API і дешевша модель, де вона проходить eval
  en: Tune prompts on a sample, then a Batch API and a cheaper model where it passes the eval
- [ ] uk: Генерувати все синхронно з максимальним паралелізмом, щоб завершити все за одну годину
  en: Generate everything synchronously with maximum parallelism to finish within a single hour
- [ ] uk: Згенерувати 20k прикладів frontier-моделлю і повторити кожен десять разів
  en: Generate 20k examples with the frontier model and repeat each one ten times

why.uk: Ітерації над prompts дешеві на малій вибірці, Batch API зменшує ціну вдвічі, а дешевша модель годиться там, де її вихід проходить ті самі перевірки якості. Найменша модель для всього дає надто багато браку, а повтори прикладів не додають різноманітності й ведуть до overfitting.
why.en: Iterating on prompts is cheap on a small sample, a Batch API halves the price, and a cheaper model works wherever its output passes the same quality checks. The smallest model for everything yields too many rejects, and repeating examples adds no diversity and leads to overfitting.

#### 5

uk: Eval-набір згенеровано моделлю родини X, і на ньому моделі X обходять конкурентів значно більше, ніж на реальних запитах. Що найімовірніше?
en: An eval set was generated by a model of family X, and on it X models beat competitors by far more than on real queries. What is most likely?

- [ ] uk: Моделі X справді сильніші, а реальні запити просто надто зашумлені для чесного порівняння
  en: X models really are stronger, and real queries are just too noisy for a fair comparison
- [x] uk: Набір відбиває знання й стиль генератора; додати інші генератори й реальні дані
  en: The set mirrors the generator's knowledge and style; add other generators and real data
- [ ] uk: Набір замалий для висновків; згенерувати вдесятеро більше тією самою моделлю
  en: The set is too small to conclude; generate ten times more with the same model
- [ ] uk: Синтетичні питання надто складні для всіх моделей, крім самої родини X
  en: The synthetic questions are too hard for every model except family X itself

why.uk: Генератор пише питання, на які сам уміє відповідати, і еталонні відповіді у власному стилі, тож набір упереджений на користь своєї родини, а judge тієї ж родини посилює ефект. Змішують кілька генераторів, перевіряють людьми і звіряють з реальними запитами.
why.en: The generator writes questions it can answer itself and reference answers in its own style, so the set is biased towards its own family, and a judge from the same family amplifies the effect. Mix several generators, review with people and compare against real queries.

#### 6

uk: У циклі Self-Instruct частка прийнятих кандидатів (ROUGE-L < 0.7 до наявних) упала з 80% до 5%. Що найкраще зробити?
en: In a Self-Instruct loop the acceptance rate of candidates (ROUGE-L < 0.7 against existing ones) fell from 80% to 5%. What is the best move?

- [ ] uk: Підняти поріг ROUGE-L до 0.9, щоб знову приймати більше кандидатів
  en: Raise the ROUGE-L threshold to 0.9 to accept more candidates again
- [ ] uk: Генерувати вдесятеро більше кандидатів, доки пул не досягне потрібного розміру
  en: Generate ten times more candidates until the pool reaches the target size
- [ ] uk: Підняти temperature до максимуму, щоб генератор видавав незвичніші задачі
  en: Raise temperature to the maximum so the generator produces more unusual tasks
- [x] uk: Розширити простір генерації: нові виміри, теми, personas і seeds
  en: Widen the generation space: new dimensions, topics, personas and seeds

why.uk: Генератор вичерпав простір, заданий seeds і prompt-ом, і крутиться навколо наявних задач. Вищий поріг пропустить майже-дублікати, більше спроб лише спалює бюджет, а максимальна temperature додає шум; нові осі генерації дають справжню різноманітність.
why.en: The generator has exhausted the space defined by the seeds and the prompt and keeps circling the existing tasks. A higher threshold lets near-duplicates in, more attempts just burn budget, and maximum temperature adds noise; new generation axes give real diversity.

#### 7

uk: Для аналізу шахрайства (0.1% транзакцій) хочуть поділитися синтетичною таблицею, згенерованою з differential privacy при малому ε. Яка головна проблема?
en: For fraud analysis (0.1% of transactions) a team wants to share a synthetic table generated with differential privacy at a small ε. What is the main problem?

- [x] uk: Шум DP найбільше спотворює рідкісні групи, тож саме шахрайство може зникнути
  en: DP noise distorts rare groups the most, so the fraud itself may vanish
- [ ] uk: Мале ε дає слабкий захист, тож шахраїв можна буде ідентифікувати
  en: A small ε gives weak protection, so fraudsters could be identified
- [ ] uk: DP гарантує точність лише для числових колонок, а категоріальні повністю губляться
  en: DP guarantees accuracy only for numeric columns, while categorical ones are lost
- [ ] uk: DP-синтезатори не підтримують таблиці з понад мільйоном рядків
  en: DP synthesizers do not support tables with over a million rows

why.uk: Менше ε — сильніша приватність і більше шуму, а рідкісні підгрупи мають найменше сигналу, щоб пережити цей шум. Тож для задач про рідкісні події DP-синтетика може бути марною, і компроміс privacy/utility перевіряють на цільовій метриці.
why.en: A smaller ε means stronger privacy and more noise, and rare subgroups have the least signal to survive that noise. So for rare-event tasks DP synthetic data can be useless, and the privacy/utility trade-off is checked on the target metric.

#### 8

uk: Ви генеруєте набір кількома моделями, плануєте опублікувати його відкрито й навчати на ньому комерційну модель. Що зробити щодо умов використання?
en: You generate a dataset with several models, plan to publish it openly and train a commercial model on it. What should you do about terms of use?

- [ ] uk: Нічого: outputs моделей не захищені авторським правом, тож обмежень немає
  en: Nothing: model outputs are not copyrighted, so there are no restrictions
- [ ] uk: Перефразувати всі приклади іншою моделлю, щоб зняти умови першої
  en: Paraphrase every example with another model to lift the first one's terms
- [x] uk: Перевірити ліцензію й terms кожного генератора і зберігати генератор у метаданих
  en: Check each generator's license and terms and keep the generator in metadata
- [ ] uk: Використовувати лише open-weights моделі, бо їхні outputs повністю вільні від умов
  en: Use only open-weights models, since their outputs are completely free of any terms

why.uk: Умови різняться: деякі API забороняють навчати конкурентні моделі, а ліцензії частини open-weights моделей ставлять вимоги до похідних моделей. Обмеження діють через договір, а не лише авторське право, і метадані про генератор дозволяють прибрати приклади моделі з невідповідними умовами.
why.en: Terms differ: some APIs forbid training competing models, and the licenses of some open-weights models put requirements on derived models. The restrictions work through contract, not only copyright, and generator metadata lets you remove the examples of a model whose terms do not fit.

#### 9

uk: Для навчання text-to-SQL залишили лише згенеровані пари, де SQL виконується без помилки. Fine-tuned модель пише валідні запити, які часто відповідають не на те питання. Чому і що змінити?
en: For text-to-SQL training only the generated pairs whose SQL runs without error were kept. The fine-tuned model writes valid queries that often answer the wrong question. Why, and what do you change?

- [ ] uk: Даних замало для такої задачі; згенерувати ще більше пар тим самим способом
  en: Too little data for this task; generate many more pairs in exactly the same way
- [ ] uk: Модель замала для SQL; взяти більшу базову модель і навчити на тих самих даних
  en: The model is too small for SQL; train a bigger base model on the same data
- [ ] uk: Запити треба виконувати на production-базі, бо тестова не дає справжніх помилок
  en: Queries must run on the production database, as a test one gives no real errors
- [x] uk: Успішне виконання не означає правильності; звіряти результати й вибірку людьми
  en: Running without error is not correctness; compare results and review a sample

why.uk: Фільтр перевіряє лише синтаксис і відповідність схемі, тож у train потрапили запити, що відповідають на інше питання. Допомагають звірка результату з еталоном або з незалежно згенерованим запитом (self-consistency) і ручний перегляд вибірки.
why.en: The filter only checks syntax and schema validity, so queries answering a different question got into train. Comparing the result with a reference or with an independently generated query (self-consistency) and manually reviewing a sample help.

#### 10

uk: Синтетичний eval RAG складається з пунктів «одне питання — один чанк», асистент набирає 95%, але користувачі скаржаться. Що змінити в наборі?
en: A synthetic RAG eval consists of "one question, one chunk" items, the assistant scores 95%, but users complain. What do you change in the set?

- [ ] uk: Підняти поріг judge-а, щоб оцінка впала до реалістичного рівня
  en: Raise the judge's threshold so the score falls to a realistic level
- [x] uk: Додати типи реальних запитів: multi-hop, неоднозначні й без відповіді в корпусі
  en: Add real query types: multi-hop, ambiguous and unanswerable from the corpus
- [ ] uk: Згенерувати вдесятеро більше питань того самого типу з усіх чанків цього корпусу
  en: Generate ten times more questions of the same type from every chunk of the corpus
- [ ] uk: Замінити генератор на сильнішу модель, щоб питання стали граматичнішими
  en: Replace the generator with a stronger model so the questions are more grammatical

why.uk: Набір перевіряє лише найпростіший сценарій. Розподіл типів беруть з логів реальних запитів, генерують питання на кілька чанків, неоднозначні й поза корпусом (де правильна відповідь — відмова) і рахують метрики окремо за типами.
why.en: The set tests only the simplest scenario. The mix of types comes from real query logs, questions are generated across several chunks, ambiguous and out of corpus (where the right answer is a refusal), and metrics are reported per type.
