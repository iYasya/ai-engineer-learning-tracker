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

- uk: Завантажити публічний REST API (наприклад, issues GitHub-репозиторію) у PostgreSQL через dlt з `dlt.sources.incremental("updated_at")` і `write_disposition="merge"` з `primary_key`; показати, що другий запуск завантажує лише змінені записи і не створює дублікатів.
  en: Load a public REST API (for example, a GitHub repository's issues) into PostgreSQL with dlt using `dlt.sources.incremental("updated_at")` and `write_disposition="merge"` with a `primary_key`; show that the second run loads only changed records and creates no duplicates.
- uk: Вивантажити таблицю PostgreSQL у Parquet-файли з партиціями за датою (Hive-стиль `dt=YYYY-MM-DD/`) і виконати запит із фільтром за датою в DuckDB; порівняти розмір файлів і час запиту з CSV.
  en: Export a PostgreSQL table into Parquet files partitioned by date (Hive-style `dt=YYYY-MM-DD/`) and query them in DuckDB with a date filter; compare file size and query time with CSV.
- uk: Описати в Dagster три assets із залежностями (сирі документи, розпарсений текст, чанки для embeddings), матеріалізувати їх з UI і переглянути lineage у графі assets.
  en: Define three Dagster assets with dependencies (raw documents, parsed text, chunks for embedding), materialize them from the UI and inspect the lineage in the asset graph.
- uk: Додати до assets `DailyPartitionsDefinition`, запустити backfill за останні 30 днів і показати, що повторна матеріалізація однієї партиції перезаписує дані лише цього дня, не зачіпаючи інші.
  en: Add a `DailyPartitionsDefinition` to the assets, run a backfill for the last 30 days, and show that re-materializing one partition overwrites only that day's data without touching the others.
- uk: В Airflow 3 зʼєднати два DAG через Asset: producer оновлює asset `documents`, а DAG переобчислення embeddings запускається за оновленням asset, а не за розкладом; список файлів обробити через dynamic task mapping (`.expand()`).
  en: In Airflow 3, connect two DAGs through an Asset: the producer updates the `documents` asset, and the re-embedding DAG is triggered by the asset update instead of a time schedule; process a list of files with dynamic task mapping (`.expand()`).
- uk: Додати sensor (Dagster або Airflow), який запускає обробку, коли в бакеті S3 або MinIO зʼявляються нові файли, з cursor, щоб після перезапуску файли не пропускалися і не оброблялися вдруге; перевірити перезапуском посеред роботи.
  en: Add a sensor (Dagster or Airflow) that starts processing when new files appear in an S3 or MinIO bucket, with a cursor so that after a restart no file is skipped or processed twice; test it with a restart mid-run.

### Project

uk: Конвеєр, що наповнює базу знань для LLM-асистента з трьох джерел (таблиця статей у PostgreSQL, REST API тікет-системи, файли в S3 або MinIO): (1) інкрементальне завантаження: повторний запуск без змін у джерелах завантажує 0 рядків, що підтверджує тест; (2) дані партиційовані за днями, і backfill будь-якого діапазону дат дає той самий результат (кількість рядків і content hashes збігаються); (3) оркестрація в Dagster або Airflow з retries, і збій одного джерела не блокує downstream-обробку інших; (4) усе запускається локально через docker compose (оркестратор, PostgreSQL, MinIO), а CI проганяє конвеєр на фікстурному наборі даних.
en: A pipeline that fills the knowledge base of an LLM assistant from three sources (an articles table in PostgreSQL, a ticket system's REST API, files in S3 or MinIO): (1) incremental loading: a rerun with no source changes loads 0 rows, proven by a test; (2) data is partitioned by day, and a backfill of any date range gives the same result (row counts and content hashes match); (3) orchestration in Dagster or Airflow with retries, where a failure of one source does not block downstream processing of the others; (4) everything runs locally with docker compose (orchestrator, PostgreSQL, MinIO), and CI runs the pipeline on a fixture dataset.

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

- uk: Для 20 PDF з різних джерел автоматично визначити, які сторінки мають текстовий шар, а які є сканами (наприклад, кількість символів з `page.get_text()` у PyMuPDF і наявність зображень на сторінці), і записати результат для кожної сторінки.
  en: For 20 PDFs from different sources, automatically detect which pages have a text layer and which are scans (for example, the character count from PyMuPDF's `page.get_text()` and the presence of images on the page), and record the result per page.
- uk: Витягти текст двоколонкової наукової статті простим `get_text()` і через Docling, показати, де ламається порядок читання (переплетені колонки, колонтитули посеред тексту).
  en: Extract the text of a two-column scientific paper with plain `get_text()` and with Docling, and show where reading order breaks (interleaved columns, headers and footers in the middle of the text).
- uk: Витягти 5 таблиць з фінансових звітів через `extract_tables()` у pdfplumber і через Docling, порівняти точність на рівні клітинок з еталоном, складеним вручну, і окремо описати обʼєднані клітинки та багаторядкові заголовки.
  en: Extract 5 tables from financial reports with pdfplumber's `extract_tables()` and with Docling, compare cell-level accuracy against a hand-made ground truth, and separately describe merged cells and multi-row headers.
- uk: Розпізнати 10 сканованих сторінок Tesseract при 150 і 300 DPI та з різними `--psm`, порахувати CER відносно еталонного тексту (наприклад, через `jiwer`) і зафіксувати найкращі налаштування.
  en: OCR 10 scanned pages with Tesseract at 150 and 300 DPI and with different `--psm` values, compute CER against a reference text (for example, with `jiwer`), and record the best settings.
- uk: Витягти основний вміст 50 вебсторінок через trafilatura і порівняти з `get_text()` з BeautifulSoup: яка частка boilerplate (меню, cookie-банери, футери) лишається в тексті.
  en: Extract the main content of 50 web pages with trafilatura and compare it with BeautifulSoup's `get_text()`: what share of boilerplate (menus, cookie banners, footers) stays in the text.
- uk: Розпарсити 10 складних сторінок (форми, графіки, рукописні примітки) через vision LLM у Markdown за заданою схемою, порівняти з Docling за CER і точністю таблиць і записати вартість і latency на сторінку.
  en: Parse 10 hard pages (forms, charts, handwritten notes) with a vision LLM into Markdown following a given schema, compare with Docling by CER and table accuracy, and record cost and latency per page.
- uk: Прогнати 15 складних сторінок (скани, багатоколонкова верстка, таблиці з обʼєднаними клітинками) через один із сучасних парсерів (MinerU, olmOCR або керований сервіс на кшталт Mistral OCR чи Azure AI Document Intelligence) і через Docling; порівняти CER, точність таблиць, порядок читання, latency та вартість на сторінку і записати, на яких сторінках кожен програє.
  en: Run 15 hard pages (scans, multi-column layout, tables with merged cells) through one modern parser (MinerU, olmOCR or a managed service such as Mistral OCR or Azure AI Document Intelligence) and through Docling; compare CER, table accuracy, reading order, latency and cost per page, and record the pages where each one loses.

### Project

uk: Сервіс конвертації документів у структурований Markdown для RAG-ingestion: (1) приймає PDF (цифрові та скановані), DOCX і HTML і повертає Markdown та JSON із заголовками, таблицями й номерами сторінок для кожного блоку; (2) маршрутизує сторінки: з текстовим шаром — у швидкий парсер, скани — в OCR, складні — у vision LLM, і логує обраний маршрут для кожної сторінки; (3) eval-набір з 30+ сторінок з еталоном рахує CER, точність таблиць і помилки порядку читання та запускається в CI; (4) пошкоджений або захищений паролем файл отримує явний статус помилки і не зупиняє обробку батча.
en: A document-to-structured-Markdown service for RAG ingestion: (1) it accepts PDFs (digital and scanned), DOCX and HTML and returns Markdown and JSON with headings, tables and the page number of every block; (2) it routes pages: pages with a text layer go to a fast parser, scans to OCR, hard pages to a vision LLM, and the chosen route is logged per page; (3) an eval set of 30+ pages with ground truth reports CER, table accuracy and reading-order errors and runs in CI; (4) a corrupted or password-protected file gets an explicit error status and does not stop the batch.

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

- uk: Написати Expectation Suite у GX Core для таблиці `documents` (`document_id` не null і унікальний, `language` з дозволеного списку, довжина тексту в діапазоні, `updated_at` не в майбутньому) і запускати її в конвеєрі так, щоб провал зупиняв downstream-крок.
  en: Write a GX Core Expectation Suite for the `documents` table (`document_id` not null and unique, `language` from an allowed list, text length within a range, `updated_at` not in the future) and run it in the pipeline so that a failure stops the downstream step.
- uk: Описати Pandera `DataFrameModel` для DataFrame з розпарсеними документами (типи, `nullable`, `unique`, `isin`, `in_range`) і викликати `validate(df, lazy=True)` у кроці конвеєра так, щоб некоректні рядки потрапляли у звіт `SchemaErrors.failure_cases`, а крок падав.
  en: Write a Pandera `DataFrameModel` for a DataFrame of parsed documents (types, `nullable`, `unique`, `isin`, `in_range`) and call `validate(df, lazy=True)` in a pipeline step so that bad rows land in the `SchemaErrors.failure_cases` report and the step fails.
- uk: Додати до dbt-моделей generic tests (`unique`, `not_null`, `accepted_values`, `relationships`) і enforced contract для ключової моделі; показати, що зміна типу колонки валить `dbt build`.
  en: Add generic tests (`unique`, `not_null`, `accepted_values`, `relationships`) to dbt models and an enforced contract to a key model; show that changing a column type fails `dbt build`.
- uk: Додати перевірки свіжості та обсягу: alert, якщо останнє завантаження старше N годин або кількість рядків упала більш ніж на 30% від медіани за 7 днів (через asset checks у Dagster або SQL).
  en: Add freshness and volume checks: alert if the latest load is older than N hours or the row count dropped by more than 30% against the 7-day median (with Dagster asset checks or SQL).
- uk: Описати data contract у форматі ODCS YAML для набору `tickets` (схема, власник, правила якості, SLA свіжості) і CI-перевірку, яка звіряє реальну схему producer-а з контрактом.
  en: Write a data contract in ODCS YAML for the `tickets` dataset (schema, owner, quality rules, freshness SLA) and a CI check that compares the producer's actual schema with the contract.
- uk: Надсилати події OpenLineage (START, COMPLETE, FAIL) з кроку конвеєра через Python-клієнт або OpenLineage-провайдер Airflow у Marquez і знайти в графі lineage всі downstream-набори для однієї вихідної таблиці.
  en: Emit OpenLineage events (START, COMPLETE, FAIL) from a pipeline step via the Python client or the Airflow OpenLineage provider to Marquez, and find all downstream datasets of one source table in the lineage graph.
- uk: Застосувати фільтри якості тексту до 10k зібраних з вебу документів (визначення мови, мінімальна кількість слів, частка неалфавітних символів, повторювані рядки) через datatrove або власний код; показати, скільки відкидає кожен фільтр, і вручну переглянути 30 відкинутих документів на хибні спрацювання.
  en: Apply text-quality filters to 10k web-scraped documents (language identification, minimum word count, share of non-alphabetic characters, repeated lines) with datatrove or your own code; report how many documents each filter removes, and manually review 30 removed documents for false positives.

### Project

uk: Шар якості для конвеєра бази знань: (1) кожна межа (сирі дані, розпарсений текст, чанки) має версіоновані перевірки (схема, унікальність, свіжість, обсяг, якість тексту), і провал блокуючої перевірки зупиняє публікацію в індекс; (2) для кожного джерела в репозиторії лежить data contract у форматі ODCS, і CI падає на несумісній зміні схеми; (3) lineage від вихідної таблиці до векторного індексу видно в Marquez або схожому UI; (4) відкинуті записи потрапляють у quarantine-таблицю з причиною, а щоденний звіт показує кількість за кожною перевіркою.
en: A quality layer for the knowledge-base pipeline: (1) every boundary (raw data, parsed text, chunks) has versioned checks (schema, uniqueness, freshness, volume, text quality), and a failing blocking check stops publishing to the index; (2) every source has an ODCS data contract in the repository, and CI fails on an incompatible schema change; (3) lineage from the source table to the vector index is visible in Marquez or a similar UI; (4) rejected records go to a quarantine table with the reason, and a daily report shows counts per check.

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

- uk: Згенерувати 200 питань до підтримки одним prompt-ом і через сітку вимірів (persona, намір, складність), порівняти різноманітність за часткою унікальних n-грам і середньою попарною схожістю embeddings.
  en: Generate 200 support questions with a single prompt and with a grid of dimensions (persona, intent, complexity), and compare diversity by the share of distinct n-grams and the mean pairwise embedding similarity.
- uk: Реалізувати цикл у стилі Self-Instruct: 20 вручну написаних seed-задач, генерація нових, відкидання кандидатів з ROUGE-L > 0.7 до будь-якої вже наявної; побудувати графік, як частка прийнятих падає з ростом пулу.
  en: Implement a Self-Instruct-style loop: 20 hand-written seed tasks, generation of new ones, rejecting candidates with ROUGE-L > 0.7 against any existing task; plot how the acceptance rate falls as the pool grows.
- uk: Згенерувати трійки «питання, відповідь, контекст» з 30 документів власного корпусу (генератор Ragas або власний prompt) і вручну перевірити 50: яка частка має відповідь лише в наданому контексті, яка тривіальна (копія речення), яка хибна.
  en: Generate question-answer-context triples from 30 documents of your own corpus (the Ragas generator or your own prompt) and manually check 50: what share is answerable only from the given context, what share is trivial (a copied sentence), what share is wrong.
- uk: Еволюціонувати 50 простих інструкцій у стилі Evol-Instruct (додати обмеження, поглибити, конкретизувати) і перевірити judge-ем і вручну, скільки з них стали нерозвʼязними або суперечливими.
  en: Evolve 50 simple instructions in the Evol-Instruct style (add constraints, deepen, concretise) and check with a judge and by hand how many of them became unsolvable or contradictory.
- uk: Створити синтетичну заміну таблиці клієнтів з PII (імена, emails, адреси) через Faker зі збереженням форматів і звʼязків між таблицями для тестів і демо; перевірити скриптом, що жодне реальне значення не потрапило в результат.
  en: Build a synthetic stand-in for a customer table with PII (names, emails, addresses) using Faker, preserving formats and relationships between tables for tests and demos; check with a script that no real value made it into the result.
- uk: Згенерувати 5k прикладів через Batch API (OpenAI або Anthropic) з `custom_id` для кожного запиту, повторно надіслати лише невдалі й прострочені запити і записати для кожного прикладу модель, версію prompt і seed у метадані; перевірити, що після повтору немає ні пропусків, ні дублікатів.
  en: Generate 5k examples via a Batch API (OpenAI or Anthropic) with a `custom_id` per request, resubmit only the failed and expired requests, and record the model, prompt version and seed of every example in its metadata; check that after the retry there are no gaps and no duplicates.

### Project

uk: Генератор синтетичного набору для eval і fine-tuning асистента підтримки: (1) конфіг генерації (виміри, seeds, модель, версії prompts) версіонований, і кожен приклад має метадані про походження; (2) конвеєр дедуплікує і фільтрує приклади відкаліброваним judge-ем і звітує частку тих, що пройшли кожен фільтр; (3) 100 випадкових прикладів переглянуто вручну із записаною часткою прийнятих, а набір не перетинається з held-out набором реальних даних; (4) порівняння показує вплив синтетичних даних на downstream-метрику проти baseline лише на реальних даних.
en: A synthetic dataset generator for the eval and fine-tuning of a support assistant: (1) the generation config (dimensions, seeds, model, prompt versions) is versioned, and every example carries provenance metadata; (2) the pipeline deduplicates and filters examples with a calibrated judge and reports the pass rate of every filter; (3) 100 random examples are reviewed by hand with the acceptance rate recorded, and the set does not overlap the held-out real-data set; (4) a comparison shows the effect of the synthetic data on a downstream metric against a real-data-only baseline.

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
