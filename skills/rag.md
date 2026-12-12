# RAG Engineer

uk: RAG Engineer
en: RAG Engineer
order: 2

## Summary

uk: Будує системи, що відповідають на питання з власних даних компанії: ingestion документів, embeddings, векторний і гібридний пошук, reranking та генерацію з цитатами. Відповідає за якість retrieval, правдивість відповідей, контроль доступу до даних і latency та вартість RAG у production.
en: Builds systems that answer questions from a company's own data: document ingestion, embeddings, vector and hybrid search, reranking and generation with citations. Owns retrieval quality, answer faithfulness, data access control, and the latency and cost of RAG in production.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| async-python | 2 | 3 |
| testing | 2 | 3 |
| backend-api | 3 | 4 |
| api-design | 2 | 3 |
| sql-postgres | 3 | 4 |
| docker-ci | 2 | 3 |
| messaging-event-driven | 2 | 3 |
| llm-basics | 3 | 4 |
| llm-apis | 3 | 4 |
| prompt-engineering | 2 | 3 |
| eval-design | 3 | 4 |
| llm-cost-latency | 2 | 3 |
| embeddings | 3 | 4 |
| vector-search | 3 | 4 |
| chunking-ingestion | 3 | 4 |
| retrieval-quality | 3 | 4 |
| rag-pipelines | 3 | 4 |
| graph-rag | 1 | 3 |
| search-relevance | 2 | 3 |
| ai-system-design | 2 | 4 |
| prompt-injection | 2 | 3 |
| structured-output | 2 | 3 |
| tool-calling | 2 | 3 |
| llm-observability | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: embeddings

uk: Embedding-моделі
en: Embedding models
requires: llm-basics

### Description

uk: Від word embeddings (один фіксований вектор на слово) до sentence embeddings: текст → токени → контекстні вектори токенів → pooling в один вектор, cosine similarity як міра близькості і semantic search як пошук за змістом, а не за збігом слів. Як працюють bi-encoder embedding-моделі і як обрати модель: розмірність, ліміт довжини input, нормалізація та метрики подібності, asymmetric prompts для запитів і документів. Matryoshka-скорочення розмірності, quantization векторів, порівняння моделей на власних даних, а не лише за MTEB, і batch-обчислення embeddings з урахуванням вартості.
en: From word embeddings (one fixed vector per word) to sentence embeddings: text → tokens → contextual token vectors → pooling into one vector, cosine similarity as the closeness measure, and semantic search as search by meaning rather than by matching words. How bi-encoder embedding models work and how to choose one: dimensionality, input length limit, normalisation and similarity metrics, asymmetric prompts for queries and documents. Matryoshka dimension shortening, vector quantization, comparing models on your own data rather than only on MTEB, and batch embedding with cost in mind.

### Sources

- [OpenAI: Vector embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [Sentence Transformers: Computing embeddings](https://sbert.net/examples/sentence_transformer/applications/computing-embeddings/README.html)
- [MTEB: Massive Text Embedding Benchmark (repo)](https://github.com/embeddings-benchmark/mteb)
- [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard)
- [Matryoshka Representation Learning (arXiv)](https://arxiv.org/abs/2205.13147)
- [Voyage AI: Text embeddings](https://docs.voyageai.com/docs/embeddings)

### Tasks

- uk: Взяти 1000 текстів (наприклад, перші 1000 рядків датасету `ag_news` з Hugging Face — той самий корпус у задачах 5, 7, 8), отримати embeddings через `text-embedding-3-small` (платно, < $0.01) і sentence-transformers `all-MiniLM-L6-v2` та записати таблицю модель | розмірність | середня L2-норма | секунди на 1000 текстів.
  en: Take 1000 texts (e.g., the first 1000 rows of the Hugging Face `ag_news` dataset; reuse this corpus in tasks 5, 7 and 8). Embed them with `text-embedding-3-small` (paid, < $0.01) and sentence-transformers `all-MiniLM-L6-v2`. Record a table: model | dim | mean L2 norm | seconds per 1000 texts.
- uk: Показати на прикладі, що для нормалізованих векторів dot product і cosine similarity дають однакове ранжування, а для ненормалізованих — різне.
  en: Show with an example that for normalised vectors dot product and cosine similarity give the same ranking, and for unnormalised vectors they do not.
- uk: Взяти 30 пар «питання — абзац» із SQuAD v2 `validation` плюс 300 інших абзаців як шум, закодувати `intfloat/multilingual-e5-small` з префіксами `query: `/`passage: ` і без них та записати hit@5 (n/30) для обох варіантів.
  en: Take 30 question-paragraph pairs from SQuAD v2 `validation` plus 300 other paragraphs as distractors. Encode them with `intfloat/multilingual-e5-small` with and without the `query: `/`passage: ` prefixes, and record hit@5 (n/30) for both.
- uk: На наборі SQuAD із задачі 3 отримати embeddings `text-embedding-3-large` з `dimensions` 256, 1024 і 3072 та записати таблицю розмірність | hit@5 | байтів на вектор (float32) | MB на 1M векторів. (Платний API, < $0.05.)
  en: On the SQuAD set from task 3, embed with `text-embedding-3-large` at `dimensions` 256, 1024 and 3072. Record a table: dims | hit@5 | bytes per vector (float32) | MB per 1M vectors. (Paid API, < $0.05.)
- uk: Квантизувати 1000 локальних float32-векторів із задачі 1 через `quantize_embeddings(precision="int8")` і `"ubinary"`; для 50 запитів порівняти top-10 (int8 — dot product, binary — Hamming distance) з float32 і записати таблицю precision | байтів на вектор | середній збіг top-10.
  en: Quantize the 1000 local float32 vectors from task 1 with `quantize_embeddings(precision="int8")` and `"ubinary"`. For 50 queries, compare the top-10 (int8 by dot product, binary by Hamming distance) with float32. Record a table: precision | bytes per vector | mean top-10 overlap.
- uk: Зібрати 50 пар «запит — релевантний документ» з робочого домену (наприклад, заголовок тікета → стаття бази знань), порівняти `text-embedding-3-small`, `intfloat/multilingual-e5-base` і `BAAI/bge-m3` та записати таблицю модель | hit@5 | MRR | $ за 1M tokens | p50 latency запиту плюс 2-3 речення з вибором. (Платний API, < $0.01.)
  en: Collect 50 query-relevant-document pairs from your work domain (e.g., ticket title → knowledge-base article). Compare `text-embedding-3-small`, `intfloat/multilingual-e5-base` and `BAAI/bge-m3`, and record a table: model | hit@5 | MRR | $ per 1M tokens | p50 query latency, plus 2-3 sentences on the choice. (Paid API, < $0.01.)
- uk: Зберегти embeddings 500–1000 документів локально (`.npy` і файл з `id`), реалізувати cosine similarity вручну в NumPy і top-k пошук за текстовим запитом перебором; звірити scores з `util.cos_sim` із sentence-transformers.
  en: Store the embeddings of 500-1000 documents locally (an `.npy` file plus a file of `id`s), implement cosine similarity by hand in NumPy and a brute-force top-k search by text query; check the scores against `util.cos_sim` from sentence-transformers.
- uk: Порівняти keyword search (BM25, наприклад `rank_bm25`) і semantic search на тих самих документах і 20 запитах: виписати, які запити виграє кожен підхід (синоніми й перефразування проти точних кодів і назв).
  en: Compare keyword search (BM25, for example `rank_bm25`) with semantic search on the same documents and 20 queries: list which queries each approach wins (synonyms and paraphrases versus exact codes and names).

### Project

uk: Semantic search над документацією FastAPI (Markdown-файли `docs/en/docs` з репозиторію fastapi, розбиті за секціями `##` на 500–1000 документів) як CLI або HTTP-сервіс: (1) embeddings рахуються пакетами з retry на rate limit і зберігаються локально разом з `id` документа, назвою моделі та розмірністю, а повторний запуск перераховує лише нові чи змінені документи (кеш за хешем `(text, model, dimensions)`, перевірено тестом); (2) cosine similarity і top-k пошук реалізовані вручну, а тест звіряє scores з `util.cos_sim` із sentence-transformers; (3) запит, закодований іншою моделлю чи розмірністю, ніж індекс, відхиляється; (4) keyword search (BM25) працює через той самий інтерфейс, а звіт на 30+ розмічених вручну запитах (половина — перефразування, половина — точні назви на кшталт `Depends` чи `HTTPException`) дає таблицю система (BM25, `text-embedding-3-small`, одна локальна модель, наприклад `intfloat/multilingual-e5-base`) | hit rate@5 | MRR | p50 latency запиту | $ за 1M токенів і щонайменше 3 запити, де виграє кожен підхід. (Платний API, < $0.05.)
en: Semantic search over the FastAPI docs (the Markdown files of `docs/en/docs` in the fastapi repo, split by `##` section into 500-1000 documents) as a CLI or HTTP service: (1) embeddings are computed in batches with retries on rate limits and stored locally with the document `id`, model name and dimensionality, and a rerun recomputes only new or changed documents (a cache keyed by the hash of `(text, model, dimensions)`, verified by a test); (2) cosine similarity and top-k search are implemented by hand, and a test checks the scores against sentence-transformers `util.cos_sim`; (3) a query encoded with a different model or dimensionality than the index is rejected; (4) keyword search (BM25) works through the same interface, and a report on 30+ hand-labelled queries (half paraphrases, half exact names such as `Depends` or `HTTPException`) gives a table system (BM25, `text-embedding-3-small`, one local model such as `intfloat/multilingual-e5-base`) | hit rate@5 | MRR | p50 query latency | $ per 1M tokens, plus at least 3 queries won by each approach. (Paid API, < $0.05.)

### Quiz: basic

#### 1

uk: Модель sentence-transformers має `max_seq_length` = 512, а ви кодуєте текст на 2000 токенів. Що відбудеться?
en: A sentence-transformers model has `max_seq_length` = 512, and you encode a 2000-token text. What happens?

- [x] uk: Текст обріжеться до ліміту, і решта не вплине на вектор
  en: The text is cut at the limit; the rest does not affect the vector
- [ ] uk: Бібліотека сама поділить текст і усереднить вектори частин
  en: The library splits the text itself and averages the vectors of the parts
- [ ] uk: Модель поверне вектор більшої розмірності для довгого тексту
  en: The model returns a vector of higher dimensionality for a long text
- [ ] uk: Модель стисне весь текст у вектор так само без втрат
  en: The model compresses the whole text into the vector without loss

why.uk: Токени понад `max_seq_length` просто відкидаються, тож хвіст документа «невидимий» для пошуку. Тому довгі тексти ділять на чанки до обчислення embeddings.
why.en: Tokens beyond `max_seq_length` are simply dropped, so the tail of the document is "invisible" to search. That is why long texts are chunked before embedding.

#### 2

uk: Чому для нормалізованих embeddings часто рахують dot product замість cosine similarity?
en: Why is dot product often used instead of cosine similarity for normalised embeddings?

- [ ] uk: Dot product краще враховує довжину документа
  en: Dot product accounts better for document length
- [ ] uk: Cosine similarity не працює для понад 1000 вимірів
  en: Cosine similarity does not work above 1000 dimensions
- [x] uk: Результат той самий, а обчислення дешевше
  en: The result is the same, and it is cheaper to compute
- [ ] uk: Dot product стійкіший до опечаток у запиті
  en: Dot product is more robust to typos in the query

why.uk: Для векторів довжини 1 cosine similarity дорівнює dot product, бо ділити на добуток норм не потрібно. Тому ранжування однакове, а операція простіша.
why.en: For unit-length vectors cosine similarity equals dot product, because there is no need to divide by the product of norms. So the ranking is the same and the operation is simpler.

#### 3

uk: Модель E5 навчена з префіксами `query: ` і `passage: `. Що буде, якщо індексувати документи й шукати без префіксів?
en: An E5 model was trained with `query: ` and `passage: ` prefixes. What happens if you index documents and search without them?

- [ ] uk: Нічого: префікси лише пришвидшують токенізацію довгих документів
  en: Nothing: the prefixes only speed up tokenizing long documents
- [ ] uk: Модель поверне помилку, бо не знайде очікуваний префікс у тексті
  en: The model raises an error because the expected prefix is missing
- [ ] uk: Вектори матимуть іншу розмірність
  en: The vectors will have a different dimensionality
- [x] uk: Recall зазвичай падає, бо input відрізняється від навчання
  en: Recall usually drops, as the input differs from training

why.uk: Asymmetric-моделі вчилися відрізняти короткі запити від довгих документів за префіксом або prompt. Без них модель працює, але гірше розрізняє ролі, і recall знижується.
why.en: Asymmetric models learned to tell short queries from long documents by the prefix or prompt. Without them the model still works but separates the roles worse, and recall drops.

#### 4

uk: Що дає параметр `dimensions` у моделях `text-embedding-3`?
en: What does the `dimensions` parameter of the `text-embedding-3` models give you?

- [ ] uk: Змінює кількість токенів, яку модель читає з тексту
  en: It changes how many input tokens the model reads
- [x] uk: Повертає коротший вектор, що зберігає більшу частину якості
  en: It returns a shorter vector that keeps most of the quality
- [ ] uk: Задає кількість векторів, які повертаються на один текст
  en: It sets how many vectors are returned for every input text
- [ ] uk: Визначає розмір batch для одного запиту до API
  en: It sets the batch size for one API request

why.uk: Ці моделі навчені за підходом Matryoshka: перші виміри несуть найбільше інформації, тому вектор можна скоротити з помірною втратою якості й суттєвою економією памʼяті.
why.en: These models are trained in the Matryoshka style: the first dimensions carry the most information, so the vector can be shortened with a moderate quality loss and a large memory saving.

#### 5

uk: Модель посідає перше місце в загальному рейтингу MTEB. Що з цього правда?
en: A model is ranked first on the overall MTEB leaderboard. Which statement is true?

- [ ] uk: Вона буде найкращою на будь-якому корпусі, домені та мові
  en: It will be the best on any corpus, domain and language
- [ ] uk: Вона обовʼязково перша й у retrieval-задачах MTEB
  en: It is necessarily first on MTEB's retrieval tasks too
- [ ] uk: Її вектори можна змішувати з векторами інших лідерів рейтингу
  en: Its vectors can be mixed with those of other top-ranked models
- [x] uk: Це орієнтир, але на вашому домені її треба перевірити
  en: It is a guide, but you must verify it on your domain

why.uk: MTEB усереднює результати за багатьма задачами й датасетами, а ваш домен, мова й тип запитів можуть сильно відрізнятися. Невеликий власний eval set часто змінює порядок моделей.
why.en: MTEB averages results over many tasks and datasets, while your domain, language and query types may differ a lot. A small eval set of your own often reorders the models.

#### 6

uk: Що дає binary quantization embeddings?
en: What does binary quantization of embeddings give you?

- [ ] uk: Робить вектори сумісними з будь-якою іншою моделлю
  en: It makes the vectors compatible with any other model
- [x] uk: Зменшує обсяг у 32 рази коштом певної втрати точності
  en: It cuts storage 32 times at the cost of some accuracy
- [ ] uk: Підвищує точність, бо відкидає шум у малозначущих вимірах
  en: It raises accuracy, because it drops noise in minor dimensions
- [ ] uk: Скорочує кількість вимірів удвічі без жодних втрат
  en: It halves the number of dimensions with no loss at all

why.uk: Кожен float32-вимір (32 біти) замінюється одним бітом знака. Точність падає, тому часто роблять швидкий пошук по бінарних векторах і rescoring кандидатів повними векторами.
why.en: Each float32 dimension (32 bits) is replaced by one sign bit. Accuracy drops, so a common pattern is a fast search over binary vectors followed by rescoring the candidates with full vectors.

#### 7

uk: Чим sentence embeddings відрізняються від класичних word embeddings на кшталт word2vec?
en: How do sentence embeddings differ from classic word embeddings such as word2vec?

- [ ] uk: Word2vec дає вектор для тексту будь-якої довжини, а sentence-моделі — лише для одного речення
  en: Word2vec embeds text of any length, while sentence models embed only one sentence
- [x] uk: Один вектор на весь текст з урахуванням контексту, а не вектор на слово
  en: One context-aware vector per text, not a fixed vector per word
- [ ] uk: Sentence embeddings завжди мають меншу розмірність, тому вони швидші
  en: Sentence embeddings always have fewer dimensions, so they are faster
- [ ] uk: Вони рахуються без нейромережі, лише за частотами слів у корпусі
  en: They are computed without a neural network, from word frequencies alone

why.uk: Word2vec дає кожному слову один вектор незалежно від контексту, тож «ключ» від дверей і «ключ» API виглядають однаково. Transformer-модель будує контекстні вектори токенів і зводить їх в один вектор тексту, придатний для пошуку за змістом.
why.en: Word2vec gives each word one vector regardless of context, so a river "bank" and a money "bank" look the same. A transformer model builds contextual token vectors and combines them into one vector for the text, suitable for search by meaning.

#### 8

uk: Як sentence-transformers модель отримує один вектор тексту з векторів окремих токенів?
en: How does a sentence-transformers model get one text vector from the vectors of individual tokens?

- [ ] uk: Обирає вектор найрідкіснішого токена як найінформативніший
  en: It picks the rarest token's vector as the most informative one
- [ ] uk: Зшиває вектори всіх токенів в один довгий вектор
  en: It concatenates all token vectors into one long vector
- [x] uk: Pooling: наприклад, середнє векторів токенів
  en: Pooling, for example averaging the token vectors
- [ ] uk: Кодує лише перше речення й відкидає решту тексту
  en: It embeds only the first sentence and drops the rest

why.uk: Модель видає контекстний вектор для кожного токена, а pooling-шар зводить їх в один вектор фіксованої розмірності — найчастіше середнім (mean pooling) або вектором спеціального токена. Тому розмірність не залежить від довжини тексту.
why.en: The model outputs a contextual vector for every token, and a pooling layer combines them into one fixed-size vector, most often by averaging (mean pooling) or by taking a special token's vector. That is why the dimensionality does not depend on the text length.

#### 9

uk: Запит «авто не заводиться» знаходить документ «несправність системи запалювання двигуна», хоча спільних слів у них немає. Чому semantic search так може?
en: The query "car won't start" finds the document "engine ignition system failure", although they share no words. Why can semantic search do this?

- [ ] uk: Модель перед пошуком сама розширює запит синонімами зі словника
  en: The model expands the query with dictionary synonyms before searching
- [ ] uk: Пошук порівнює корені слів, а не слова повністю
  en: The search compares word stems rather than whole words
- [x] uk: Тексти зі схожим змістом мають близькі вектори
  en: Texts with similar meaning get nearby vectors
- [ ] uk: Embedding-модель запамʼятала саме цей документ під час навчання
  en: The embedding model memorised this document during training

why.uk: Модель навчена розміщувати тексти зі схожим змістом поруч у векторному просторі, тож близькість векторів відображає зміст, а не збіг слів. Stemming лише зводить форми слова до кореня і не поєднує різні слова.
why.en: The model is trained to place texts with similar meaning close together in vector space, so vector closeness reflects meaning rather than shared words. Stemming only reduces word forms to a stem and does not link different words.

#### 10

uk: Чому bi-encoder дає змогу заздалегідь порахувати вектори мільйонів документів, а під час пошуку кодувати лише запит?
en: Why does a bi-encoder let you compute vectors for millions of documents in advance and encode only the query at search time?

- [x] uk: Документ і запит кодуються незалежно, порівнюються лише вектори
  en: Document and query are encoded separately; only vectors are compared
- [ ] uk: Вектор документа рахується разом із запитом, а потім кешується
  en: The document vector is computed together with the query, then cached
- [ ] uk: Модель стискає всі документи в один спільний вектор корпусу
  en: The model compresses all documents into one shared corpus vector
- [ ] uk: Запит кодується повільніше, тому документи краще рахувати офлайн
  en: Query encoding is slower, so documents are better computed offline

why.uk: У bi-encoder кожен текст проходить через модель окремо, тож вектор документа не залежить від запиту й рахується один раз під час індексації. Під час пошуку кодується лише запит, а далі лишається порівняння векторів.
why.en: In a bi-encoder each text goes through the model on its own, so a document vector does not depend on the query and is computed once at indexing time. At search time only the query is encoded, and what remains is comparing vectors.

#### 11

uk: Що робить `normalize_embeddings=True` у `model.encode()` з sentence-transformers?
en: What does `normalize_embeddings=True` do in sentence-transformers `model.encode()`?

- [ ] uk: Приводить значення кожного виміру до діапазону від 0 до 1
  en: It maps every dimension value into the range from 0 to 1
- [ ] uk: Скорочує вектор до стандартної розмірності моделі
  en: It shortens the vector to the model's standard dimensionality
- [ ] uk: Прибирає з тексту регістр і пунктуацію перед кодуванням
  en: It strips case and punctuation from the text before encoding
- [x] uk: Ділить вектор на його норму, тож довжина стає 1
  en: It divides the vector by its norm, so its length becomes 1

why.uk: L2-нормалізація зберігає напрям вектора і змінює лише його довжину на 1. Після цього dot product збігається з cosine similarity, а окремі виміри можуть лишатися відʼємними.
why.en: L2 normalisation keeps the vector's direction and only sets its length to 1. After that dot product equals cosine similarity, and individual dimensions can still be negative.

#### 12

uk: Ви квантизуєте float32-embeddings в int8 (scalar quantization). Що відбувається?
en: You quantize float32 embeddings to int8 (scalar quantization). What happens?

- [ ] uk: Кількість вимірів зменшується вчетверо, а значення лишаються float32
  en: The number of dimensions drops fourfold while values stay float32
- [x] uk: Кожен вимір кодується одним байтом, обсяг менший у 4 рази
  en: Each dimension is stored in one byte, so 4x less storage
- [ ] uk: Кожен вимір стає одним бітом знака, обсяг менший у 32 рази
  en: Each dimension becomes one sign bit, so 32x less storage
- [ ] uk: Значення округлюються до цілих, тож якість пошуку не змінюється
  en: Values are rounded to integers, so search quality does not change

why.uk: int8 відображає значення кожного виміру в 256 рівнів за діапазонами, порахованими на калібрувальних даних, тож 4 байти стають одним. Втрата точності зазвичай менша, ніж у binary quantization, де від виміру лишається один біт.
why.en: int8 maps each dimension's value onto 256 levels using ranges computed on calibration data, so 4 bytes become one. The accuracy loss is usually smaller than with binary quantization, which keeps one bit per dimension.

#### 13

uk: Ви надсилаєте в embedding API по 100 текстів в одному запиті замість одного тексту на запит. Як зміниться рахунок за ті самі тексти?
en: You send 100 texts per embedding API request instead of one text per request. How does the bill for the same texts change?

- [ ] uk: Зменшиться приблизно в 100 разів, бо оплата йде за запит
  en: It drops about 100 times, because you pay per request
- [ ] uk: Зросте, бо великі batch тарифікуються за вищою ставкою
  en: It grows, because large batches are billed at a higher rate
- [ ] uk: Зменшиться вдвічі завдяки знижці за обсяг одного запиту
  en: It halves thanks to a volume discount on a single request
- [x] uk: Майже не зміниться: оплата за токени, а не за запити
  en: Barely changes: billing is per token, not per request

why.uk: Embedding API тарифікують за кількістю input-токенів, тож ті самі тексти коштують приблизно стільки ж. Batching зменшує кількість запитів, мережеві накладні витрати й тиск на rate limits, а знижку дає окремий асинхронний Batch API, а не розмір запиту.
why.en: Embedding APIs bill by the number of input tokens, so the same texts cost about the same. Batching cuts the number of requests, network overhead and pressure on rate limits; a discount comes from a separate asynchronous Batch API, not from the request size.

#### 14

uk: Модель навчена за Matryoshka, і ви вручну берете перші 256 вимірів її нормалізованого вектора. Що треба зробити перед пошуком через dot product?
en: A model is Matryoshka-trained, and you manually keep the first 256 dimensions of its normalised vector. What must you do before searching with dot product?

- [x] uk: Знову нормалізувати скорочений вектор до довжини 1
  en: Renormalise the shortened vector to length 1
- [ ] uk: Помножити вектор на 4, щоб компенсувати відкинуті виміри
  en: Multiply the vector by 4 to make up for the dropped dimensions
- [ ] uk: Нічого: перші виміри нормалізованого вектора вже мають довжину 1
  en: Nothing: the first dimensions of a normalised vector already have length 1
- [ ] uk: Перерахувати вектор тією самою моделлю з `max_seq_length=256`
  en: Re-encode with the same model using `max_seq_length=256`

why.uk: Після відкидання вимірів норма стає меншою за 1 і різною для різних текстів, тож dot product уже не дорівнює cosine. Параметр `dimensions` в OpenAI API нормалізує результат сам, а після ручного скорочення нормалізують знову; `max_seq_length` обмежує токени, а не виміри.
why.en: After dropping dimensions the norm falls below 1 and differs between texts, so dot product no longer equals cosine. The OpenAI API `dimensions` parameter normalises the result itself, but after manual shortening you renormalise; `max_seq_length` limits tokens, not dimensions.

#### 15

uk: Модель A повертає 3072-вимірні вектори, модель B — 768-вимірні. Що з цього правда?
en: Model A returns 3072-dimension vectors and model B returns 768-dimension ones. Which statement is true?

- [ ] uk: A завжди точніша, бо більше вимірів вміщує більше змісту
  en: A is always more accurate, since more dimensions hold more meaning
- [ ] uk: Вектори A можна порівнювати з B, відкинувши зайві виміри
  en: A's vectors can be compared with B's by dropping the extra dimensions
- [x] uk: A потребує вчетверо більше памʼяті, а якість треба міряти
  en: A needs four times the memory, and quality must be measured
- [ ] uk: B читає вчетверо коротший текст, ніж модель A
  en: B reads input text four times shorter than A does

why.uk: Розмірність лінійно визначає памʼять і вартість порівняння, але не гарантує кращого пошуку: компактна модель на вашому домені може виграти. Ліміт довжини input не повʼязаний із розмірністю, а вектори різних моделей несумісні.
why.en: Dimensionality linearly drives memory and comparison cost but does not guarantee better search: a compact model may win on your domain. The input length limit is unrelated to dimensionality, and vectors from different models are incompatible.

### Quiz: advanced

#### 1

uk: Індекс має 20M чанків, а ви хочете перейти на кращу embedding-модель без простою пошуку. Як це зробити?
en: An index holds 20M chunks, and you want to switch to a better embedding model without search downtime. How do you do it?

- [ ] uk: Поступово замінювати вектори на місці, поки запити йдуть у той самий індекс
  en: Replace vectors in place gradually while queries keep hitting the same index
- [ ] uk: Перейти на нову модель лише для запитів, а вектори документів не чіпати
  en: Switch only queries to the new model and leave document vectors untouched
- [x] uk: Побудувати новий індекс поруч, перевірити на eval set і перемкнути
  en: Build a new index alongside, check it on an eval set, then switch
- [ ] uk: Писати нові вектори в ту саму колонку з позначкою версії моделі
  en: Write new vectors into the same column, tagged with the model version

why.uk: Вектори різних моделей не можна порівнювати, тому під час поступової заміни пошук ламається. Паралельний індекс дає змогу виміряти якість, перемкнутися атомарно й мати швидкий rollback.
why.en: Vectors from different models cannot be compared, so search breaks during an in-place swap. A parallel index lets you measure quality, switch atomically and keep a quick rollback.

#### 2

uk: Індекс 3072-вимірних float32-векторів перестав вміщатися в RAM, і latency зросла. Що зробити першим?
en: An index of 3072-dimension float32 vectors no longer fits in RAM, and latency has grown. What should you do first?

- [x] uk: Скоротити розмірність чи точність векторів, перевіривши recall
  en: Cut vector dimensions or precision, checking recall
- [ ] uk: Вимкнути ANN-індекс і перейти на exact search, щоб не тримати граф у памʼяті
  en: Drop the ANN index and use exact search so no graph is kept in memory
- [ ] uk: Перейти на embedding-модель з довшим context window
  en: Switch to an embedding model with a longer context window
- [ ] uk: Зберігати вектори як JSON у текстовій колонці
  en: Store the vectors as JSON in a text column

why.uk: Скорочення через `dimensions`, `halfvec` чи int8/binary quantization зменшує памʼять у рази, а втрату якості видно на eval set. Exact search читає ті самі вектори і стає ще повільнішим.
why.en: Shortening via `dimensions`, `halfvec` or int8/binary quantization cuts memory several times over, and the quality loss is visible on an eval set. Exact search reads the same vectors and gets even slower.

#### 3

uk: Корпус і запити — українською та англійською, і користувач може питати однією мовою про документ іншою. Що важливо при виборі моделі?
en: The corpus and queries are in Ukrainian and English, and a user may ask in one language about a document in the other. What matters when choosing a model?

- [ ] uk: Перекладати всі документи англійською — єдиний робочий варіант
  en: Translating all documents into English is the only workable option
- [ ] uk: Тримати окремий індекс для кожної мови й шукати мовою запиту
  en: Keep a separate index per language and search in the query language
- [ ] uk: Брати модель з найбільшою розмірністю, бо вона багатомовна
  en: Take the model with the largest dimensionality, since it is multilingual
- [x] uk: Багатомовна модель зі спільним простором для обох мов
  en: A multilingual model with one shared space for both languages

why.uk: Багатомовні моделі відображають тексти різними мовами в один простір, тож запит українською знаходить англійський документ. Окремі індекси цю здатність втрачають, а розмірність нічого не каже про мови.
why.en: Multilingual models map texts in different languages into one space, so a Ukrainian query finds an English document. Separate indexes lose that ability, and dimensionality says nothing about languages.

#### 4

uk: Початкова індексація 10M чанків через embedding API впирається в rate limits і займає кілька днів. Що допоможе найбільше?
en: The initial indexing of 10M chunks through an embedding API hits rate limits and takes several days. What helps most?

- [ ] uk: Надсилати по одному тексту на запит у більшій кількості потоків
  en: Send one text per request, but across many more parallel threads
- [x] uk: Багато inputs в одному запиті та асинхронний Batch API провайдера
  en: Many inputs per request and the provider's asynchronous Batch API
- [ ] uk: Скоротити кожен текст до перших 50 токенів перед відправкою
  en: Cut every text to its first 50 tokens before sending
- [ ] uk: Рахувати embeddings лише тоді, коли чанк уперше шукають
  en: Compute embeddings only when a chunk is first searched for

why.uk: Embedding endpoints приймають масив inputs, що різко зменшує кількість запитів, а Batch API (наприклад, в OpenAI) обробляє великі обсяги офлайн дешевше й з окремими лімітами. Обрізання псує якість, а лінивий підхід неможливий, бо пошук потребує векторів заздалегідь.
why.en: Embedding endpoints accept an array of inputs, which sharply cuts the number of requests, and a Batch API (for example, OpenAI's) processes large volumes offline more cheaply and with separate limits. Truncation hurts quality, and a lazy approach is impossible because search needs vectors in advance.

#### 5

uk: Внутрішня база знань повна абревіатур і жаргону компанії, і загальна embedding-модель погано знаходить потрібні документи. Є кілька тисяч реальних пар «запит — документ, на який клікнули». Що найперспективніше?
en: An internal knowledge base is full of company abbreviations and jargon, and a general embedding model finds the right documents poorly. You have several thousand real "query — clicked document" pairs. What is most promising?

- [ ] uk: Перейти на модель з більшою розмірністю, нічого не змінюючи в даних
  en: Switch to a model with higher dimensionality, changing nothing in the data
- [ ] uk: Зробити з цих пар lookup-таблицю «запит → документ» замість пошуку
  en: Turn these pairs into a "query → document" lookup table instead of search
- [x] uk: Fine-tune на цих парах з hard negatives і перевіркою на held-out eval
  en: Fine-tune on these pairs with hard negatives, checked on a held-out eval
- [ ] uk: Додати до кожного документа повний глосарій усіх абревіатур компанії
  en: Append the full company glossary of abbreviations to every document

why.uk: Contrastive fine-tuning на реальних парах вчить модель, що абревіатура й повна назва означають одне, а hard negatives — розрізняти схожі документи. Held-out eval показує, чи виграш реальний; глосарій у кожному документі однаково зсуває всі вектори.
why.en: Contrastive fine-tuning on real pairs teaches the model that an abbreviation and its full name mean the same, and hard negatives teach it to separate similar documents. A held-out eval shows whether the gain is real; a glossary in every document shifts all vectors the same way.

#### 6

uk: Юридичні вимоги забороняють передавати тексти документів стороннім API, а корпус — кілька мільйонів чанків. Яке рішення для embeddings найдоречніше?
en: Legal requirements forbid sending document texts to third-party APIs, and the corpus is several million chunks. Which embedding setup fits best?

- [ ] uk: Хостед API, але з вимкненим логуванням запитів
  en: A hosted API, but with request logging turned off
- [x] uk: Open-weight модель у своїй інфраструктурі, обрана на власному eval
  en: An open-weight model in your own infrastructure, picked on your eval
- [ ] uk: Хостед API для запитів, а документи кодувати локально іншою моделлю
  en: A hosted API for queries, with documents encoded locally by another model
- [ ] uk: Відмовитися від embeddings і лишити тільки keyword search
  en: Drop embeddings and keep keyword search only

why.uk: Self-hosted open-weight модель тримає дані у вашому периметрі, а вибір між кандидатами робиться на власному eval set. Запит і документи мусять кодуватися однією моделлю, а вимкнене логування не змінює того, що текст залишає периметр.
why.en: A self-hosted open-weight model keeps the data inside your perimeter, and the choice between candidates is made on your own eval set. Queries and documents must be encoded by the same model, and turning off logging does not change the fact that the text leaves the perimeter.

#### 7

uk: Кеш embeddings має ключ `sha256(text)`. Ви змінили `dimensions` з 1024 на 256 і запустили переіндексацію. Що піде не так?
en: The embedding cache is keyed by `sha256(text)`. You changed `dimensions` from 1024 to 256 and started re-indexing. What goes wrong?

- [ ] uk: Нічого: хеш тексту не змінився, тож вектори лишаються валідними
  en: Nothing: the text hash is unchanged, so the vectors stay valid
- [ ] uk: Кеш автоматично скоротить збережені вектори до 256 вимірів
  en: The cache automatically shortens the stored vectors to 256 dimensions
- [ ] uk: API відхилить запити, бо ці тексти вже кодувалися з іншим значенням `dimensions`
  en: The API rejects requests, as these texts were encoded with other `dimensions`
- [x] uk: Кеш поверне старі 1024-вимірні вектори; в ключі бракує моделі й `dimensions`
  en: The cache returns old 1024-dim vectors; the key lacks model and `dimensions`

why.uk: Вектор залежить не лише від тексту, а й від моделі та її параметрів, тож ключ без них змішує несумісні вектори. Правильний ключ — хеш `(text, model, dimensions)`.
why.en: A vector depends not only on the text but also on the model and its parameters, so a key without them mixes incompatible vectors. The right key is a hash of `(text, model, dimensions)`.

#### 8

uk: Бот має відповідати «не знаю», якщо релевантних документів немає. Команда взяла поріг cosine similarity 0.8 з блог-посту про іншу модель. Що не так?
en: A bot must answer "I don't know" when there are no relevant documents. The team took a cosine similarity threshold of 0.8 from a blog post about another model. What is wrong?

- [ ] uk: Поріг має бути 0.5, бо cosine similarity симетрична
  en: The threshold must be 0.5, because cosine similarity is symmetric
- [x] uk: Scores у кожної моделі свої; поріг калібрують на власному eval
  en: Scores differ per model; calibrate the threshold on your own eval
- [ ] uk: Поріг працює лише для dot product, а не для cosine similarity
  en: A threshold works only for dot product, never for cosine similarity
- [ ] uk: Поріг треба рахувати від середнього score по всьому корпусу
  en: The threshold must come from the corpus-wide average score

why.uk: В одних моделей навіть нерелевантні пари мають високий cosine, в інших релевантні отримують помірні значення, тож чужий поріг нічого не гарантує. Поріг підбирають на парах «релевантний / нерелевантний» для конкретної моделі або спираються на score reranker.
why.en: With some models even irrelevant pairs get a high cosine, while with others relevant ones get moderate values, so a borrowed threshold guarantees nothing. The threshold is tuned on relevant/irrelevant pairs for the specific model, or a reranker score is used instead.

#### 9

uk: Бюджет p95 latency пошуку — 300 мс, і помітну частину забирає виклик embedding API для запиту. Що розумно зробити?
en: The p95 search latency budget is 300 ms, and a noticeable part goes to the embedding API call for the query. What is sensible?

- [ ] uk: Збільшити batch size запитів до API, щоб пришвидшити кожен окремий запит
  en: Raise the API batch size so that each individual query is faster
- [ ] uk: Пропускати embedding запиту й шукати за останнім вектором користувача
  en: Skip the query embedding and search by the user's last vector
- [ ] uk: Обрізати запит до перших 5 токенів, щоб API відповідав швидше
  en: Cut the query to its first 5 tokens so the API answers faster
- [x] uk: Кешувати вектори частих запитів або хостити модель поруч із сервісом
  en: Cache frequent query vectors or host the model near the service

why.uk: Кеш прибирає виклик для повторюваних запитів, а модель у тому самому регіоні чи процесі усуває мережевий round-trip. Запит при цьому кодується тією самою моделлю, що й документи, тож якість не змінюється.
why.en: A cache removes the call for repeated queries, and a model in the same region or process removes the network round-trip. The query is still encoded by the same model as the documents, so quality does not change.

#### 10

uk: Щоб порівняти embedding-моделі, команда згенерувала LLM-ом по питанню до кожного чанка і міряє, чи знаходиться «свій» чанк. Яка головна вада такого eval?
en: To compare embedding models, a team had an LLM generate one question per chunk and measures whether the "own" chunk is found. What is the main flaw of this eval?

- [x] uk: Питання повторюють слова чанка й не схожі на реальні запити
  en: Questions copy the chunk's wording, unlike real user queries
- [ ] uk: Питання надто складні, бо LLM перефразовує їх рідкісними словами
  en: Questions are too hard, as the LLM rephrases them with rare words
- [ ] uk: З одним питанням на чанк не можна порахувати recall@k чи MRR
  en: With one question per chunk, recall@k and MRR cannot be computed
- [ ] uk: LLM підігрує embedding-моделям свого ж провайдера
  en: The LLM favours embedding models from its own provider

why.uk: Згенеровані питання часто копіюють лексику чанка, тож задача стає легшою, ніж у production, і може змістити порядок моделей. Синтетику доповнюють реальними запитами користувачів і перевіряють, що вона схожа на них за стилем і складністю.
why.en: Generated questions often copy the chunk's vocabulary, so the task is easier than in production and can reorder the models. Synthetic data is complemented with real user queries and checked to resemble them in style and difficulty.

## Skill: vector-search

uk: Векторний пошук і pgvector
en: Vector search and pgvector
requires: embeddings, sql-postgres

### Description

uk: Exact та approximate nearest neighbour (ANN) пошук, індекси HNSW і IVFFlat та їхні параметри (`m`, `ef_construction`, `hnsw.ef_search`, `lists`, `ivfflat.probes`), оператори відстані й operator classes у pgvector. Фільтрація за metadata та iterative index scans, `halfvec` і binary quantization, ліміти розмірності індексу (HNSW/IVFFlat індексують `vector` до 2000 вимірів, `halfvec` до 4000; для 3072-вимірних embeddings запросіть менше `dimensions` у моделі або індексуйте cast у `halfvec`), вимірювання recall проти latency і момент, коли варто переходити на окрему vector DB.
en: Exact and approximate nearest neighbour (ANN) search, HNSW and IVFFlat indexes and their parameters (`m`, `ef_construction`, `hnsw.ef_search`, `lists`, `ivfflat.probes`), distance operators and operator classes in pgvector. Metadata filtering and iterative index scans, `halfvec` and binary quantization, index dimension limits (HNSW/IVFFlat index `vector` up to 2000 dimensions and `halfvec` up to 4000; to fit 3072-dim embeddings, request fewer `dimensions` from the model or index a `halfvec` cast), measuring recall against latency, and when a dedicated vector DB is worth it.

### Sources

- [pgvector](https://github.com/pgvector/pgvector)
- [pgvector-python](https://github.com/pgvector/pgvector-python)
- [HNSW: Efficient and robust approximate nearest neighbor search (arXiv)](https://arxiv.org/abs/1603.09320)
- [Faiss wiki](https://github.com/facebookresearch/faiss/wiki)
- [Qdrant: Indexing](https://qdrant.tech/documentation/concepts/indexing/)
- [ANN-Benchmarks](https://ann-benchmarks.com/)

### Tasks

- uk: Запустити `pgvector/pgvector:pg17` у Docker, створити `chunks (id bigint, embedding vector(1536))`, завантажити через `COPY` 100k векторів із HF-датасету `Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-100K` (спершу конвертувати в CSV) і виконати exact top-10 пошук оператором `<=>`; готово, коли запит повертає 10 рядків, а `EXPLAIN` показує Seq Scan.
  en: Run `pgvector/pgvector:pg17` in Docker and create `chunks (id bigint, embedding vector(1536))`. Load 100k vectors from the HF dataset `Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-100K` with `COPY` (convert to CSV first), and run an exact top-10 search with `<=>`. Done when the query returns 10 rows and `EXPLAIN` shows a Seq Scan.
- uk: Створити HNSW-індекс з `vector_cosine_ops`, переконатися через `EXPLAIN ANALYZE`, що запит його використовує, і показати, що запит з оператором `<->` цей індекс не використовує.
  en: Create an HNSW index with `vector_cosine_ops`, confirm with `EXPLAIN ANALYZE` that the query uses it, and show that a query with the `<->` operator does not use this index.
- uk: Порахувати recall@10 approximate пошуку відносно exact на 200 запитах для `hnsw.ef_search` = 20, 40, 100 і 200 та побудувати графік recall проти latency.
  en: Compute recall@10 of approximate search against exact search on 200 queries for `hnsw.ef_search` = 20, 40, 100 and 200, and plot recall against latency.
- uk: Побудувати IVFFlat-індекс з різними `lists` і `ivfflat.probes` та порівняти його з HNSW за часом побудови, розміром (`pg_relation_size`) і recall.
  en: Build an IVFFlat index with different `lists` and `ivfflat.probes` values and compare it with HNSW by build time, size (`pg_relation_size`) and recall.
- uk: Додати колонку `tenant_id` (99% рядків — tenant 1, 1% — tenant 2), перевірити поточне значення `SHOW hnsw.iterative_scan` і `SELECT extversion FROM pg_extension WHERE extname='vector'`, встановити `SET hnsw.iterative_scan = off`, показати, що HNSW-запит з `WHERE tenant_id = 2 ... LIMIT 10` повертає менше 10 рядків, і виправити через `relaxed_order` або partial index `WHERE tenant_id = 2`, записавши кількість рядків і latency до й після.
  en: Add a `tenant_id` column (99% of rows tenant 1, 1% tenant 2). Check the current `SHOW hnsw.iterative_scan` and `SELECT extversion FROM pg_extension WHERE extname='vector'`, then `SET hnsw.iterative_scan = off`. Show that an HNSW query with `WHERE tenant_id = 2 ... LIMIT 10` returns fewer than 10 rows. Fix it with `relaxed_order` or a partial index `WHERE tenant_id = 2`, recording row count and latency before and after.
- uk: Завантажити 3072-вимірну версію датасету (`...-3072-100K`) у `vector(3072)`, спробувати `CREATE INDEX ... USING hnsw` і зберегти помилку про ліміт розмірності; виправити, зберігши перші 1536 вимірів із повторною нормалізацією (так можна скорочувати вектори `text-embedding-3`), і записати recall@10 відносно exact-пошуку по 3072 вимірах на 200 запитах (`halfvec` — у задачі 7).
  en: Load the 3072-dim version of the dataset (`...-3072-100K`) into `vector(3072)`, run `CREATE INDEX ... USING hnsw` and save the dimension-limit error. Fix it by keeping the first 1536 dimensions, renormalised (`text-embedding-3` vectors may be shortened this way), and record recall@10 against exact 3072-dim search on 200 queries. Leave `halfvec` for task 7.
- uk: На 3072-вимірній таблиці побудувати HNSW expression index `((embedding::halfvec(3072)) halfvec_cosine_ops)` і шукати через `ORDER BY embedding::halfvec(3072) <=> $1::halfvec(3072)` (перевірити `EXPLAIN`); записати таблицю варіант (скорочені 1536 із задачі 6 / halfvec 3072) | розмір індексу (`pg_relation_size`) | час побудови | recall@10 на 200 запитах.
  en: On the 3072-dim table, build an HNSW expression index `((embedding::halfvec(3072)) halfvec_cosine_ops)` and query with `ORDER BY embedding::halfvec(3072) <=> $1::halfvec(3072)` (check with `EXPLAIN`). Record a table: variant (shortened 1536 from task 6 / halfvec 3072) | index size (`pg_relation_size`) | build time | recall@10 on 200 queries.

### Project

uk: Сервіс векторного пошуку на PostgreSQL і pgvector над таблицею зі 100k векторів `Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-100K` із task 1, де кожен рядок має синтетичні `tenant_id` (з перекосом 99%/1%, як у task 5) і `doc_type`: (1) endpoint top-k з фільтрами за tenant і типом документа повертає рівно k результатів, якщо їх достатньо в даних, зокрема для tenant з 1% рядків; (2) скрипт benchmark на 200 запитах звітує таблицю config | recall@10 відносно exact search | p95 latency, ms щонайменше для трьох конфігурацій індексу (наприклад, HNSW з двома значеннями `hnsw.ef_search` та IVFFlat) на всіх 100k векторах; (3) Alembic-міграція створює extension, таблицю та HNSW-індекс через `CREATE INDEX CONCURRENTLY`; (4) integration tests на справжньому PostgreSQL з pgvector у контейнері перевіряють, що один tenant ніколи не бачить векторів іншого.
en: A vector search service on PostgreSQL and pgvector over the 100k-vector `Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-100K` table from task 1, where every row has a synthetic `tenant_id` (skewed 99%/1% as in task 5) and `doc_type`: (1) a top-k endpoint with tenant and document-type filters returns exactly k results when the data has enough of them, including for the 1% tenant; (2) a benchmark script on 200 queries reports a table config | recall@10 against exact search | p95 latency, ms for at least three index configurations (for example HNSW at two `hnsw.ef_search` values and IVFFlat) on all 100k vectors; (3) an Alembic migration creates the extension, the table and the HNSW index with `CREATE INDEX CONCURRENTLY`; (4) integration tests on a real PostgreSQL with pgvector in a container check that one tenant never sees another tenant's vectors.

### Quiz: basic

#### 1

uk: Яку відстань обчислює оператор `<=>` у pgvector?
en: Which distance does the `<=>` operator compute in pgvector?

- [ ] L2 (Euclidean) distance
- [ ] Negative inner product
- [ ] L1 (taxicab) distance
- [x] Cosine distance

why.uk: У pgvector `<->` — це L2, `<#>` — negative inner product, `<=>` — cosine distance, а `<+>` — L1. Оператор у запиті має відповідати operator class індексу.
why.en: In pgvector `<->` is L2, `<#>` is negative inner product, `<=>` is cosine distance and `<+>` is L1. The operator in the query must match the index's operator class.

#### 2

uk: Чим approximate nearest neighbour (ANN) пошук відрізняється від exact?
en: How does approximate nearest neighbour (ANN) search differ from exact search?

- [x] uk: Швидший, бо може пропустити частину справжніх сусідів
  en: Faster, because it may miss some of the true neighbours
- [ ] uk: Він точний, але працює лише з нормалізованими векторами
  en: It is exact but works only with normalised vectors
- [ ] uk: Він підтримує лише cosine distance і жодних інших метрик
  en: It supports only cosine distance and no other metrics
- [ ] uk: Він шукає по скороченій версії векторів, а не по повній
  en: It searches a shortened version of the vectors, not the full one

why.uk: ANN-індекси обходять лише частину даних (граф або кластери), тому відповідають за мілісекунди, але recall нижчий за 100%. Цю частку вимірюють порівнянням з exact search.
why.en: ANN indexes visit only part of the data (a graph or clusters), so they answer in milliseconds, but recall is below 100%. That share is measured by comparing with exact search.

#### 3

uk: Що контролює `hnsw.ef_search`?
en: What does `hnsw.ef_search` control?

- [ ] uk: Кількість звʼязків кожного вузла графа під час побудови
  en: The number of links per graph node during the build
- [x] uk: Ширину пошуку кандидатів у графі під час запиту
  en: How wide the candidate search in the graph is at query time
- [ ] uk: Кількість кластерів, які переглядаються під час запиту
  en: The number of clusters scanned during a query
- [ ] uk: Максимальну кількість рядків, яку може повернути один запит
  en: The maximum number of rows a single query is allowed to return

why.uk: `ef_search` задається під час запиту і визначає ширину пошуку в графі. Звʼязки вузлів — це `m` під час побудови, а кластери — параметр IVFFlat.
why.en: `ef_search` is set at query time and defines how wide the graph search is. Node links are `m` at build time, and clusters belong to IVFFlat.

#### 4

uk: Чому IVFFlat-індекс радять створювати, коли в таблиці вже є дані?
en: Why is it advised to create an IVFFlat index once the table already has data?

- [ ] uk: Бо після створення він не підтримує нові INSERT
  en: Because it does not support new INSERTs after creation
- [ ] uk: Бо на порожній таблиці він займає вдвічі більше місця
  en: Because on an empty table it takes twice as much space
- [ ] uk: Бо PostgreSQL блокує таблицю, поки індекс порожній
  en: Because PostgreSQL locks the table while the index is empty
- [x] uk: Бо центроїди списків навчаються на наявних даних
  en: Because list centroids are learned from the existing data

why.uk: IVFFlat ділить простір на списки за центроїдами, які навчаються на наявних векторах. На порожній або нерепрезентативній таблиці центроїди погані, і recall падає; нові рядки вставляти можна.
why.en: IVFFlat splits the space into lists around centroids learned from the existing vectors. On an empty or unrepresentative table the centroids are poor and recall drops; new rows can still be inserted.

#### 5

uk: Ви створили HNSW-індекс з `vector_l2_ops`, а запит сортує за `embedding <=> :q`. Що станеться?
en: You created an HNSW index with `vector_l2_ops`, and the query orders by `embedding <=> :q`. What happens?

- [ ] uk: Індекс використається, а відстані перерахуються як cosine
  en: The index is used, and distances are recomputed as cosine
- [ ] uk: Запит завершиться помилкою про несумісний оператор
  en: The query fails with an incompatible operator error
- [x] uk: Індекс не спрацює: буде seq scan із сортуванням
  en: The index is skipped: a seq scan with a sort runs
- [ ] uk: Результати буде відсортовано за L2, а не за cosine
  en: The results are ordered by L2 instead of cosine

why.uk: Planner використовує індекс лише для оператора з його operator class. Запит формально правильний, але виконується як seq scan, що на великій таблиці дуже повільно.
why.en: The planner uses an index only for the operator of its operator class. The query is valid but runs as a seq scan, which is very slow on a large table.

#### 6

uk: Що правда про HNSW порівняно з IVFFlat у pgvector?
en: What is true of HNSW compared with IVFFlat in pgvector?

- [ ] uk: Будується швидше й займає менше памʼяті за того самого recall
  en: It builds faster and uses less memory at the same recall
- [x] uk: Кращий баланс швидкості й recall, але довша побудова
  en: A better speed-recall trade-off, but a slower build
- [ ] uk: Перед створенням потребує даних у таблиці для навчання
  en: It needs data in the table for training before creation
- [ ] uk: Підтримує лише L2 distance і жодних інших
  en: It supports only L2 distance and nothing else

why.uk: HNSW дає кращий speed-recall trade-off, але будується довше і споживає більше памʼяті. На відміну від IVFFlat, його можна створити на порожній таблиці, бо навчання немає.
why.en: HNSW gives a better speed-recall trade-off but takes longer to build and uses more memory. Unlike IVFFlat, it can be created on an empty table because there is no training step.

#### 7

uk: Колонка `vector(3072)` у pgvector, а `CREATE INDEX ... USING hnsw` падає з помилкою про розмірність. Що це означає?
en: A pgvector column is `vector(3072)` and `CREATE INDEX ... USING hnsw` fails with a dimension error. What does it mean?

- [ ] uk: HNSW потребує кількості вимірів, кратної 1024, тож вектор треба доповнити нулями
  en: HNSW needs a dimension count that is a multiple of 1024, so pad the vector with zeros
- [ ] uk: Індекс можна створити лише після `VACUUM FULL`, який прибирає старі версії рядків
  en: The index can only be created after a `VACUUM FULL` that clears old row versions
- [ ] uk: Для 3072 вимірів доступний лише IVFFlat, і то зі значенням `lists` понад 1000
  en: Only IVFFlat, and only with `lists` above 1000, can index 3072 dimensions
- [x] uk: Індекс `vector` має ліміт розмірності, треба скоротити вектори або індексувати `halfvec`
  en: A `vector` index has a dimension limit, so shorten the vectors or index `halfvec`

why.uk: HNSW та IVFFlat індексують `vector` до 2000 вимірів, а `halfvec` до 4000. Тож 3072-вимірні embeddings індексують через expression index з cast у `halfvec` або просять у моделі менше `dimensions`.
why.en: HNSW and IVFFlat index `vector` up to 2000 dimensions and `halfvec` up to 4000. So 3072-dim embeddings are indexed with an expression index casting to `halfvec`, or by requesting fewer `dimensions` from the model.

#### 8

uk: Частина рядків у `chunks` має `embedding IS NULL`, бо embeddings ще рахуються. Що буде з ними під час пошуку через HNSW-індекс?
en: Some rows in `chunks` have `embedding IS NULL` because embeddings are still being computed. What happens to them in a search through the HNSW index?

- [x] uk: Вони не індексуються і не зʼявляються в результатах
  en: They are not indexed and do not appear in the results
- [ ] uk: Вони опиняться на початку результатів з відстанню 0
  en: They come first in the results with distance 0
- [ ] uk: Побудова індексу впаде, доки всі значення не заповнять
  en: The index build fails until every value is filled in
- [ ] uk: Вони отримають випадкові вектори й заважатимуть пошуку
  en: They get random vectors and pollute the search

why.uk: pgvector не індексує `NULL`-вектори (а для cosine distance — і нульові вектори), тож такі рядки просто не потрапляють у результати індексного пошуку. Коли embedding запишуть, рядок буде проіндексовано.
why.en: pgvector does not index `NULL` vectors (nor zero vectors for cosine distance), so such rows simply do not show up in index search results. Once the embedding is written, the row gets indexed.

#### 9

uk: Запит `SELECT * FROM chunks WHERE embedding <=> :q < 0.3` виконується на таблиці з HNSW-індексом `vector_cosine_ops`. Що станеться?
en: The query `SELECT * FROM chunks WHERE embedding <=> :q < 0.3` runs on a table with an HNSW `vector_cosine_ops` index. What happens?

- [x] uk: Індекс не використається: потрібні `ORDER BY` за відстанню і `LIMIT`
  en: The index is not used: it needs `ORDER BY` distance and `LIMIT`
- [ ] uk: Індекс поверне всі рядки з відстанню менше 0.3 за мілісекунди
  en: The index returns every row with distance below 0.3 in milliseconds
- [ ] uk: Запит завершиться помилкою, бо оператор не можна вживати у `WHERE`
  en: The query fails, because the operator cannot be used in `WHERE`
- [ ] uk: Індекс поверне не більше `hnsw.ef_search` рядків
  en: The index returns at most `hnsw.ef_search` rows

why.uk: Vector-індекси pgvector обслуговують лише `ORDER BY` за оператором відстані за зростанням разом із `LIMIT`. Фільтр за відстанню у `WHERE` без них виконується як seq scan, тому документація радить materialized CTE з `ORDER BY` і `LIMIT` усередині та порогом відстані зовні.
why.en: pgvector vector indexes serve only an ascending `ORDER BY` on a distance operator together with `LIMIT`. A distance filter in `WHERE` without them runs as a seq scan, so the docs advise a materialized CTE with `ORDER BY` and `LIMIT` inside and the distance threshold outside.

#### 10

uk: Ви хочете показати користувачу cosine similarity результату, а запит повертає `embedding <=> :q`. Як її отримати?
en: You want to show the user a result's cosine similarity, and the query returns `embedding <=> :q`. How do you get it?

- [ ] `-(embedding <=> :q)`
- [ ] `1 / (embedding <=> :q)`
- [x] `1 - (embedding <=> :q)`
- [ ] `sqrt(embedding <=> :q)`

why.uk: `<=>` повертає cosine distance, яка дорівнює 1 мінус cosine similarity. Відʼємне значення повертає `<#>` для inner product, а не `<=>`.
why.en: `<=>` returns cosine distance, which equals 1 minus cosine similarity. A negated value is what `<#>` returns for inner product, not `<=>`.

#### 11

uk: Чому оператор `<#>` у pgvector повертає negative inner product, а не сам inner product?
en: Why does the pgvector `<#>` operator return the negative inner product rather than the inner product itself?

- [ ] uk: Бо inner product нормалізованих векторів завжди відʼємний
  en: Because the inner product of normalised vectors is always negative
- [ ] uk: Бо так `<#>` стає справжньою метрикою відстані
  en: Because that turns `<#>` into a true distance metric
- [ ] uk: Бо відʼємні значення займають менше місця в індексі
  en: Because negative values take less space in the index
- [x] uk: Бо index scan за операторами в Postgres іде лише за `ASC`
  en: Because Postgres index scans on operators run only in `ASC` order

why.uk: Postgres підтримує index scan за операторами лише в порядку `ASC`, тож «найбільший inner product» перетворено на «найменше значення». Щоб отримати сам inner product, результат множать на -1.
why.en: Postgres supports index scans on operators only in `ASC` order, so "the largest inner product" is turned into "the smallest value". To get the inner product itself, multiply the result by -1.

#### 12

uk: Що змінює більше значення `m` під час створення HNSW-індексу?
en: What does a higher `m` change when creating an HNSW index?

- [ ] uk: Кількість кластерів, на які ділиться простір векторів
  en: The number of clusters the vector space is split into
- [x] uk: Більше звʼязків вузла: вищий recall, але більший індекс
  en: More links per node: better recall but a bigger index
- [ ] uk: Кількість кандидатів, які переглядаються під час запиту
  en: The number of candidates scanned at query time
- [ ] uk: Максимальну розмірність векторів, які можна індексувати
  en: The maximum vector dimensionality that can be indexed

why.uk: `m` — максимальна кількість звʼязків вузла на шар графа. Більше звʼязків покращує recall, але збільшує індекс і сповільнює побудову та вставки; ширину пошуку під час запиту задає `hnsw.ef_search`.
why.en: `m` is the maximum number of links per node per graph layer. More links improve recall but enlarge the index and slow down builds and inserts; the search width at query time is set by `hnsw.ef_search`.

#### 13

uk: IVFFlat-індекс має `lists = 1000`, а `ivfflat.probes = 1`. Чому пошук іноді пропускає найближчого сусіда?
en: An IVFFlat index has `lists = 1000` and `ivfflat.probes = 1`. Why does search sometimes miss the nearest neighbour?

- [ ] uk: Бо IVFFlat переглядає лише перший рядок кожного списку
  en: Because IVFFlat checks only the first row of each list
- [ ] uk: Бо з `probes = 1` порівняння йде без урахування відстані
  en: Because with `probes = 1` the comparison ignores distance
- [ ] uk: Бо 1000 списків перевищують ліміт IVFFlat, і зайві відкидаються
  en: Because 1000 lists exceed the IVFFlat limit, so the extra ones are dropped
- [x] uk: Бо сусід може лежати в сусідньому списку, який не переглядали
  en: Because the neighbour may sit in an adjacent list that was not scanned

why.uk: Запит порівнюється з центроїдами і переглядає лише `probes` найближчих списків. Вектор біля межі кластера потрапляє в сусідній список, тож більший `probes` підвищує recall коштом швидкості.
why.en: The query is compared with the centroids and scans only the `probes` nearest lists. A vector near a cluster border falls into a neighbouring list, so a higher `probes` raises recall at the cost of speed.

#### 14

uk: Як HNSW знаходить сусідів для запиту?
en: How does HNSW find neighbours for a query?

- [ ] uk: Порівнює запит з кожним вектором, але паралельно в кількох потоках
  en: It compares the query with every vector, but in several threads
- [x] uk: Жадібно йде графом від верхнього розрідженого шару до нижнього
  en: It walks the graph greedily from a sparse top layer down to the bottom
- [ ] uk: Сортує вектори за першим виміром і шукає бінарним пошуком
  en: It sorts the vectors by their first dimension and runs a binary search
- [ ] uk: Обирає найближчий центроїд і переглядає його список векторів
  en: It picks the nearest centroid and scans that centroid's vector list

why.uk: HNSW — багатошаровий граф: верхні шари мають мало вузлів і довгі «стрибки», а нижній містить усі вектори. Пошук рухається до ближчих вузлів, спускаючись шарами; центроїди й списки — це IVFFlat.
why.en: HNSW is a multi-layer graph: the top layers have few nodes and long "jumps", while the bottom one holds every vector. The search moves towards closer nodes while descending the layers; centroids and lists belong to IVFFlat.

#### 15

uk: Що дає зберігання чи індексування embeddings як `halfvec` замість `vector`?
en: What does storing or indexing embeddings as `halfvec` instead of `vector` give you?

- [ ] uk: Вдвічі менше вимірів: кожен другий вимір відкидається з вектора
  en: Half the dimensions: every second dimension is dropped from the vector
- [ ] uk: Бінарні вектори з пошуком за Hamming distance
  en: Binary vectors searched by Hamming distance
- [ ] uk: Удвічі вищий recall завдяки точнішому порівнянню
  en: Twice the recall thanks to more precise comparison
- [x] uk: 2 байти на вимір замість 4 з невеликою втратою точності
  en: 2 bytes per dimension instead of 4, with a small precision loss

why.uk: `halfvec` зберігає кожен вимір як 16-бітне число з рухомою комою, тож дані й індекс удвічі менші, а recall зазвичай майже не змінюється. Кількість вимірів та сама, а індекси `halfvec` підтримують до 4000 вимірів.
why.en: `halfvec` stores each dimension as a 16-bit float, so the data and the index are half the size, and recall usually barely changes. The number of dimensions stays the same, and `halfvec` indexes support up to 4000 dimensions.

### Quiz: advanced

#### 1

uk: SaaS має 2000 tenants в одній таблиці з HNSW-індексом. Запити з фільтром за tenant для малих клієнтів повертають 0–3 результати замість 10. Що робити?
en: A SaaS keeps 2000 tenants in one table with an HNSW index. Queries filtered by tenant return 0-3 results instead of 10 for small customers. What do you do?

- [x] uk: Iterative scan чи partitioning, для малих tenants — exact search
  en: Iterative scan or partitioning, and exact search for small tenants
- [ ] uk: Збільшити `LIMIT` до 1000 і фільтрувати в застосунку
  en: Raise `LIMIT` to 1000 and filter the results in the application
- [ ] uk: Створити окрему базу PostgreSQL для кожного з 2000 tenants
  en: Create a separate PostgreSQL database for each of the 2000 tenants
- [ ] uk: Прибрати фільтр із SQL і відсіювати чужі чанки на етапі prompt
  en: Remove the filter from SQL and drop other tenants' chunks later

why.uk: Фільтр застосовується після обходу графа, тож із `ef_search` кандидатів майже нічого не лишається. Iterative scans (зʼявилися в pgvector 0.8, а з 1.0 для HNSW увімкнені за замовчуванням) продовжують пошук, partitioning чи partial indexes звужують простір, а для малого tenant exact search по B-tree на `tenant_id` швидкий і точний. Фільтр у застосунку чи prompt не розвʼязує проблему й ламає ізоляцію.
why.en: The filter is applied after the graph traversal, so almost nothing is left of the `ef_search` candidates. Iterative scans (added in pgvector 0.8 and on by default for HNSW since 1.0) keep searching, partitioning or partial indexes narrow the space, and for a small tenant an exact search via a B-tree on `tenant_id` is fast and precise. Filtering in the app or the prompt does not fix it and breaks isolation.

#### 2

uk: Коли має сенс переходити з pgvector на окрему vector DB?
en: When does it make sense to move from pgvector to a dedicated vector DB?

- [ ] uk: Щойно кількість векторів перевищує 100 тисяч
  en: As soon as the number of vectors exceeds 100 thousand
- [ ] uk: Завжди, бо PostgreSQL не має ANN-індексів
  en: Always, because PostgreSQL has no ANN indexes
- [ ] uk: Коли потрібні транзакції, що охоплюють і вектори, і metadata документів
  en: When transactions must span vectors and metadata
- [x] uk: Коли виміряні обсяг чи QPS не вкладаються в Postgres
  en: When measured volume or QPS outgrow a tuned Postgres

why.uk: pgvector впевнено працює з мільйонами векторів і дає транзакції, JOIN і бекапи разом з рештою даних. Окрема система виправдана, коли вимоги до масштабу чи latency перевищують можливості одного кластера Postgres, і це підтверджено вимірюваннями.
why.en: pgvector handles millions of vectors well and gives transactions, JOINs and backups together with the rest of your data. A separate system is justified when scale or latency requirements exceed what one Postgres cluster can do, and measurements confirm it.

#### 3

uk: Після масового завантаження 5M векторів побудова HNSW-індексу триває годинами. Що найбільше прискорить її?
en: After a bulk load of 5M vectors, building the HNSW index takes hours. What speeds it up the most?

- [ ] uk: Зменшити `hnsw.ef_search` перед запуском побудови
  en: Lower `hnsw.ef_search` before starting the build
- [x] uk: Підняти `maintenance_work_mem` і parallel workers
  en: Raise `maintenance_work_mem` and parallel workers
- [ ] uk: Створити індекс до завантаження, щоб він ріс поступово з даними
  en: Create the index before loading so it grows gradually with the data
- [ ] uk: Перейти на `vector_ip_ops`, бо він будується вдвічі швидше
  en: Switch to `vector_ip_ops`, because it builds twice as fast

why.uk: Побудова HNSW значно швидша, коли граф вміщається в `maintenance_work_mem`, а `max_parallel_maintenance_workers` розпаралелює її. `ef_search` впливає лише на запити, а вставки в уже наявний індекс повільніші за побудову після завантаження.
why.en: An HNSW build is much faster when the graph fits in `maintenance_work_mem`, and `max_parallel_maintenance_workers` parallelises it. `ef_search` only affects queries, and inserting into an existing index is slower than building after the load.

#### 4

uk: Як обрати значення `hnsw.ef_search` для production?
en: How do you choose the `hnsw.ef_search` value for production?

- [ ] uk: Поставити максимум, бо latency векторного пошуку несуттєва
  en: Set the maximum, because vector search latency does not matter
- [ ] uk: Лишити значення за замовчуванням, бо його підібрано під усі дані
  en: Keep the default value, because it was tuned to suit every dataset
- [x] uk: Виміряти recall@k проти exact і взяти мінімум під SLO
  en: Measure recall@k vs exact and pick the lowest that meets the SLO
- [ ] uk: Підбирати за середньою cosine similarity першого результату
  en: Tune it by the average cosine similarity of the top result

why.uk: Компроміс recall і latency залежить від даних, розмірності та фільтрів, тож його вимірюють на репрезентативних запитах. Схожість top-1 нічого не каже про пропущених сусідів.
why.en: The recall-latency trade-off depends on the data, dimensionality and filters, so it is measured on representative queries. The top-1 similarity says nothing about missed neighbours.

#### 5

uk: Команда обирає vector DB за графіком QPS на ANN-Benchmarks. Чого бракує такому порівнянню?
en: A team picks a vector DB from the QPS chart on ANN-Benchmarks. What does such a comparison miss?

- [ ] uk: Нічого: QPS за фіксованого recall — достатній критерій вибору
  en: Nothing: QPS at a fixed recall is a sufficient selection criterion
- [x] uk: Ваших даних, фільтрів, оновлень і вартості експлуатації
  en: Your data, filters, updates and operating cost
- [ ] uk: Лише перевірки, що база підтримує cosine distance
  en: Only a check that the database supports cosine distance
- [ ] uk: Порівняння розмірності векторів, які зберігає кожна база
  en: A comparison of the vector dimensions each database stores

why.uk: Публічні benchmarks міряють ANN-пошук на статичних датасетах без metadata-фільтрів, конкурентних вставок і видалень. У production вирішують recall із вашими фільтрами, швидкість ingestion, бекапи, ізоляція tenants і те, чи команда вже вміє експлуатувати цю систему.
why.en: Public benchmarks measure ANN search on static datasets without metadata filters, concurrent inserts or deletes. In production what decides is recall with your filters, ingestion speed, backups, tenant isolation and whether the team can already operate the system.

#### 6

uk: Ви ввімкнули `ivfflat.iterative_scan = relaxed_order` для запитів із фільтром, і порядок результатів іноді трохи порушений. Як отримати строгий порядок, зберігши iterative scan?
en: You enabled `ivfflat.iterative_scan = relaxed_order` for filtered queries, and the result order is sometimes slightly off. How do you get a strict order while keeping the iterative scan?

- [x] uk: Обгорнути запит у materialized CTE і пересортувати за відстанню
  en: Wrap the query in a materialized CTE and re-sort by distance
- [ ] uk: Підняти `ivfflat.max_probes`, щоб переглядалося більше списків кандидатів
  en: Raise `ivfflat.max_probes` so that more candidate lists are scanned
- [ ] uk: Додати до `ORDER BY` другу колонку `id`
  en: Add `id` as a second `ORDER BY` column
- [ ] uk: Створити ще один IVFFlat-індекс з більшим `lists`
  en: Create another IVFFlat index with a larger `lists`

why.uk: `relaxed_order` дозволяє незначні відхилення порядку заради повнішого результату з фільтрами. Materialized CTE отримує кандидатів через індекс, а зовнішній `ORDER BY distance` пересортовує їх точно; більше probes лише змінює набір кандидатів.
why.en: `relaxed_order` allows slight ordering deviations for the sake of fuller filtered results. A materialized CTE fetches the candidates through the index, and an outer `ORDER BY distance` re-sorts them exactly; more probes only change the candidate set.

#### 7

uk: Індекс 1024-вимірних векторів не вміщається в RAM. Ви хочете binary quantization у pgvector, але без помітної втрати якості top-5. Яка схема?
en: An index of 1024-dim vectors does not fit in RAM. You want binary quantization in pgvector without a visible loss in top-5 quality. Which scheme works?

- [ ] uk: Замінити колонку на `bit(1024)` і шукати лише за Hamming distance
  en: Replace the column with `bit(1024)` and search by Hamming distance only
- [x] uk: Індекс на `binary_quantize`, ширший top-N і re-rank повними векторами
  en: Index `binary_quantize`, fetch a wider top-N, re-rank with full vectors
- [ ] uk: Квантизувати лише вектор запиту, а документи лишити типом `vector`
  en: Quantize only the query vector and keep the documents as `vector`
- [ ] uk: Перевести колонку в `sparsevec`, щоб нулі не зберігалися
  en: Convert the column to `sparsevec` so zeros are not stored

why.uk: Expression index на `binary_quantize(embedding)::bit(1024)` з `bit_hamming_ops` малий і швидкий, але грубий. Тому за `<~>` беруть ширший набір кандидатів і пересортовують їх за точною відстанню на оригінальних векторах; без оригіналів втрату якості вже не повернути.
why.en: An expression index on `binary_quantize(embedding)::bit(1024)` with `bit_hamming_ops` is small and fast but coarse. So a wider candidate set is fetched with `<~>` and re-sorted by exact distance on the original vectors; without the originals the quality loss cannot be recovered.

#### 8

uk: Таблицю з HNSW-індексом щодня масово оновлюють і чистять, і `VACUUM` триває годинами. Що радить документація pgvector?
en: A table with an HNSW index gets mass updates and deletes daily, and `VACUUM` takes hours. What does the pgvector documentation advise?

- [ ] uk: Вимкнути autovacuum для цієї таблиці назавжди
  en: Disable autovacuum on this table for good
- [ ] uk: Збільшити `hnsw.ef_search`, щоб обходити мертві рядки
  en: Raise `hnsw.ef_search` to skip past dead rows
- [x] uk: Спершу `REINDEX INDEX CONCURRENTLY`, потім `VACUUM`
  en: First `REINDEX INDEX CONCURRENTLY`, then `VACUUM`
- [ ] uk: Замінити HNSW на B-tree по колонці `embedding`
  en: Replace HNSW with a B-tree on the `embedding` column

why.uk: Vacuum HNSW-індексу дорогий, бо мертві вузли треба прибирати з графа. Документація pgvector радить спершу перебудувати індекс без блокування, після чого `VACUUM` таблиці проходить швидко; без vacuum мертві рядки накопичуються.
why.en: Vacuuming an HNSW index is expensive because dead nodes have to be removed from the graph. The pgvector documentation advises rebuilding the index without locking first, after which the table `VACUUM` runs fast; without vacuum, dead rows pile up.

#### 9

uk: IVFFlat-індекс побудували на 100k векторів, відтоді таблиця виросла до 3M і зʼявилися нові типи документів. Recall поступово впав. Що робити?
en: An IVFFlat index was built on 100k vectors; since then the table grew to 3M and new document types appeared. Recall has gradually dropped. What do you do?

- [ ] uk: Лише підвищувати `ivfflat.probes`, бо центроїди оновлюються з кожною вставкою
  en: Just keep raising `ivfflat.probes`, since centroids update on every insert
- [ ] uk: Нічого: IVFFlat не залежить від розподілу даних
  en: Nothing: IVFFlat does not depend on the data distribution
- [ ] uk: Видалити старі рядки, щоб розподіл повернувся до початкового
  en: Delete old rows so the distribution returns to the original
- [x] uk: Перебудувати індекс із `lists` під новий обсяг
  en: Rebuild the index with `lists` sized for the new volume

why.uk: Центроїди IVFFlat фіксуються під час побудови, тож нові дані потрапляють у застарілі, переповнені списки. `REINDEX` (за потреби `CONCURRENTLY`) з `lists` під поточний обсяг повертає recall; HNSW такого етапу навчання не має.
why.en: IVFFlat centroids are fixed at build time, so new data lands in stale, overfilled lists. A `REINDEX` (`CONCURRENTLY` if needed) with `lists` sized for the current volume restores recall; HNSW has no such training step.

#### 10

uk: У Qdrant одна колекція обслуговує всіх tenants, і пошук з фільтром за `tenant_id` повільний. Що зробити першим?
en: In Qdrant one collection serves all tenants, and search filtered by `tenant_id` is slow. What should you do first?

- [ ] uk: Створити окрему колекцію для кожного з тисяч tenants
  en: Create a separate collection for each of the thousands of tenants
- [x] uk: Створити payload index на `tenant_id` (з `is_tenant`)
  en: Create a payload index on `tenant_id` (with `is_tenant`)
- [ ] uk: Фільтрувати за `tenant_id` у застосунку після пошуку
  en: Filter by `tenant_id` in the application after the search
- [ ] uk: Зменшити `ef` пошуку, щоб швидше відкидати чужі точки
  en: Lower the search `ef` to discard other tenants' points faster

why.uk: Без payload index Qdrant не може ефективно виконувати фільтрований пошук. Keyword-індекс на полі tenant з `is_tenant=true` ще й дає змогу зберігати точки одного tenant поруч; окрема колекція на кожного з тисяч tenants, за документацією Qdrant, рідко буває ефективною.
why.en: Without a payload index Qdrant cannot run filtered search efficiently. A keyword index on the tenant field with `is_tenant=true` also lets it store one tenant's points together; per Qdrant's documentation, a separate collection for each of thousands of tenants is rarely efficient.

## Skill: chunking-ingestion

uk: Chunking та ingestion-пайплайн
en: Chunking and ingestion pipelines
requires: embeddings

### Description

uk: Document loaders і витягування тексту з Markdown, HTML і PDF (колонтитули, багатоколонкова верстка, таблиці, скановані сторінки). Розбиття документів на чанки: фіксований розмір у токенах з overlap, recursive і structure-aware splitting (заголовки, Markdown, код, таблиці), parent-child (small-to-big) retrieval і contextual enrichment чанків (та late chunking як альтернатива: embedding усього документа до розбиття). Metadata для цитування й контролю доступу, а також інкрементальний ідемпотентний ingestion: content hashes, оновлення й видалення документів, переіндексація при зміні моделі.
en: Document loaders and text extraction from Markdown, HTML and PDF (headers and footers, multi-column layout, tables, scanned pages). Splitting documents into chunks: fixed token size with overlap, recursive and structure-aware splitting (headings, Markdown, code, tables), parent-child (small-to-big) retrieval and contextual chunk enrichment (plus late chunking as an alternative: embedding the whole document before splitting). Metadata for citations and access control, plus incremental idempotent ingestion: content hashes, document updates and deletions, and re-indexing when the model changes.

### Sources

- [LangChain: Text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters)
- [Unstructured: Chunking](https://docs.unstructured.io/open-source/core-functionality/chunking)
- [Anthropic: Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- [Docling](https://github.com/docling-project/docling)
- [Late Chunking: Contextual chunk embeddings (arXiv)](https://arxiv.org/abs/2409.04701)

### Tasks

- uk: Завантажити через Docling 5 PDF (наприклад, двоколонкові статті arXiv із таблицями) і 5 Markdown-сторінок документації FastAPI (`docs/en/docs` у `fastapi/fastapi`), зберігши номери сторінок; записати таблицю документ | сторінок | колонтитули в тексті (так/ні) | розірвані переносом слова (кількість на 2-й сторінці) | колонки змішані (так/ні) | таблиці збережені як таблиці (так/ні).
  en: Load 5 PDFs (e.g., two-column arXiv papers with tables) and 5 Markdown pages of the FastAPI docs (`docs/en/docs` in `fastapi/fastapi`) with Docling, keeping page numbers. Record a table: document | pages | headers/footers in text (y/n) | words broken by hyphenation (count on page 2) | columns mixed (y/n) | tables kept as tables (y/n).
- uk: Перетворити один PDF із текстовим шаром із задачі 1 на сканований (`pdftoppm -r 150` + `img2pdf`), витягнути текст Docling з OCR (`do_ocr=True`) і записати для обох версій CER відносно текстового шару (`jiwer.cer`), помилки порядку читання (так/ні), збережені таблиці (так/ні) і секунди на сторінку.
  en: Turn one text-layer PDF from task 1 into a scanned one (`pdftoppm -r 150` + `img2pdf`) and extract it with Docling OCR (`do_ocr=True`). For both versions, record CER against the text layer (`jiwer.cer`), reading-order errors (y/n), tables kept (y/n) and seconds per page.
- uk: На корпусі із задачі 1 написати 30 питань, кожне з точним рядком-відповіддю з документа; нарізати на 256/512/1024 tokens (`tiktoken`) × overlap 0/15%, закодувати моделлю з навику `embeddings` і записати таблицю розмір | overlap | кількість чанків | hit@5, де hit = хоча б один чанк у top-5 містить рядок-відповідь.
  en: On the corpus from task 1, write 30 questions, each with an exact answer string from a document. Chunk at 256/512/1024 tokens (`tiktoken`) × overlap 0/15% and embed with a model from `embeddings`. Record a table: size | overlap | chunks | hit@5, where a hit = at least one top-5 chunk contains the answer string.
- uk: Написати structure-aware splitter для Markdown, що ріже за заголовками, не розриває code blocks і таблиці та зберігає шлях заголовків у metadata чанка.
  en: Write a structure-aware Markdown splitter that cuts at headings, never breaks code blocks or tables, and stores the heading path in the chunk metadata.
- uk: Зберігати з кожним чанком у таблиці pgvector `document_id`, `source_url`, `page`, `section`, `content_hash`, `embedding_model` і написати `show_source(chunk_id)`, що відкриває оригінал і друкує текст цієї сторінки чи секції; готово, коли для 5 випадкових чанків їхній текст дослівно знаходиться в цьому виводі.
  en: Store `document_id`, `source_url`, `page`, `section`, `content_hash` and `embedding_model` with every chunk in a pgvector table, and write `show_source(chunk_id)` that opens the original and prints that page or section. Done when, for 5 random chunks, the chunk text is found verbatim in that output.
- uk: Реалізувати contextual enrichment: Claude з prompt caching повного документа (`cache_control`) пише 1-2 речення контексту до кожного чанка, які додаються перед embedding; на 30 питаннях і найкращій конфігурації із задачі 3 записати hit@5 базового й збагаченого варіантів, `cache_read_input_tokens` і загальну вартість. (Платний API, < $1.)
  en: Implement contextual enrichment: Claude, with prompt caching of the full document (`cache_control`), writes 1-2 sentences of context for each chunk, prepended before embedding. On task 3's 30 questions and best config, record hit@5 for baseline vs enriched, `cache_read_input_tokens` and total cost. (Paid API, < $1.)
- uk: Реалізувати parent-child retrieval (пошук по дочірніх чанках по 128 tokens, у контекст — батьківська секція `##`); на 10 питаннях із задачі 3 записати таблицю варіант (звичайні чанки / батьківські секції) | hit@5 | tokens контексту | відповідь LLM правильна (n/10). (Платний API, < $0.1.)
  en: Implement parent-child retrieval (search over 128-token child chunks, return the parent `##` section as context). On 10 of task 3's questions, record a table: variant (plain chunks / parent sections) | hit@5 | context tokens | LLM answer correct (n/10). (Paid API, < $0.1.)
- uk: Зробити ingestion ідемпотентним за `content_hash`: скрипт друкує кількість викликів embedding API; готово, коли повторний запуск на незмінених файлах друкує 0, редагування одного файлу перекодовує лише його чанки, а після видалення файлу `SELECT count(*) FROM chunks WHERE document_id = …` дає 0.
  en: Make ingestion idempotent by `content_hash`, with the script printing the number of embedding API calls. Done when a rerun on unchanged files prints 0, editing one file re-embeds only its chunks, and after deleting a file `SELECT count(*) FROM chunks WHERE document_id = …` returns 0.

### Project

uk: Ingestion-пайплайн для папки або Git-репозиторію з документами (Markdown, HTML, PDF) у PostgreSQL з pgvector; корпус — набір із task 1: усі сторінки FastAPI docs (`docs/en/docs` у `fastapi/fastapi`), 5 arXiv PDF і 5+ сторінок FastAPI docs, збережених як HTML: (1) structure-aware chunking з налаштовуваним розміром і overlap, кожен чанк має metadata джерела й позиції (`document_id`, `source_url`, `page`, `section`, `content_hash`, `embedding_model`); (2) інкрементальна синхронізація за content hash: незмінені документи не переобчислюються, видалені прибираються, а зміна embedding-моделі переобчислює все, що доведено тестом; (3) обробка у worker з retries, а документ з помилкою позначається статусом і не зупиняє весь запуск; (4) таблиця в README порівнює щонайменше дві стратегії chunking (fixed-size baseline і structure-aware) на eval set з 30+ питань (30 питань із task 3 або більше): strategy | size | overlap | chunks | hit@5. (Платний embeddings API, < $0.1, або безплатна локальна модель.)
en: An ingestion pipeline from a folder or Git repository of documents (Markdown, HTML, PDF) into PostgreSQL with pgvector; the corpus is the set from task 1: all FastAPI docs pages (`docs/en/docs` in `fastapi/fastapi`), the 5 arXiv PDFs and 5+ FastAPI docs pages saved as HTML: (1) structure-aware chunking with configurable size and overlap, each chunk carrying source and position metadata (`document_id`, `source_url`, `page`, `section`, `content_hash`, `embedding_model`); (2) incremental sync by content hash: unchanged documents are not re-embedded, deleted ones are removed, and a change of embedding model re-embeds everything, proven by a test; (3) processing in a worker with retries, where a failing document gets an error status and does not stop the whole run; (4) a README table compares at least two chunking strategies (fixed-size baseline and structure-aware) on an eval set of 30+ questions (task 3's 30 or more): strategy | size | overlap | chunks | hit@5. (Paid embeddings API, < $0.1, or a free local model.)

### Quiz: basic

#### 1

uk: Навіщо overlap між сусідніми чанками?
en: Why add overlap between neighbouring chunks?

- [ ] uk: Щоб зменшити кількість чанків і вартість embeddings
  en: To reduce the number of chunks and the embedding cost
- [ ] uk: Щоб embedding-модель бачила більше контексту запиту
  en: So the embedding model sees more query context
- [x] uk: Щоб думка на межі чанків цілою потрапила хоча б в один
  en: So a thought on a chunk border lands whole in at least one
- [ ] uk: Щоб у результатах пошуку не було дублікатів
  en: So that search results contain no duplicates

why.uk: Жорстка межа може розрізати речення чи абзац навпіл, і жоден чанк не міститиме повної думки. Overlap це компенсує, але збільшує кількість чанків і дублікати в результатах.
why.en: A hard border can cut a sentence or paragraph in half, so no chunk holds the complete thought. Overlap compensates for this but increases the chunk count and duplicates in results.

#### 2

uk: Чому розмір чанка краще задавати в токенах, а не в символах?
en: Why is it better to set the chunk size in tokens rather than characters?

- [x] uk: Ліміти й ціни рахуються в токенах, а не в символах
  en: Limits and prices are counted in tokens, not characters
- [ ] uk: Embedding API не приймає довжину тексту в символах
  en: Embedding APIs do not accept text length in characters
- [ ] uk: Токен завжди дорівнює слову, тож чанки рівніші
  en: Tokens always match words, so chunks are more even
- [ ] uk: Так чанки виходять однаковими за змістом і темою
  en: That way chunks come out equal in meaning and topic

why.uk: Текст українською зазвичай дає більше токенів на той самий обсяг символів, ніж англійською. Розмір у токенах гарантує, що чанк вміститься в ліміт моделі й передбачувано вплине на вартість.
why.en: Ukrainian text usually produces more tokens per character than English. Sizing in tokens guarantees the chunk fits the model limit and has a predictable cost.

#### 3

uk: Що зазвичай стається з дуже великими чанками, наприклад по 4000 токенів?
en: What usually happens with very large chunks, for example 4000 tokens each?

- [ ] uk: Пошук стає точнішим, бо в кожному чанку більше контексту
  en: Search gets more precise, because the chunk has more context
- [ ] uk: Вектор стає довшим, і індекс росте пропорційно тексту
  en: The vector gets longer, and the index grows with the text
- [ ] uk: Embedding-модель автоматично ділить їх на частини
  en: The embedding model splits them into parts automatically
- [x] uk: Вектор змішує кілька тем, і деталь гірше знаходиться
  en: The vector blends topics, so a detail is harder to find

why.uk: Один вектор на чанк «усереднює» все, що в ньому є, тому конкретна деталь розмивається. Крім того, великі чанки займають більше контексту LLM при генерації.
why.en: One vector per chunk "averages" everything in it, so a specific detail gets diluted. Large chunks also take up more of the LLM context during generation.

#### 4

uk: Що таке parent-child (small-to-big) retrieval?
en: What is parent-child (small-to-big) retrieval?

- [ ] uk: Індексувати кожен чанк двома різними embedding-моделями й усереднювати
  en: Index every chunk with two different embedding models and average them
- [x] uk: Шукати по малих чанках, а LLM давати батьківську секцію
  en: Search small chunks but give the LLM the parent section
- [ ] uk: Ділити лише великі документи, а малі індексувати цілими
  en: Split only large documents and index small ones whole
- [ ] uk: Спочатку шукати документ за назвою, а потім чанки всередині нього
  en: First find the document by title, then search the chunks inside it

why.uk: Малі чанки дають точний вектор, а більша батьківська секція — достатньо контексту для відповіді. Так розвʼязується конфлікт між точністю пошуку і повнотою контексту.
why.en: Small chunks give a precise vector, while the larger parent section gives enough context for the answer. This resolves the conflict between search precision and context completeness.

#### 5

uk: Що робить підхід contextual retrieval, описаний Anthropic?
en: What does the contextual retrieval approach described by Anthropic do?

- [ ] uk: Додає історію розмови до запиту перед пошуком
  en: Adds the conversation history to the query before search
- [ ] uk: Замінює чанки їхніми LLM-підсумками перед індексацією
  en: Replaces chunks with LLM summaries before indexing
- [ ] uk: Обирає розмір чанка залежно від теми документа
  en: Picks the chunk size based on the document topic
- [x] uk: Додає до чанка контекст з документа, згенерований LLM
  en: Prepends LLM-written document context to each chunk

why.uk: LLM отримує весь документ і чанк та пише коротке пояснення, про що цей чанк у контексті документа. Цей текст додається до чанка і для embeddings, і для BM25, що зменшує кількість невдалих retrieval.
why.en: An LLM gets the whole document and the chunk and writes a short explanation of what the chunk is about in context. This text is prepended to the chunk for both embeddings and BM25, which reduces failed retrievals.

#### 6

uk: Навіщо зберігати `content_hash` документа чи чанка?
en: Why store a `content_hash` for a document or chunk?

- [x] uk: Щоб не рахувати embeddings незмінених текстів удруге
  en: To skip re-embedding texts that have not changed
- [ ] uk: Щоб шифрувати текст чанка в базі даних
  en: To encrypt the chunk text in the database
- [ ] uk: Щоб embedding-модель швидше обробляла відомі тексти
  en: So the embedding model processes known texts faster
- [ ] uk: Щоб перевіряти, чи chunking відпрацював без помилок
  en: To check whether chunking ran without errors

why.uk: Порівняння хешів дозволяє ingestion визначити, що змінилося, і не витрачати гроші й час на повторні embeddings. Хеш не шифрує дані і не впливає на роботу моделі.
why.en: Comparing hashes lets ingestion detect what changed and not spend money and time on repeated embeddings. A hash does not encrypt data and does not affect the model.

#### 7

uk: Як працює `RecursiveCharacterTextSplitter` з LangChain з типовими separators?
en: How does LangChain's `RecursiveCharacterTextSplitter` work with its default separators?

- [x] uk: Спершу ріже за абзацами, а завеликі шматки — за рядками й словами
  en: By paragraphs first, then splits big pieces by lines and words
- [ ] uk: Ділить текст на рівні шматки фіксованої довжини, ігноруючи межі слів
  en: Cuts the text into equal fixed-length pieces, ignoring word boundaries
- [ ] uk: Питає LLM, де закінчується кожна тема, і ріже за її відповіддю
  en: Asks an LLM where each topic ends and cuts at its answer
- [ ] uk: Рекурсивно ділить текст навпіл, доки шматок не стане меншим за ліміт
  en: Recursively halves the text until a piece is under the limit

why.uk: Типові separators — `"\n\n"`, `"\n"`, `" "` і `""`: splitter пробує їх по черзі й переходить до дрібнішого лише для шматків понад `chunk_size`. Так чанки частіше закінчуються на природних межах тексту.
why.en: The default separators are `"\n\n"`, `"\n"`, `" "` and `""`: the splitter tries them in order and moves to a finer one only for pieces above `chunk_size`. That way chunks more often end at natural text boundaries.

#### 8

uk: Навіщо structure-aware splitter для Markdown зберігає в metadata чанка шлях заголовків, наприклад `Billing > Refunds > EU`?
en: Why does a structure-aware Markdown splitter store the heading path, such as `Billing > Refunds > EU`, in the chunk metadata?

- [ ] uk: Щоб embedding-модель пропускала заголовки й економила токени
  en: So the embedding model skips the headings and saves tokens
- [ ] uk: Щоб чанки одного розділу завжди мали однаковий вектор
  en: So chunks of one section always get the same vector
- [x] uk: Щоб чанк зберіг тему розділу для пошуку, фільтрів і цитат
  en: To keep the section topic for search, filters and citations
- [ ] uk: Щоб відновити порядок чанків, якщо документ видалять
  en: To restore the chunk order if the document is deleted

why.uk: Абзац «Повернення можливе протягом 14 днів» без заголовків не каже, про який регіон і продукт ідеться. Шлях заголовків можна додати до тексту для embedding, фільтрувати за ним і показувати в цитаті.
why.en: The paragraph "Refunds are possible within 14 days" does not say which region or product it is about without its headings. The heading path can be added to the text for embedding, used as a filter and shown in a citation.

#### 9

uk: Корпус порізали на чанки по 40 токенів. Що найімовірніше станеться з пошуком?
en: A corpus was cut into 40-token chunks. What most likely happens to search?

- [ ] uk: Пошук стане точнішим у всіх випадках, бо вектори «чистіші»
  en: Search gets more precise in every case, since vectors are "cleaner"
- [x] uk: Уривки втратять контекст, а LLM отримає обірвані фрагменти
  en: Fragments lose context, and the LLM gets broken snippets
- [ ] uk: Embedding-модель відмовиться кодувати такі короткі тексти
  en: The embedding model refuses to encode such short texts
- [ ] uk: Індекс стане меншим, бо вектори коротших текстів коротші
  en: The index shrinks, because shorter texts get shorter vectors

why.uk: Уривок з одного-двох речень часто не каже, про що він, тож його вектор неоднозначний, а знайдений фрагмент не дає LLM достатньо для відповіді. Кількість чанків і векторів при цьому зростає, бо розмірність вектора фіксована.
why.en: A fragment of one or two sentences often does not say what it is about, so its vector is ambiguous, and a retrieved fragment gives the LLM too little to answer. The number of chunks and vectors grows, because the vector dimensionality is fixed.

#### 10

uk: Кожна сторінка PDF має колонтитул «Acme Corp — Confidential — page N», і loader вставляє його в текст. Чим це шкодить?
en: Every PDF page has the footer "Acme Corp — Confidential — page N", and the loader inserts it into the text. Why is this harmful?

- [ ] uk: Ніяк: embedding-модель сама ігнорує текст, що повторюється
  en: It is not: the embedding model ignores repeated text by itself
- [ ] uk: Через нього документ не пройде перевірку `content_hash` під час ingestion
  en: It makes the document fail its `content_hash` check during ingestion
- [x] uk: Шум розриває речення між сторінками й зсуває вектори чанків
  en: The noise splits sentences across pages and skews chunk vectors
- [ ] uk: Через нього loader пропускає сторінки з номером
  en: It makes the loader skip pages that have a number

why.uk: Колонтитул вклинюється посеред речень на межі сторінок і додає до кожного чанка той самий нерелевантний текст. Його прибирають на етапі extraction, наприклад, за повторюваністю на сторінках або layout-aware парсером.
why.en: The footer wedges itself into sentences at page boundaries and adds the same irrelevant text to every chunk. It is removed at extraction time, for example by detecting repetition across pages or with a layout-aware parser.

#### 11

uk: Наукова стаття у PDF зверстана у дві колонки, і простий text extraction повертає речення, наполовину зліплені з лівої і правої колонки. У чому проблема?
en: A research paper PDF is laid out in two columns, and simple text extraction returns sentences glued half from the left column and half from the right. What is the problem?

- [ ] uk: PDF пошкоджений, і його треба зберегти заново
  en: The PDF is corrupted and must be re-saved
- [x] uk: Loader читає рядки впоперек сторінки, а не за колонками
  en: The loader reads lines across the page instead of by column
- [ ] uk: Embedding-модель переставила слова під час кодування
  en: The embedding model reordered the words while encoding
- [ ] uk: Chunk size замалий для тексту, зверстаного у дві колонки
  en: The chunk size is too small for text laid out in two columns

why.uk: PDF зберігає позиції символів, а не порядок читання, тож наївний extraction склеює рядки на одній висоті. Layout-aware інструменти (Docling, Unstructured) визначають колонки й відновлюють правильний порядок читання.
why.en: A PDF stores character positions, not reading order, so naive extraction glues together lines at the same height. Layout-aware tools (Docling, Unstructured) detect the columns and restore the right reading order.

#### 12

uk: `pypdf` повертає порожній текст для частини PDF, хоча на сторінках видно текст. Яка найімовірніша причина?
en: `pypdf` returns empty text for some PDFs, although text is visible on the pages. What is the most likely cause?

- [ ] uk: Текст набрано шрифтом, який `pypdf` не підтримує
  en: The text uses a font that `pypdf` does not support
- [ ] uk: PDF завеликий, і `pypdf` пропускає сторінки
  en: The PDF is too large, so `pypdf` skips pages
- [ ] uk: Текст захищено так, що його видно, але не можна витягнути
  en: The text is protected so it is visible but cannot be extracted
- [x] uk: Це скани без текстового шару, потрібен OCR
  en: They are scans without a text layer, so OCR is needed

why.uk: Сканована сторінка — це зображення, а `pypdf` лише читає наявний текстовий шар. Для таких файлів потрібен OCR або VLM (наприклад, у Docling), а сторінки без тексту варто ловити перевіркою під час ingestion.
why.en: A scanned page is an image, and `pypdf` only reads an existing text layer. Such files need OCR or a VLM (for example, in Docling), and pages without text are worth catching with a check during ingestion.

#### 13

uk: Чим late chunking відрізняється від звичайного підходу «спершу розбити, потім закодувати»?
en: How does late chunking differ from the usual "split first, then embed" approach?

- [ ] uk: Документ ріжуть уже після генерації відповіді, а не перед індексацією
  en: The document is cut after answer generation, not before indexing
- [ ] uk: Чанки кодуються пізніше, коли їх уперше шукають
  en: Chunks are embedded later, the first time they are searched for
- [x] uk: Кодується весь документ, а pooling токенів іде окремо за чанками
  en: The whole document is encoded, then token vectors are pooled per chunk
- [ ] uk: LLM дописує до кожного чанка короткий опис його місця в документі
  en: An LLM adds a short note to each chunk about its place in the document

why.uk: Long-context модель пропускає через себе весь документ, тож вектори токенів кожного чанка вже «бачать» сусідні частини, а pooling робиться окремо для кожного чанка. Опис від LLM — це contextual retrieval, інший підхід до тієї самої проблеми.
why.en: A long-context model processes the whole document, so each chunk's token vectors already "see" the neighbouring parts, and pooling is done separately per chunk. A note written by an LLM is contextual retrieval, a different approach to the same problem.

#### 14

uk: Ви індексуєте Python-репозиторій splitter-ом на 500 токенів, який не враховує синтаксис. Що піде не так і як краще?
en: You index a Python repository with a 500-token splitter that ignores syntax. What goes wrong and what is better?

- [ ] uk: Нічого: код лаконічніший за прозу, тож підійде будь-який splitter
  en: Nothing: code is terser than prose, so any splitter fits
- [ ] uk: Код треба індексувати лише цілими файлами, хоч би якими довгими
  en: Code must be indexed as whole files only, however long they are
- [ ] uk: Видалити з коду коментарі й docstrings, щоб чанки вийшли меншими
  en: Strip comments and docstrings from code so chunks get smaller
- [x] uk: Функції ріжуться навпіл; краще різати за межами функцій і класів
  en: Functions get cut in half; split at function and class boundaries

why.uk: Половина функції без сигнатури чи тіла погано знаходиться і марна як контекст. Language-aware splitters (наприклад, `RecursiveCharacterTextSplitter.from_language` у LangChain або splitters на основі AST) ріжуть за визначеннями функцій і класів.
why.en: Half a function without its signature or body is hard to find and useless as context. Language-aware splitters (for example, `RecursiveCharacterTextSplitter.from_language` in LangChain or AST-based splitters) cut at function and class definitions.

#### 15

uk: Нічний ingestion упав на середині, і його запустили знову з початку. Що гарантує ідемпотентний ingestion?
en: A nightly ingestion crashed halfway and was restarted from the beginning. What does idempotent ingestion guarantee?

- [x] uk: Повторний запуск дає той самий стан індексу без дублікатів
  en: A rerun yields the same index state with no duplicate chunks
- [ ] uk: Повторний запуск продовжить рівно з того документа, на якому впав
  en: The rerun resumes exactly from the document where it crashed
- [ ] uk: Ingestion ніколи не падає, бо кожен крок має retry
  en: Ingestion never crashes, because every step has a retry
- [ ] uk: Усі чанки рахуються заново, щоб уникнути часткового стану
  en: All chunks are recomputed to avoid a partial state

why.uk: Ідемпотентність означає, що повторне виконання не змінює результат: чанки мають детерміновані id (наприклад, з `document_id` і позиції) і записуються через upsert, а незмінені пропускаються за `content_hash`. Продовження з місця падіння — окрема властивість (checkpointing).
why.en: Idempotency means a repeated run does not change the result: chunks have deterministic ids (for example, from `document_id` and position) and are written with an upsert, while unchanged ones are skipped by `content_hash`. Resuming from the crash point is a separate property (checkpointing).

### Quiz: advanced

#### 1

uk: Документи у wiki часто редагують, і після правок RAG іноді відповідає за старою версією. Як це виправити?
en: Wiki documents are edited often, and after edits RAG sometimes answers from the old version. How do you fix it?

- [ ] uk: Додавати нові чанки поруч і покладатися на reranker, що обере свіжі
  en: Add new chunks alongside and rely on the reranker to pick fresh ones
- [x] uk: Замінювати всі чанки документа в одній транзакції
  en: Replace all of a document's chunks in one transaction
- [ ] uk: Раз на місяць повністю перебудовувати індекс з нуля
  en: Rebuild the whole index from scratch once a month
- [ ] uk: Зберігати в індексі лише документи за останні 30 днів
  en: Keep only documents from the last 30 days in the index

why.uk: Старі чанки, що лишилися після правки, продовжують знаходитися. Видалення за `document_id` і вставка нових в одній транзакції гарантують, що пошук бачить або стару, або нову версію, але не суміш.
why.en: Stale chunks left after an edit keep being found. Deleting by `document_id` and inserting the new ones in one transaction guarantees that search sees either the old or the new version, never a mix.

#### 2

uk: Таблиці в PDF-звітах ріжуться посеред рядків, і відповіді про цифри стають неправильними. Що робити?
en: Tables in PDF reports are cut mid-row, and answers about numbers become wrong. What do you do?

- [ ] uk: Збільшити overlap до 50%, щоб рядки повторювалися
  en: Raise overlap to 50% so the rows get repeated
- [ ] uk: Зменшити чанки до 100 токенів, щоб рядок був окремо
  en: Shrink chunks to 100 tokens so each row stands alone
- [x] uk: Парсити таблиці цілими й тримати рядки з заголовком
  en: Parse tables whole and keep rows with their header
- [ ] uk: Прибрати таблиці з індексу, бо embeddings їх не розуміють
  en: Remove tables from the index, since embeddings do not understand them

why.uk: Рядок без заголовка таблиці втрачає зміст: число без назви колонки марне. Layout-aware парсер (наприклад, Docling) виділяє таблицю, а chunker тримає її цілою або повторює заголовок у кожній частині.
why.en: A row without the table header loses its meaning: a number without a column name is useless. A layout-aware parser (for example, Docling) extracts the table, and the chunker keeps it whole or repeats the header in each part.

#### 3

uk: У wiki змінили права доступу до документа (закрили для відділу), але сам текст не змінився. Як зробити, щоб RAG одразу перестав віддавати його чанки цьому відділу?
en: In a wiki, a document's access rights were changed (closed to a department) while its text did not change. How do you make RAG stop returning its chunks to that department right away?

- [ ] uk: Повторно порахувати embeddings усіх чанків документа, щоб нові права набули чинності
  en: Re-embed every chunk of that document so that the new access rights take effect
- [ ] uk: Чекати наступної повної переіндексації корпусу, яка підхопить нові права
  en: Wait for the next scheduled full re-index of the corpus to pick up the new rights
- [x] uk: Подією чи періодичним sync оновити ACL-metadata чанків без re-embedding
  en: Update the chunks' ACL metadata via an event or periodic sync, without re-embedding
- [ ] uk: Кешувати права користувача в сесії й перечитувати їх із wiki раз на день
  en: Cache the user's rights in the session and re-read them from the wiki once a day

why.uk: ACL не впливає на вектор, тому достатньо оновити metadata чанків: за webhook/подією від джерела або періодичним sync. Content hash не змінився, тож re-embedding зайвий, а затримка між зміною прав і sync і є вікном витоку.
why.en: The ACL does not affect the vector, so updating the chunk metadata is enough, driven by a webhook/event from the source or a periodic sync. The content hash did not change, so re-embedding is wasteful, and the delay between a permission change and the sync is the leak window.

#### 4

uk: Чанк «Ставка зросла на 3% з 1 квітня» знаходиться погано, бо в ньому немає назви продукту, про який іде мова. Що найкраще допоможе?
en: The chunk "The rate rose by 3% from 1 April" is hard to find because it does not name the product it is about. What helps most?

- [ ] uk: Поставити `temperature` 0 під час генерації відповіді
  en: Set `temperature` to 0 when generating the answer
- [ ] uk: Взяти embedding-модель з більшою розмірністю векторів
  en: Switch to a model with more vector dimensions
- [ ] uk: Прибрати з чанків займенники через регулярний вираз
  en: Strip pronouns from chunks with a regular expression
- [x] uk: Додати до чанка назву документа чи згенерований контекст
  en: Add the document title or generated context to the chunk

why.uk: Чанк, вирваний з документа, втрачає сутність, про яку говорить. Заголовки чи контекст від LLM повертають її в текст, і тоді і embeddings, і keyword search знаходять чанк за назвою продукту.
why.en: A chunk torn out of its document loses the entity it talks about. Headings or LLM-generated context put it back into the text, so both embeddings and keyword search find the chunk by product name.

#### 5

uk: Корпус містить короткі FAQ-записи і довгі договори, і все ріжеться одним splitter на 1000 токенів. Відповіді на FAQ-питання змішують сусідні записи. Що робити?
en: The corpus has short FAQ entries and long contracts, and everything is cut by one 1000-token splitter. Answers to FAQ questions mix up neighbouring entries. What do you do?

- [ ] uk: Зменшити розмір чанка до 200 токенів для всього корпусу
  en: Shrink the chunk size to 200 tokens across the whole corpus
- [ ] uk: Перейти на embedding-модель з набагато довшим вхідним вікном
  en: Switch to an embedding model with a much longer input window
- [x] uk: Chunking за типом документа: FAQ-запис цілим, договір за розділами
  en: Chunk per document type: whole FAQ entries, contracts by section
- [ ] uk: Додати overlap 50%, щоб записи ніколи не розривалися посередині
  en: Add 50% overlap so that entries are never torn in the middle

why.uk: Один розмір не підходить різним структурам: 1000 токенів FAQ — це кілька записів в одному векторі, а договір потребує меж за розділами. Splitter за типом документа зберігає природні одиниці змісту, а eval з тегами за типом документа показує ефект на кожному сегменті.
why.en: One size does not fit different structures: 1000 tokens of FAQ are several entries in one vector, while a contract needs section boundaries. A splitter per document type keeps the natural units of meaning, and an eval tagged by document type shows the effect on each segment.

#### 6

uk: OCR і парсинг 50k PDF зайняли тиждень. Тепер ви хочете випробувати інший розмір чанків. Що мало бути в архітектурі ingestion, щоб це було дешево?
en: OCR and parsing of 50k PDFs took a week. Now you want to try a different chunk size. What should the ingestion architecture have had to make this cheap?

- [ ] uk: Зберігати лише вектори, бо текст чанка можна відновити з embedding
  en: Store only vectors, since chunk text can be recovered from the embedding
- [x] uk: Окремо зберігати результат парсингу, щоб re-chunking не парсив PDF
  en: Store parsing output separately so re-chunking skips the PDFs
- [ ] uk: Робити chunking до OCR, щоб розпізнавати лише потрібні фрагменти
  en: Chunk before OCR so only the needed fragments get recognised
- [ ] uk: Під час першого запуску зберегти чанки всіх можливих розмірів
  en: Store chunks of every possible size during the first run

why.uk: Парсинг (особливо OCR) зазвичай найдорожчий етап, а chunking і embeddings змінюються частіше. Збережене проміжне представлення (Markdown чи JSON від Docling) зі своїм hash дає змогу перерізати й перекодувати корпус без повторного парсингу.
why.en: Parsing (especially OCR) is usually the most expensive stage, while chunking and embeddings change more often. A stored intermediate representation (Markdown or JSON from Docling) with its own hash lets you re-chunk and re-embed the corpus without parsing again.

#### 7

uk: Contextual retrieval для 200k чанків означає 200k викликів LLM, і кожен отримує весь документ. Як зробити вартість прийнятною?
en: Contextual retrieval for 200k chunks means 200k LLM calls, each receiving the whole document. How do you make the cost acceptable?

- [ ] uk: Передавати LLM лише сам чанк без документа
  en: Pass the LLM only the chunk, without the document
- [ ] uk: Генерувати контекст під час запиту лише для знайдених чанків
  en: Generate the context at query time, only for the chunks retrieved
- [ ] uk: Згенерувати один спільний контекст для всього корпусу
  en: Generate one shared context for the whole corpus
- [x] uk: Prompt caching документа для його чанків і дешева модель
  en: Cache the document prompt across its chunks, use a cheap model

why.uk: Документ однаковий для всіх його чанків, тож prompt caching робить повторне читання дешевим, а для короткого контексту вистачає малої моделі; саме так описує підхід Anthropic. Без документа LLM не знає контексту, а генерація під час запиту не допоможе знайти чанк, якого retrieval не знайшов.
why.en: The document is the same for all its chunks, so prompt caching makes re-reading it cheap, and a small model is enough for a short context; this is how Anthropic describes the approach. Without the document the LLM has no context, and generating at query time cannot help find a chunk retrieval missed.

#### 8

uk: Команда хоче замінити contextual retrieval на late chunking, щоб не платити за LLM. Яке обмеження треба врахувати?
en: A team wants to replace contextual retrieval with late chunking to avoid paying for an LLM. Which constraint must they consider?

- [x] uk: Потрібна long-context модель з доступом до векторів токенів
  en: It needs a long-context model with access to token vectors
- [ ] uk: Late chunking працює лише з BM25, а не з embeddings
  en: Late chunking works only with BM25, not with embeddings
- [ ] uk: Late chunking вимагає чанків однакової довжини в символах
  en: Late chunking requires chunks of equal character length
- [ ] uk: Late chunking потребує LLM, яка пише окремий опис кожного чанка
  en: Late chunking needs an LLM to write a note for every chunk

why.uk: Late chunking робить pooling векторів токенів у межах кожного чанка, тож потрібна модель, що віддає token-level виходи й вміщує весь документ (зазвичай self-hosted). Типовий embedding API повертає один готовий вектор на input, а BM25-частина пошуку, на відміну від contextual retrieval, нічого не виграє.
why.en: Late chunking pools token vectors within each chunk, so it needs a model that exposes token-level outputs and fits the whole document (usually self-hosted). A typical embedding API returns one finished vector per input, and the BM25 side of search gains nothing, unlike with contextual retrieval.

#### 9

uk: Корпус містить десятки копій однієї політики (у різних папках і версіях), і top-10 заповнюється майже однаковими чанками. Що зробити на рівні ingestion?
en: The corpus holds dozens of copies of one policy (in different folders and versions), and the top 10 fills with near-identical chunks. What do you do at ingestion level?

- [ ] uk: Збільшити top-k до 100, щоб серед дублікатів знайшлися інші документи
  en: Raise top-k to 100 so that other documents show up among the duplicates
- [ ] uk: Зменшити overlap до нуля, щоб чанки перестали повторюватися
  en: Cut overlap to zero so chunks stop repeating
- [x] uk: Дедуплікація за hash і near-duplicate пошуком з канонічною копією
  en: Dedupe by hash and near-duplicate detection, keep one canonical copy
- [ ] uk: Індексувати кожну копію іншою embedding-моделлю
  en: Index each copy with a different embedding model

why.uk: Точні копії ловить content hash, а майже однакові версії — near-duplicate detection (наприклад, MinHash). Канонічна версія з metadata про інші розташування звільняє top-k для різних джерел; overlap тут ні до чого.
why.en: Exact copies are caught by a content hash, and near-identical versions by near-duplicate detection (for example, MinHash). A canonical version with metadata about the other locations frees the top-k for different sources; overlap has nothing to do with it.

#### 10

uk: Нічний ingestion обробляє 20k документів, і один битий PDF кидає exception, через що падає весь запуск. Як це спроєктувати правильно?
en: A nightly ingestion processes 20k documents, and one broken PDF throws an exception that crashes the whole run. How should it be designed?

- [ ] uk: Обгорнути все в `try/except` і мовчки пропускати документи з помилкою
  en: Wrap everything in `try/except` and silently skip failing documents
- [x] uk: Обробляти документи окремо, з retries і статусом помилки для битих
  en: Per-document processing with retries and an error status on failure
- [ ] uk: Валідувати весь корпус і не стартувати, доки є хоч один битий файл
  en: Validate the whole corpus and not start while any file is broken
- [ ] uk: Запускати ingestion однією транзакцією, щоб відкотити все разом
  en: Run ingestion as one transaction so everything rolls back together

why.uk: Ізоляція помилок на рівні документа дає змогу решті корпусу оновитися, retries покривають тимчасові збої, а статус помилки робить проблему видимою для моніторингу й повторної обробки. Мовчазний пропуск ховає втрату даних, а одна транзакція на весь корпус перетворює один файл на відмову всього запуску.
why.en: Isolating failures per document lets the rest of the corpus update, retries cover transient faults, and an error status makes the problem visible for monitoring and reprocessing. Silent skipping hides data loss, and a single transaction for the whole corpus turns one file into a failure of the entire run.

## Skill: retrieval-quality

uk: Якість retrieval
en: Retrieval quality
requires: vector-search, chunking-ingestion

### Description

uk: Hybrid search (full-text або BM25 разом із dense) та обʼєднання результатів через Reciprocal Rank Fusion, reranking cross-encoder моделями або rerank API, query rewriting, multi-query і HyDE. Query expansion і decomposition складених питань, context compression перед генерацією, metadata-фільтри (категорія, tenant) усередині retrieval-запиту для multi-tenant систем. Офлайн-метрики retrieval (recall@k, MRR, nDCG) на розміченому наборі запитів і error analysis промахів.
en: Hybrid search (full-text or BM25 together with dense) and merging results with Reciprocal Rank Fusion, reranking with cross-encoder models or rerank APIs, query rewriting, multi-query and HyDE. Query expansion and decomposition of compound questions, context compression before generation, and metadata filters (category, tenant) inside the retrieval query for multi-tenant systems. Offline retrieval metrics (recall@k, MRR, nDCG) on a labelled query set, and error analysis of misses.

### Sources

- [BEIR: A heterogeneous benchmark for zero-shot IR (arXiv)](https://arxiv.org/abs/2104.08663)
- [Reciprocal Rank Fusion (Cormack et al., SIGIR 2009)](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)
- [PostgreSQL: Controlling text search](https://www.postgresql.org/docs/current/textsearch-controls.html)
- [Sentence Transformers: Retrieve and re-rank](https://sbert.net/examples/cross_encoder/applications/README.html)
- [Cohere: Rerank overview](https://docs.cohere.com/docs/rerank-overview)
- [HyDE: Precise zero-shot dense retrieval without relevance labels (arXiv)](https://arxiv.org/abs/2212.10496)
- [Pinecone: Hybrid search](https://www.pinecone.io/learn/hybrid-search-intro/)

### Tasks

- uk: На таблиці чанків із `chunking-ingestion` написати 50+ запитів і позначити релевантні `chunk_id` у `qrels.jsonl` (`{query_id, query, relevant_ids}`; чернетки питань можна згенерувати LLM з випадкових чанків) і написати `eval.py`, що приймає функцію-retriever і друкує recall@5, recall@20, MRR і nDCG@10; перевірити на іграшковому прикладі з відомими значеннями.
  en: On the chunk table from `chunking-ingestion`, write 50+ queries and mark the relevant `chunk_id`s in `qrels.jsonl` (`{query_id, query, relevant_ids}`; drafting questions from random chunks with an LLM is fine). Write `eval.py` that takes a retriever function and prints recall@5, recall@20, MRR and nDCG@10. Check it on a toy example with known values.
- uk: Додати generated-колонку `tsvector` з GIN-індексом і пошук через `websearch_to_tsquery` + `ts_rank_cd`; запустити `eval.py` для dense і full-text на всіх запитах і на підмножині з 10+ запитів з кодами помилок, артикулами чи іменами (додати їх у qrels, якщо такі рядки є в корпусі) та записати обидва рядки метрик.
  en: Add a generated `tsvector` column with a GIN index and search via `websearch_to_tsquery` + `ts_rank_cd`. Run `eval.py` for dense and full-text on all queries and on a subset of 10+ queries with error codes, SKUs or names (add them to qrels if the corpus has such strings), and record both metric rows.
- uk: Обʼєднати dense і full-text результати через Reciprocal Rank Fusion (k = 60) і показати зміну метрик порівняно з кожним методом окремо.
  en: Merge dense and full-text results with Reciprocal Rank Fusion (k = 60) and show how the metrics change compared with each method alone.
- uk: Переранжувати top-50 кандидатів cross-encoder моделлю (наприклад, `cross-encoder/ms-marco-MiniLM-L6-v2`) або rerank API і заміряти приріст nDCG@10 та додану latency.
  en: Rerank the top 50 candidates with a cross-encoder model (for example, `cross-encoder/ms-marco-MiniLM-L6-v2`) or a rerank API, and measure the nDCG@10 gain and the added latency.
- uk: Написати 15 розмовних кейсів (2-3 репліки історії + follow-up на кшталт «а як це налаштувати?») з qrels; реалізувати переписування LLM у самодостатній запит і multi-query (3 варіанти, обʼєднання через RRF) та записати recall@5 для сирого follow-up | переписаного | multi-query. (Платний API, < $0.1.)
  en: Write 15 conversational cases (2-3 turns of history + a follow-up like "and how do I configure it?") with qrels. Implement LLM rewriting into a standalone query, and multi-query (3 variants merged with RRF). Record recall@5 for raw follow-up | rewritten | multi-query. (Paid API, < $0.1.)
- uk: Реалізувати query decomposition: LLM розбиває складене питання на 2–4 підзапити, retrieval виконується для кожного, результати обʼєднуються через RRF; порівняти recall з одним запитом на 15 багатоскладових питаннях. (Платний API, < $0.1.)
  en: Implement query decomposition: an LLM splits a compound question into 2-4 sub-queries, retrieval runs for each, and the results are merged with RRF; compare recall with a single query on 15 multi-part questions. (Paid API, < $0.1.)
- uk: Додати фільтри за категорією документа і `tenant_id` в обидві гілки hybrid search (dense і full-text) та написати тест, що запит одного tenant ніколи не повертає чанків іншого.
  en: Add document-category and `tenant_id` filters to both branches of hybrid search (dense and full-text), and write a test that one tenant's query never returns another tenant's chunks.
- uk: Взяти 20 запитів із recall@5 = 0 з `eval.py`, записати таблицю запит | причина (немає в корпусі / поганий chunking / лексичний розрив / хибний фільтр) | примітка, виправити найчастішу причину й перезапустити `eval.py`, записавши recall@5 і nDCG@10 до й після.
  en: Take 20 queries with recall@5 = 0 from `eval.py` and record a table: query | cause (not in corpus / poor chunking / vocabulary gap / wrong filter) | note. Fix the most frequent cause and rerun `eval.py`, recording recall@5 and nDCG@10 before and after.

### Project

uk: Advanced RAG retrieval із задокументованим експериментом над таблицею чанків із `chunking-ingestion` (FastAPI docs + arXiv PDF), де кожен документ має синтетичні `tenant_id` і категорію: (1) baseline semantic search, keyword search (full-text або BM25), hybrid через RRF і hybrid + reranker (локальний cross-encoder, наприклад `cross-encoder/ms-marco-MiniLM-L6-v2`) доступні через один інтерфейс і перемикаються конфігом, а debug-режим повертає scores кожного етапу; (2) фільтри за категорією документа і tenant застосовуються в самому retrieval-запиті, і integration test доводить, що дані різних tenants не перетинаються; (3) query rewriting (самодостатній запит і multi-query) вмикається й оцінюється окремо на 15 розмовних кейсах із task 5 з таблицею mode (raw / standalone / multi-query) | recall@5; (4) розмічений набір щонайменше зі 100 запитів з qrels (50+ із task 1, доповнені, разом із запитами з кодами помилок і назвами з task 2) зберігається у репозиторії з версіями, а таблиця в README порівнює всі стратегії за Recall@5, MRR@10, nDCG@10 і p95 latency, з одним рядком висновку на стратегію; (5) перевірка в CI падає, якщо nDCG@10 знизився відносно закоміченого baseline більше, ніж на поріг із конфігу (за замовчуванням 0.02). (Платний API, < $1.)
en: Advanced RAG retrieval with a documented experiment over the chunk table from `chunking-ingestion` (FastAPI docs + arXiv PDFs), where every document has a synthetic `tenant_id` and category: (1) baseline semantic search, keyword search (full-text or BM25), hybrid with RRF, and hybrid + reranker (a local cross-encoder such as `cross-encoder/ms-marco-MiniLM-L6-v2`) sit behind one interface and are switched by config, and a debug mode returns the scores of every stage; (2) document-category and tenant filters are applied inside the retrieval query itself, and an integration test proves that different tenants' data never overlap; (3) query rewriting (standalone query and multi-query) is switched on and evaluated separately on task 5's 15 conversational cases, with a table mode (raw / standalone / multi-query) | recall@5; (4) a labelled set of at least 100 queries with qrels (task 1's 50+ extended, including task 2's error-code and name queries) is versioned in the repository, and a README table compares all strategies by Recall@5, MRR@10, nDCG@10 and p95 latency, with one line of conclusion per strategy; (5) a CI check fails if nDCG@10 drops below the committed baseline by more than a threshold from config (default 0.02). (Paid API, < $1.)

### Quiz: basic

#### 1

uk: Чому dense search часто погано знаходить запити на кшталт `ERR_CONN_4012` чи артикул товару?
en: Why does dense search often do poorly on queries like `ERR_CONN_4012` or a product SKU?

- [ ] uk: Embedding-моделі не приймають цифри у вхідному тексті
  en: Embedding models do not accept digits in the input text
- [x] uk: Рідкісні точні токени слабко впливають на вектор
  en: Rare exact tokens barely shape the embedding vector
- [ ] uk: Такі запити закороткі, щоб порахувати cosine similarity
  en: Such queries are too short to compute cosine similarity
- [ ] uk: Векторні індекси відкидають спеціальні символи в запитах
  en: Vector indexes discard special characters in queries

why.uk: Embeddings кодують загальний зміст, і два різні коди помилок дають майже однакові вектори. Full-text або BM25 шукає точний збіг токена, тому hybrid search закриває цю слабкість.
why.en: Embeddings encode overall meaning, and two different error codes produce nearly identical vectors. Full-text or BM25 looks for an exact token match, which is why hybrid search covers this weakness.

#### 2

uk: Як працює Reciprocal Rank Fusion?
en: How does Reciprocal Rank Fusion work?

- [ ] uk: Нормалізує scores обох методів у діапазон від 0 до 1 і бере середнє
  en: Normalises both methods' scores into the 0 to 1 range and averages them
- [ ] uk: Бере всі результати методу з вищим максимальним score
  en: Takes all results of the method with the higher top score
- [ ] uk: Перемножує scores двох методів для кожного документа
  en: Multiplies the two methods' scores for each document
- [x] uk: Сумує 1/(k + rank) зі списків, ігноруючи сирі scores
  en: Sums 1/(k + rank) over the lists, ignoring raw scores

why.uk: RRF використовує лише позиції, тому не потребує узгодження шкал cosine і BM25. Константа k (у статті 60) зменшує вагу різниці між верхніми позиціями.
why.en: RRF uses only positions, so it does not need the cosine and BM25 scales to be aligned. The constant k (60 in the paper) dampens the difference between the top positions.

#### 3

uk: Чим cross-encoder reranker відрізняється від bi-encoder?
en: How does a cross-encoder reranker differ from a bi-encoder?

- [x] uk: Читає запит і документ разом: точніше, але повільніше
  en: Reads query and document together: more accurate, slower
- [ ] uk: Обчислює вектори документів заздалегідь, тому працює швидше
  en: It computes document vectors in advance, so it runs faster
- [ ] uk: Порівнює лише ключові слова й обходиться без нейромережі
  en: It compares only keywords and works without a neural network
- [ ] uk: Працює тільки з документами, коротшими за 50 токенів
  en: It works only with documents shorter than 50 tokens

why.uk: Cross-encoder бачить пару «запит — документ» одночасно, тож attention порівнює їх напряму. Заздалегідь нічого не порахуєш, тому його застосовують лише до десятків кандидатів після швидкого retrieval.
why.en: A cross-encoder sees the query-document pair at once, so attention compares them directly. Nothing can be precomputed, so it is applied only to tens of candidates after fast retrieval.

#### 4

uk: Що вимірює recall@10?
en: What does recall@10 measure?

- [ ] uk: Частку релевантних серед 10 повернутих результатів
  en: The share of relevant items among the 10 returned results
- [ ] uk: Позицію першого релевантного результату в списку
  en: The position of the first relevant result in the list
- [x] uk: Частку всіх релевантних документів у top-10
  en: The share of all relevant documents found in the top 10
- [ ] uk: Час, за який сервіс повертає перші 10 результатів
  en: The time it takes the service to return the first 10 results

why.uk: Recall@k показує, скільки з усіх релевантних документів знайдено в перших k. Частка релевантних серед повернутих — це precision@k, а позицію першого влучання враховує MRR.
why.en: Recall@k shows how many of all relevant documents were found in the first k. The share of relevant items among those returned is precision@k, and MRR accounts for the position of the first hit.

#### 5

uk: Що робить HyDE?
en: What does HyDE do?

- [ ] uk: Ранжує документи за кількістю спільних слів із запитом
  en: Ranks documents by the number of words shared with the query
- [x] uk: Шукає за embedding гіпотетичної відповіді від LLM
  en: Searches by the embedding of a hypothetical LLM answer
- [ ] uk: Розбиває запит на підзапити й обʼєднує їхні відповіді
  en: Splits the query into sub-queries and merges their answers
- [ ] uk: Додає до запиту синоніми зі словника перед пошуком
  en: Adds synonyms from a dictionary to the query before search

why.uk: Гіпотетична відповідь, навіть з помилками у фактах, за формою схожа на документи, тому її вектор ближчий до релевантних чанків, ніж вектор короткого питання. Ціна — додатковий виклик LLM перед пошуком.
why.en: A hypothetical answer, even with factual errors, looks like the documents in form, so its vector is closer to relevant chunks than the vector of a short question. The cost is an extra LLM call before search.

#### 6

uk: Два retrievers мають однаковий recall@10, але в першого релевантний документ зазвичай на 1-й позиції, а в другого — на 9-й. Яка метрика покаже різницю?
en: Two retrievers have the same recall@10, but the first usually puts the relevant document at position 1 and the second at position 9. Which metric shows the difference?

- [ ] recall@20
- [ ] hit rate@10
- [x] MRR
- [ ] precision@10

why.uk: MRR усереднює 1/rank першого релевантного результату, тож позиція 1 дає 1, а позиція 9 — близько 0,11. Hit rate, recall і precision у межах top-10 тут однакові.
why.en: MRR averages 1/rank of the first relevant result, so position 1 scores 1 and position 9 about 0.11. Hit rate, recall and precision within the top 10 are the same here.

#### 7

uk: Користувач питає: «Чим тариф Pro відрізняється від Team за ціною і лімітами API?» Що робить query decomposition?
en: A user asks: "How does the Pro plan differ from Team in price and API limits?" What does query decomposition do?

- [ ] uk: Перекладає питання англійською перед пошуком у всьому корпусі
  en: Translates the question into English before searching the whole corpus
- [ ] uk: Додає до запиту синоніми слів «ціна» й «ліміт» зі словника
  en: Adds dictionary synonyms of "price" and "limit" to the query
- [x] uk: Ділить його на підзапити, шукає за кожним і обʼєднує результати
  en: Splits it into sub-queries, searches each and merges the results
- [ ] uk: Стискає знайдені чанки, щоб вони вмістилися в контекст
  en: Compresses the retrieved chunks so they fit into the context

why.uk: Складене питання поєднує кілька тем, і один вектор лягає «між» ними. Окремі підзапити («ціна Pro», «ліміти API Team» тощо) знаходять кожен свій чанк, а обʼєднання дає повний контекст. Синоніми — це query expansion, а стиснення — context compression.
why.en: A compound question mixes several topics, and a single vector lands "between" them. Separate sub-queries ("Pro price", "Team API limits" and so on) each find their own chunk, and merging gives the full context. Synonyms are query expansion, and compression is context compression.

#### 8

uk: Навіщо context compression після retrieval?
en: Why apply context compression after retrieval?

- [x] uk: Лишити лише релевантне питанню й зекономити токени
  en: Keep only what is relevant to the question and save tokens
- [ ] uk: Зменшити розмір векторів у індексі без втрати recall
  en: Shrink the vectors in the index without losing any recall
- [ ] uk: Стиснути документи перед збереженням у PostgreSQL
  en: Compress the documents before storing them in PostgreSQL
- [ ] uk: Пришвидшити обчислення embeddings для довгих запитів
  en: Speed up computing embeddings for long queries

why.uk: Чанк часто містить кілька абзаців, з яких питанню відповідає один. Context compression (екстрактивний відбір речень чи LLM-фільтр) зменшує токени й шум у prompt, але сам може викинути потрібне, тому його ефект перевіряють на eval set.
why.en: A chunk often holds several paragraphs, only one of which answers the question. Context compression (extractive sentence selection or an LLM filter) cuts tokens and noise in the prompt, but it can drop something needed itself, so its effect is checked on an eval set.

#### 9

uk: Для трьох запитів перший релевантний результат стоїть на позиції 1, на позиції 2, а для третього його немає в top-10. Яким буде MRR@10?
en: For three queries, the first relevant result is at position 1, at position 2, and missing from the top 10. What is MRR@10?

- [ ] uk: 0,75
  en: 0.75
- [ ] uk: 1,5
  en: 1.5
- [ ] uk: 0,33
  en: 0.33
- [x] uk: 0,5
  en: 0.5

why.uk: MRR усереднює 1/rank першого релевантного результату: (1 + 1/2 + 0) / 3 = 0,5. Запит без влучання дає 0, а не виключається із середнього.
why.en: MRR averages 1/rank of the first relevant result: (1 + 1/2 + 0) / 3 = 0.5. A query with no hit scores 0 rather than being left out of the average.

#### 10

uk: Розмітка оцінює результати як «дуже релевантний», «частково релевантний» і «нерелевантний». Чому для неї краще підходить nDCG@10, ніж recall@10?
en: The labels grade results as "highly relevant", "partly relevant" and "not relevant". Why does nDCG@10 suit them better than recall@10?

- [ ] uk: nDCG не потребує розмітки, бо рахується зі scores retriever
  en: nDCG needs no labels, since it is computed from retriever scores
- [x] uk: nDCG враховує ступінь релевантності й позицію в списку
  en: nDCG weighs the relevance grade and the position in the list
- [ ] uk: nDCG рахує лише перший релевантний результат і ігнорує решту
  en: nDCG counts only the first relevant result and ignores the rest
- [ ] uk: nDCG дорівнює recall, поділеному на кількість запитів
  en: nDCG equals recall divided by the number of queries

why.uk: DCG підсумовує gain кожного результату з дисконтом за позицію, а ділення на ідеальний DCG дає значення від 0 до 1. Recall лише рахує знайдені релевантні документи без оцінок і порядку, а тільки перший результат враховує MRR.
why.en: DCG sums each result's gain with a position discount, and dividing by the ideal DCG gives a value from 0 to 1. Recall only counts the relevant documents found, without grades or order, and MRR is the one that looks only at the first hit.

#### 11

uk: RRF з k = 60: документ A перший у dense-списку й відсутній у BM25-списку, документ B третій в обох списках. Який із них буде вище після fusion?
en: RRF with k = 60: document A is first in the dense list and absent from the BM25 list, and document B is third in both lists. Which one ranks higher after fusion?

- [ ] uk: A, бо перше місце в будь-якому списку переважає
  en: A, because first place in any list outweighs the rest
- [ ] uk: Порівну, бо RRF бере найкращий ранг документа
  en: A tie, because RRF takes a document's best rank
- [x] uk: B, бо внески з обох списків сумуються
  en: B, because contributions from both lists add up
- [ ] uk: Неможливо визначити без сирих scores обох методів
  en: Impossible to tell without both methods' raw scores

why.uk: A отримує 1/61 ≈ 0,0164, а B — 2/63 ≈ 0,0317. RRF винагороджує документи, які обидва методи вважають добрими, і сирі scores для цього не потрібні.
why.en: A gets 1/61 ≈ 0.0164 and B gets 2/63 ≈ 0.0317. RRF rewards documents that both methods rank well, and it needs no raw scores for that.

#### 12

uk: Чим multi-query відрізняється від query decomposition?
en: How does multi-query differ from query decomposition?

- [x] uk: Перефразовує те саме питання, а не ділить на частини
  en: Rephrases the same question rather than splitting it
- [ ] uk: Надсилає запит у кілька різних vector DB одночасно
  en: Sends the query to several vector DBs at the same time
- [ ] uk: Генерує гіпотетичну відповідь і шукає за її embedding
  en: Generates a hypothetical answer and searches by it
- [ ] uk: Ділить питання на підзапити, але шукає лише за першим
  en: Splits the question but searches only the first part

why.uk: Multi-query генерує кілька формулювань того самого питання, щоб знайти чанки, написані іншими словами, і обʼєднує результати, наприклад через RRF. Decomposition ділить складене питання на різні підпитання, а пошук за гіпотетичною відповіддю — це HyDE.
why.en: Multi-query generates several phrasings of the same question to find chunks written in other words, and merges the results, for example with RRF. Decomposition splits a compound question into different sub-questions, and searching by a hypothetical answer is HyDE.

#### 13

uk: У hybrid search фільтр `tenant_id` додали лише в dense-гілку, а про full-text-гілку забули. Що станеться?
en: In hybrid search, a `tenant_id` filter was added only to the dense branch, and the full-text branch was forgotten. What happens?

- [ ] uk: Нічого: RRF сам відкине всі документи, яких немає в dense-списку
  en: Nothing: RRF drops documents that are absent from the dense list
- [ ] uk: Запит упаде з помилкою, бо гілки мають різні умови
  en: The query fails with an error, since the branches differ
- [ ] uk: Full-text-гілка поверне порожній список для всіх запитів
  en: The full-text branch returns an empty list for every query
- [x] uk: Чанки інших tenants потраплять у результат через full-text
  en: Other tenants' chunks get into the results via full-text

why.uk: RRF обʼєднує списки, а не перетинає їх: документ лише з одного списку теж отримує внесок 1/(k + rank). Тому фільтр має стояти в кожній гілці, і це варто закріпити тестом.
why.en: RRF takes the union of the lists, not the intersection: a document from only one list still gets a 1/(k + rank) contribution. So the filter must sit in every branch, and a test should pin this down.

#### 14

uk: Щоб порахувати recall@5 для нового retriever, що потрібно, крім його результатів?
en: To compute recall@5 for a new retriever, what do you need besides its results?

- [ ] uk: Оцінка LLM-judge для кожної згенерованої відповіді
  en: An LLM judge's score for every generated answer
- [x] uk: Qrels: для кожного запиту — id релевантних чанків
  en: Qrels: the ids of the relevant chunks for each query
- [ ] uk: Cosine similarity кожного результату із запитом
  en: The cosine similarity of every result to the query
- [ ] uk: Результати старого retriever на тих самих запитах
  en: The old retriever's results on the very same queries

why.uk: Recall@k — частка релевантних документів, знайдених у top-k, тож треба знати, які документи релевантні: саме це зберігають qrels. Scores самого retriever нічого не кажуть про правильність, а порівняння зі старим retriever показує лише різницю, а не якість.
why.en: Recall@k is the share of relevant documents found in the top k, so you must know which documents are relevant: that is what qrels hold. The retriever's own scores say nothing about correctness, and a comparison with the old retriever shows only the difference, not the quality.

#### 15

uk: Користувачі пишуть «повернути гроші», а в документах — «рефанд» і «відшкодування». Для якого методу пошуку query expansion синонімами дасть найбільше?
en: Users write "get my money back", while the documents say "refund" and "reimbursement". Which search method gains the most from expanding the query with synonyms?

- [ ] uk: Dense search, бо embeddings не бачать синонімів
  en: Dense search, since embeddings do not see synonyms
- [ ] uk: Cross-encoder reranker, бо він читає лише ключові слова
  en: A cross-encoder reranker, since it reads only keywords
- [x] uk: Full-text або BM25, бо вони шукають точні слова
  en: Full-text or BM25, since they match exact words
- [ ] uk: Жодного, бо синоніми завжди погіршують precision
  en: None, since synonyms always hurt precision

why.uk: Лексичний пошук знаходить лише слова запиту (після стемінгу), тож синоніми закривають лексичний розрив. Dense search уже частково ловить близькі за змістом слова, а надмірне розширення може зсунути запит від теми (query drift).
why.en: Lexical search finds only the query's words (after stemming), so synonyms close the vocabulary gap. Dense search already partly catches words with a similar meaning, and excessive expansion can pull the query off topic (query drift).

### Quiz: advanced

#### 1

uk: Reranker підняв nDCG@10 на 12%, але додав 600 мс до p95 latency, і це не вкладається в SLO. Що робити?
en: A reranker raised nDCG@10 by 12% but added 600 ms to p95 latency, which breaks the SLO. What do you do?

- [ ] uk: Прибрати reranker повністю, бо latency важливіша за якість
  en: Remove the reranker completely, since latency matters more than quality
- [x] uk: Переранжувати менше кандидатів меншою моделлю й виміряти
  en: Rerank fewer candidates with a smaller model and measure
- [ ] uk: Переранжувати весь корпус заздалегідь офлайн і зберегти порядок
  en: Rerank the whole corpus offline in advance and store the order
- [ ] uk: Кешувати результати rerank за embedding схожих запитів
  en: Cache rerank results keyed by the embedding of similar queries

why.uk: Latency reranker майже лінійна від кількості пар, тож top-20 замість top-100 і менша модель часто зберігають більшу частину приросту. Офлайн-rerank неможливий, бо score залежить від запиту, а семантичний кеш повертає чужі результати.
why.en: Reranker latency is nearly linear in the number of pairs, so top 20 instead of top 100 and a smaller model often keep most of the gain. Offline reranking is impossible because the score depends on the query, and a semantic cache returns results for other queries.

#### 2

uk: LLM query rewriting підняв recall на розмовних запитах, але запити на кшталт «ціна SKU-48213» він перефразовує і губить артикул. Що робити?
en: LLM query rewriting raised recall on conversational queries, but it rephrases queries like "price of SKU-48213" and loses the SKU. What do you do?

- [ ] uk: Додати в prompt вимогу ніколи не змінювати запит користувача
  en: Add a prompt rule never to change the user's query
- [ ] uk: Повністю відмовитися від rewriting для всіх типів запитів
  en: Drop rewriting completely for every type of query
- [ ] uk: Взяти більшу модель для rewriting, щоб вона не помилялася
  en: Use a larger model for rewriting so it makes no mistakes
- [x] uk: Вмикати rewriting вибірково й шукати також за оригіналом
  en: Rewrite selectively and also search with the original

why.uk: Rewriting корисний для неповних follow-up питань, але шкодить точним запитам. Пошук і за переписаним, і за оригінальним запитом з обʼєднанням через RRF зберігає обидві переваги.
why.en: Rewriting helps with incomplete follow-up questions but hurts exact queries. Searching with both the rewritten and the original query and merging via RRF keeps both benefits.

#### 3

uk: Офлайн-метрики retrieval покращилися на 15%, а скарги користувачів на пошук лишилися на тому ж рівні. Яка найімовірніша причина?
en: Offline retrieval metrics improved by 15%, yet user complaints about search stayed the same. What is the most likely cause?

- [x] uk: Eval set не схожий на реальні запити з production
  en: The eval set does not resemble real production queries
- [ ] uk: Метрики на кшталт nDCG загалом не корелюють з якістю пошуку
  en: Metrics like nDCG do not correlate with search quality in general
- [ ] uk: Користувачі взагалі не помічають покращень, менших за 50%
  en: Users do not notice any improvement smaller than 50% at all
- [ ] uk: Метрики треба рахувати на більшому k, наприклад 100
  en: The metrics should be computed at a larger k, for example 100

why.uk: Синтетичні або вигадані командою запити часто відрізняються від реальних формулюваннями, довжиною й темами. Регулярна вибірка й розмітка запитів з production повертає метрикам звʼязок з досвідом користувачів.
why.en: Synthetic or team-invented queries often differ from real ones in wording, length and topics. Regularly sampling and labelling production queries ties the metrics back to user experience.

#### 4

uk: Команда обʼєднує dense і BM25-результати, складаючи сирі scores: cosine в діапазоні 0,7–0,9, BM25 — від 5 до 40. Що не так?
en: A team merges dense and BM25 results by adding raw scores: cosine in the 0.7-0.9 range, BM25 from 5 to 40. What is wrong?

- [ ] uk: Нічого: сума сирих scores — стандартний спосіб fusion
  en: Nothing: summing raw scores is the standard way to fuse
- [ ] uk: Треба перейти на L2 distance, щоб dense scores були більшими за BM25
  en: They should switch to L2 distance so dense scores outgrow BM25 ones
- [x] uk: Шкали різні, і BM25 домінує; потрібні RRF чи нормалізація
  en: The scales differ and BM25 dominates; use RRF or normalisation
- [ ] uk: BM25 треба замінити на `LIKE`-пошук, бо його scores необмежені
  en: BM25 should be replaced by `LIKE` search, since its scores are unbounded

why.uk: Різниця в кілька одиниць BM25 повністю перекриває весь діапазон cosine, і dense search фактично не впливає на порядок. RRF працює з рангами, а нормалізація з вагами, підібраними на eval set, теж вирівнює внесок методів.
why.en: A difference of a few BM25 points outweighs the entire cosine range, so dense search effectively has no say in the order. RRF works with ranks, and normalisation with weights tuned on an eval set also balances the methods' contributions.

#### 5

uk: Під час error analysis зʼясувалося, що в 9 із 20 «промахів» retriever повернув чанк, який насправді відповідає на питання, але його немає в qrels. Що це означає?
en: During error analysis, 9 of 20 "misses" turn out to be cases where the retriever returned a chunk that does answer the question but is not in the qrels. What does this mean?

- [ ] uk: Retriever перенавчився на eval set, і його треба замінити
  en: The retriever has overfitted to the eval set and must be replaced
- [x] uk: Qrels неповні, метрики занижені; треба доразмітити
  en: The qrels are incomplete, so metrics understate quality; relabel
- [ ] uk: Ці запити треба видалити з eval set як неоднозначні
  en: These queries should be removed from the eval set as ambiguous
- [ ] uk: Треба підняти k, щоб такі чанки потрапляли в метрику
  en: k should be raised so that such chunks count in the metric

why.uk: Розмітку часто роблять за результатами одного baseline, тож релевантні чанки, яких він не знайшов, лишаються без позначки, і новий retriever за них «карають». Доразмітка нових кандидатів (pooling результатів кількох систем) робить порівняння чесним.
why.en: Labels are often made from one baseline's results, so relevant chunks it did not find stay unlabelled and a new retriever is "penalised" for them. Labelling the new candidates (pooling the results of several systems) makes the comparison fair.

#### 6

uk: Після reranker nDCG@10 перестав рости, хоч ви пробували дедалі більші моделі. Reranker отримує top-50, а recall@50 першого етапу — 0,6. Що робити?
en: After the reranker, nDCG@10 stopped improving even though you tried ever larger models. The reranker receives the top 50, and first-stage recall@50 is 0.6. What do you do?

- [ ] uk: Взяти ще більший reranker з довшим контекстом
  en: Take an even larger reranker with a longer context
- [ ] uk: Переранжувати top-10 замість top-50, щоб зменшити шум
  en: Rerank the top 10 instead of the top 50 to cut the noise
- [ ] uk: Поставити другий reranker одразу після першого
  en: Put a second reranker right after the first one
- [x] uk: Підняти recall першого етапу: hybrid, rewriting
  en: Raise first-stage recall: hybrid search, rewriting

why.uk: Reranker лише переставляє кандидатів, а близько 40% релевантних чанків до нього взагалі не доходять, тож жодна модель їх не підніме. Стеля якості — recall першого етапу: hybrid search, кращий chunking чи query rewriting, а також більше кандидатів, якщо дозволяє latency.
why.en: A reranker only reorders candidates, and about 40% of the relevant chunks never reach it, so no model can lift them. The quality ceiling is first-stage recall: hybrid search, better chunking or query rewriting, and more candidates if latency allows.

#### 7

uk: HyDE покращив recall на загальних питаннях, але погіршив на питаннях про внутрішні назви продуктів і кодові імена проєктів. Чому?
en: HyDE improved recall on general questions but hurt it on questions about internal product names and project codenames. Why?

- [x] uk: LLM не знає внутрішніх термінів і пише про інше
  en: The LLM lacks the internal terms and writes off-topic text
- [ ] uk: HyDE працює лише з англомовними запитами й корпусами
  en: HyDE works only with English-language queries and corpora
- [ ] uk: Гіпотетична відповідь задовга для embedding-моделі
  en: The hypothetical answer is too long for the embedding model
- [ ] uk: HyDE вимикає фільтри metadata у retrieval-запиті
  en: HyDE turns off the metadata filters in the retrieval query

why.uk: Гіпотетичний документ допомагає, коли модель приблизно знає предметну область; для внутрішніх назв вона генерує правдоподібний текст про щось інше, і вектор відходить від потрібних чанків. Тому HyDE вмикають вибірково або поєднують з пошуком за оригінальним запитом.
why.en: A hypothetical document helps when the model roughly knows the domain; for internal names it generates plausible text about something else, and the vector drifts away from the right chunks. So HyDE is enabled selectively or combined with a search by the original query.

#### 8

uk: LLM-компресор окремо обробляє кожен із top-20 чанків і скоротив prompt генерації на 60%, але загальна latency зросла, а вартість майже не впала. Чому?
en: An LLM compressor processes each of the top-20 chunks separately and cut the generation prompt by 60%, yet total latency grew and cost barely fell. Why?

- [ ] uk: Скорочений prompt гірше кешується, тож генерація дорожча
  en: A shorter prompt caches worse, so generation costs more
- [x] uk: Компресор сам читає всі ці чанки й додає свої виклики LLM
  en: The compressor reads all those chunks itself and adds LLM calls
- [ ] uk: Моделі генерують довші відповіді на коротший контекст
  en: Models write longer answers when the context is shorter
- [ ] uk: Компресія збільшує кількість чанків, які повертає retriever
  en: Compression raises the number of chunks that the retriever returns

why.uk: Ті самі токени чанків тепер оплачуються у викликах компресора, до них додаються його output і ще один крок перед генерацією. Компресія окупається, коли компресор значно дешевший і швидший (екстрактивна модель чи мала LLM); інакше простіше передати менше чанків після reranker.
why.en: The same chunk tokens are now paid for in the compressor calls, plus its output and one more step before generation. Compression pays off when the compressor is much cheaper and faster (an extractive model or a small LLM); otherwise it is simpler to pass fewer chunks after the reranker.

#### 9

uk: Є 500 розмічених запитів, і команда вибирає між RRF (k = 60) та зваженою сумою нормалізованих scores dense і BM25. Яке твердження правильне?
en: You have 500 labelled queries, and the team is choosing between RRF (k = 60) and a weighted sum of normalised dense and BM25 scores. Which statement is true?

- [ ] uk: RRF завжди точніший, бо взагалі не залежить від шкал scores
  en: RRF is always more accurate, since it ignores score scales
- [ ] uk: Зважена сума не працює, бо BM25 scores не можна нормалізувати
  en: A weighted sum cannot work, since BM25 cannot be normalised
- [ ] uk: Обидва методи дають однаковий порядок, якщо k = 60
  en: Both methods give the same order when k = 60
- [x] uk: Підібрана вага може виграти, але її треба перепідбирати
  en: A weight tuned on the labels can win but needs retuning

why.uk: RRF не потребує налаштування і стійкий, але відкидає величину scores. Зважена сума використовує цю інформацію і з розміткою може дати кращий результат, проте вагу й нормалізацію треба перепідбирати після зміни моделі чи корпусу.
why.en: RRF needs no tuning and is robust, but it discards score magnitudes. A weighted sum uses that information and, with labels, can do better, but the weight and normalisation must be retuned after the model or corpus changes.

#### 10

uk: Retrieval використовує LLM query rewriting, і nDCG@10 на 100 запитах коливається між запусками без жодних змін коду. CI падає, якщо nDCG@10 знизився більш ніж на 0,5%. Що не так?
en: Retrieval uses LLM query rewriting, and nDCG@10 on 100 queries fluctuates between runs with no code changes. CI fails if nDCG@10 drops by more than 0.5%. What is wrong?

- [ ] uk: nDCG@10 не підходить для CI, треба рахувати лише recall@5
  en: nDCG@10 is unfit for CI, and only recall@5 should be computed
- [ ] uk: Eval set треба генерувати заново перед кожним запуском CI
  en: The eval set should be regenerated before every CI run
- [x] uk: Поріг менший за шум; потрібні кілька прогонів і paired-порівняння
  en: The threshold is below the noise; use repeated runs, paired tests
- [ ] uk: Rewriting треба вимкнути в production, щоб метрики були стабільні
  en: Rewriting should be turned off in production to keep metrics stable

why.uk: На 100 запитах і з недетермінованим rewriting різниця в пів відсотка не відрізняється від випадкової. Поріг вибирають за виміряним розкидом (кілька прогонів, bootstrap чи paired-порівняння за запитами), а для eval rewriting кешують або фіксують.
why.en: On 100 queries with non-deterministic rewriting, a half-percent difference is indistinguishable from chance. The threshold is set from the measured spread (repeated runs, bootstrap or per-query paired comparison), and rewriting is cached or pinned for evals.

## Skill: rag-pipelines

uk: RAG-пайплайни в production
en: RAG pipelines in production
requires: retrieval-quality, llm-apis

### Description

uk: Архітектура RAG: офлайн-індексація (завантаження, chunking, embeddings, збереження) та онлайн-шлях запиту (retrieval, збирання контексту, генерація). Збирання контексту (дедуплікація, порядок, token budget), grounded generation з відповіддю лише за джерелами та чесною відмовою, citations через Anthropic Citations API чи анотації OpenAI file search. Оцінка faithfulness і answer relevance, hallucination detection, tracing кожного етапу, контроль доступу, свіжість даних, latency й вартість у production, а також коли варто давати моделі retrieval як tool (agentic RAG) замість фіксованого пайплайна. Фреймворки LangChain і LlamaIndex проти власного коду: що вони дають і де заважають контролю.
en: RAG architecture: offline indexing (loading, chunking, embedding, storage) and the online query path (retrieval, context assembly, generation). Assembling context (deduplication, ordering, token budget), grounded generation that answers only from sources and refuses honestly, citations via the Anthropic Citations API or OpenAI file search annotations. Evaluating faithfulness and answer relevance, hallucination detection, tracing of every stage, access control, data freshness, latency and cost in production, and when to give the model retrieval as a tool (agentic RAG) instead of a fixed pipeline. The LangChain and LlamaIndex frameworks versus your own code: what they give you and where they get in the way of control.

### Sources

- [Retrieval-Augmented Generation for knowledge-intensive NLP tasks (arXiv)](https://arxiv.org/abs/2005.11401)
- [Lost in the Middle: How language models use long contexts (arXiv)](https://arxiv.org/abs/2307.03172)
- [Anthropic: Citations](https://platform.claude.com/docs/en/build-with-claude/citations)
- [OpenAI: File search](https://developers.openai.com/api/docs/guides/tools-file-search)
- [Ragas documentation](https://docs.ragas.io/en/stable/)
- [Retrieval-Augmented Generation for LLMs: A survey (arXiv)](https://arxiv.org/abs/2312.10997)
- [Microsoft: RAG solution design and evaluation guide](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)
- [LangChain: Retrieval](https://docs.langchain.com/oss/python/langchain/retrieval)
- [LlamaIndex: Framework documentation](https://developers.llamaindex.ai/python/framework/)
- [LlamaIndex: Introduction to RAG](https://developers.llamaindex.ai/python/framework/understanding/rag/)

### Tasks

- uk: Взяти таблицю чанків pgvector із `chunking-ingestion` (1000+ чанків з metadata джерела, наприклад документація FastAPI в Markdown + кілька PDF) і написати `ask.py "питання"`: semantic retrieval top-5 → prompt із чанками в `<document id=…>` → відповідь LLM з посиланнями `[id]`; готово, коли на 5 тестових питаннях `id` у відповіді вказують на чанки, що справді містять відповідь. (Платний API, < $0.1.)
  en: Reuse the pgvector chunk table from `chunking-ingestion` (1000+ chunks with source metadata, e.g., FastAPI docs Markdown + a few PDFs). Write `ask.py "question"`: semantic top-5 retrieval → a prompt with chunks in `<document id=…>` tags → an LLM answer citing `[id]`s. Done when, on 5 test questions, the cited ids point at chunks that actually contain the answer. (Paid API, < $0.1.)
- uk: Додати валідатор, що витягує всі `[id]` з відповіді й відхиляє її або один раз перегенеровує, якщо якогось `id` немає серед чанків у prompt; покрити unit-тестом на вручну складеній відповіді з вигаданим `id` і прогнати 20 питань, логуючи кількість відхилених і перегенерованих відповідей. (Платний API, < $0.1.)
  en: Add a validator that extracts every `[id]` from the answer and rejects the answer, or regenerates once, if any id is not among the chunks in the prompt. Cover it with a unit test on a hand-made answer with a fake id, and run 20 questions, logging how many answers were rejected and regenerated. (Paid API, < $0.1.)
- uk: Перед збиранням prompt прибрати майже однакові чанки (cosine між їхніми embeddings > 0.95) й обрізати решту за score до бюджету 3000 tokens (`tiktoken`); логувати `id` і кількість tokens, що потрапили в prompt, і додати тест: контекст ніколи не перевищує бюджет, а два однакові чанки дають один.
  en: Before building the prompt, drop near-duplicate chunks (cosine between their embeddings > 0.95) and cut the rest by score to a 3000-token budget (`tiktoken`). Log the ids and token count that went in, and add a test that the context never exceeds the budget and two identical chunks yield one.
- uk: Увімкнути Anthropic Citations API (документи з `"citations": {"enabled": true}`) і показати в CLI чи UI процитовані фрагменти з посиланням на джерело. (Платний API, кілька центів.)
  en: Enable the Anthropic Citations API (documents with `"citations": {"enabled": true}`) and show the cited passages with links to their sources in a CLI or UI. (Paid API, a few cents.)
- uk: Переранжувати top-20 cross-encoder і відповідати «не знайдено» без виклику LLM, якщо найкращий score нижчий за поріг; підібрати поріг на 10 питаннях із корпусу та 10 поза ним і записати таблицю: правильні відмови (n/10) | хибні відмови на питаннях із корпусу (n/10). (Платний API, < $0.1.)
  en: Rerank the top-20 with a cross-encoder and answer "not found" without calling the LLM when the best score is below a threshold. Tune the threshold on 10 in-corpus and 10 out-of-corpus questions, and record a table: correct refusals (n/10) | wrongly refused in-corpus questions (n/10). (Paid API, < $0.1.)
- uk: Порахувати faithfulness і answer relevancy через Ragas або власний LLM-judge на 30 питаннях і для 5 найгірших записати таблицю питання | faithfulness | relevancy | причина (промах retrieval / контекст проігноровано / вигаданий факт / помилка judge). (Платний API, < $0.5.)
  en: Compute faithfulness and answer relevancy with Ragas or your own LLM judge on 30 questions, and for the 5 worst record a table: question | faithfulness | relevancy | cause (retrieval miss / context ignored / invented fact / judge error). (Paid API, < $0.5.)
- uk: Написати 10 багатокрокових питань (потрібні 2+ документи) з очікуваними відповідями; дати моделі tool `search_docs(query)` у циклі до 5 викликів і записати таблицю варіант (tool / фіксований пайплайн) | правильних (n/10) | середня кількість викликів | середня latency. (Платний API, < $0.2.)
  en: Write 10 multi-step questions (needing 2+ documents) with expected answers. Give the model a `search_docs(query)` tool in a loop of up to 5 calls, and record a table: variant (tool / fixed pipeline) | correct (n/10) | mean tool calls | mean latency. (Paid API, < $0.2.)
- uk: Додати tracing кожного запиту (Langfuse або OpenTelemetry): окремі spans для rewriting, retrieval, rerank і генерації з latency, токенами та вартістю.
  en: Add tracing to every request (Langfuse or OpenTelemetry): separate spans for rewriting, retrieval, rerank and generation with latency, tokens and cost.
- uk: Зібрати той самий Basic RAG на LlamaIndex (`VectorStoreIndex` над pgvector, query engine з джерелами) і порівняти з власною реалізацією на тих самих 20 питаннях за якістю, latency, обсягом коду і тим, що довелося налаштовувати поза фреймворком.
  en: Build the same Basic RAG with LlamaIndex (`VectorStoreIndex` over pgvector, a query engine with sources) and compare it with your own implementation on the same 20 questions by quality, latency, code size and what had to be configured outside the framework.

### Project

uk: Basic RAG як FastAPI-сервіс над корпусом із `chunking-ingestion`: FastAPI docs Markdown (`docs/en/docs` у `fastapi/fastapi`) і 5+ arXiv PDF: (1) ingestion Markdown і PDF з витягуванням тексту, chunking і embeddings у PostgreSQL + pgvector (можна перевикористати пайплайн із `chunking-ingestion`), щонайменше 1000 чанків з metadata (документ, сторінка чи розділ, посилання); (2) змінений документ переіндексується без повної перебудови, а видалений зникає з індексу; (3) кожна відповідь містить citations на фрагменти джерел, система не вигадує джерел (кожне посилання перевіряється серед переданих чанків), а без релевантного контексту чесно відмовляє; (4) фільтр прав користувача (групи доступу, які ви призначаєте документам) застосовується в retrieval, і тест доводить, що чанки із забороненого документа не потрапляють у контекст; (5) eval set з 50+ питань з очікуваними відповідями, з них 10+ без відповіді в корпусі, таблиця в README містить correctness (LLM-суддя проти очікуваної відповіді), faithfulness і частку коректних відмов, а trace кожного запиту логує latency етапів, токени й вартість. (Платний API, ~$5 з `claude-opus-5-5`.)
en: Basic RAG as a FastAPI service over the `chunking-ingestion` corpus: FastAPI docs Markdown (`docs/en/docs` in `fastapi/fastapi`) and 5+ arXiv PDFs: (1) ingestion of Markdown and PDF with text extraction, chunking and embeddings into PostgreSQL + pgvector (reusing your `chunking-ingestion` pipeline is fine), at least 1000 chunks with metadata (document, page or section, link); (2) a changed document is re-indexed without a full rebuild, and a deleted one disappears from the index; (3) every answer has citations to source passages, the system never invents sources (every reference is checked against the chunks passed in), and it refuses honestly when there is no relevant context; (4) the user's permission filter (access groups you assign to documents) is applied in retrieval, and a test proves that chunks from a forbidden document never reach the context; (5) an eval set of 50+ questions with expected answers, 10+ of them with no answer in the corpus, with a README table of correctness (LLM judge against the expected answer), faithfulness and the rate of correct refusals, and a trace of every request logs stage latency, tokens and cost. (Paid API, ~$5 with `claude-opus-5-5`.)

### Quiz: basic

#### 1

uk: Яку проблему RAG розвʼязує насамперед?
en: Which problem does RAG primarily solve?

- [ ] uk: Пришвидшує генерацію, бо дозволяє брати меншу модель
  en: It speeds up generation by allowing a smaller model
- [x] uk: Дає моделі свіжі й приватні дані, яких не було в навчанні
  en: It gives the model fresh and private data it was not trained on
- [ ] uk: Повністю усуває hallucinations у відповідях моделі
  en: It fully eliminates hallucinations in the model's answers
- [ ] uk: Замінює fine-tuning, коли треба змінити стиль відповідей
  en: It replaces fine-tuning when the style of answers must change

why.uk: RAG підставляє знайдені фрагменти в контекст, тож модель відповідає за свіжими й внутрішніми даними без перенавчання. Hallucinations стає менше, але вони не зникають, а стиль краще змінювати prompts або fine-tuning.
why.en: RAG inserts retrieved passages into the context, so the model answers from fresh and internal data without retraining. Hallucinations become rarer but do not vanish, and style is better changed with prompts or fine-tuning.

#### 2

uk: Що показало дослідження «Lost in the Middle»?
en: What did the "Lost in the Middle" study show?

- [ ] uk: Моделі однаково добре використовують будь-яку частину контексту
  en: Models use every part of the context equally well
- [ ] uk: Моделі найкраще використовують середину довгого контексту
  en: Models make the best use of the middle of a long context
- [x] uk: Якість падає, коли потрібний факт стоїть посередині контексту
  en: Quality drops when the needed fact is mid-context
- [ ] uk: Довгий контекст завжди дає кращий результат, ніж retrieval
  en: A long context always gives a better result than retrieval

why.uk: Моделі краще використовують інформацію на початку й наприкінці контексту. Тому найрелевантніші чанки ставлять ближче до країв, а нерелевантні не додають «про запас».
why.en: Models make better use of information at the start and end of the context. That is why the most relevant chunks go near the edges, and irrelevant ones are not added "just in case".

#### 3

uk: Retrieval не знайшов нічого релевантного для питання. Що має зробити добрий RAG-сервіс?
en: Retrieval found nothing relevant for a question. What should a good RAG service do?

- [x] uk: Чесно сказати, що в джерелах відповіді немає
  en: Say honestly that the sources contain no answer
- [ ] uk: Відповісти з загальних знань моделі без позначки
  en: Answer from the model's general knowledge without a note
- [ ] uk: Повторювати пошук з тим самим запитом до успіху
  en: Repeat the search with the same query until it succeeds
- [ ] uk: Повернути сирі top-k чанки замість відповіді
  en: Return the raw top-k chunks instead of an answer

why.uk: Відповідь без джерел виглядає так само впевнено, як і обґрунтована, і користувач не відрізнить вигадку. Явна відмова (або позначка, що це загальні знання) зберігає довіру до системи.
why.en: An answer without sources looks as confident as a grounded one, and the user cannot tell it is made up. An explicit refusal (or a note that it is general knowledge) keeps trust in the system.

#### 4

uk: Навіщо RAG-відповіді citations?
en: Why does a RAG answer need citations?

- [ ] uk: Щоб зменшити кількість input tokens у запиті
  en: To reduce the number of input tokens in the request
- [ ] uk: Щоб модель змогла прочитати PDF-документи без окремого парсера
  en: So that the model can read PDF documents without a separate parser
- [ ] uk: Щоб пришвидшити retrieval на наступних запитах
  en: To speed up retrieval for subsequent requests
- [x] uk: Щоб можна було перевірити, на чому ґрунтується твердження
  en: So you can verify what a claim is based on

why.uk: Citations звʼязують кожне твердження з конкретним фрагментом джерела. Користувач може перевірити відповідь, а система — автоматично знайти твердження без підтвердження.
why.en: Citations tie each claim to a specific source passage. The user can verify the answer, and the system can automatically find claims without support.

#### 5

uk: Що вимірює метрика faithfulness у RAG?
en: What does the faithfulness metric measure in RAG?

- [ ] uk: Чи відповідь стосується поставленого питання
  en: Whether the answer addresses the question asked
- [x] uk: Чи твердження відповіді підтверджені контекстом
  en: Whether the answer's claims are backed by the context
- [ ] uk: Чи retriever знайшов усі релевантні чанки для цього питання
  en: Whether the retriever found all relevant chunks
- [ ] uk: Чи відповідь дослівно збігається з еталонною
  en: Whether the answer matches the reference word for word

why.uk: Faithfulness перевіряє, що модель не додала нічого поза контекстом. Відповідність питанню — це answer relevancy, а повноту знайденого контексту міряє context recall.
why.en: Faithfulness checks that the model added nothing beyond the context. Addressing the question is answer relevancy, and the completeness of the retrieved context is measured by context recall.

#### 6

uk: Після питання про тариф користувач пише «А скільки це коштує для команди?», і retrieval повертає нерелевантні чанки. У чому причина?
en: After a question about a plan, the user writes "And how much is it for a team?", and retrieval returns irrelevant chunks. What is the cause?

- [ ] uk: Embedding-модель не кодує питальні речення без контексту
  en: The embedding model cannot encode questions without context
- [ ] uk: Замалий top-k, його треба підняти до 100
  en: The top-k is too small and must be raised to 100
- [x] uk: Без історії запит неповний, треба зробити його самодостатнім
  en: Without history the query is incomplete; make it standalone
- [ ] uk: У LLM передається замало історії розмови
  en: Too little conversation history is passed to the LLM

why.uk: «Це» відсилає до попереднього повідомлення, тож для пошуку запит позбавлений предмета. Перед retrieval follow-up переписують у самодостатнє питання з урахуванням історії.
why.en: "It" refers to the previous message, so for search the query has no subject. Before retrieval the follow-up is rewritten into a standalone question using the history.

#### 7

uk: Що з переліченого виконується на кожен запит користувача в базовому RAG?
en: Which of these runs on every user request in a basic RAG?

- [ ] uk: Витягування тексту з PDF-документів корпусу
  en: Extracting text from the corpus PDF documents
- [ ] uk: Розбиття документів корпусу на чанки
  en: Splitting the corpus documents into chunks
- [x] uk: Обчислення embedding самого запиту
  en: Computing the embedding of the query itself
- [ ] uk: Обчислення embeddings усіх чанків корпусу
  en: Computing embeddings for all corpus chunks

why.uk: Парсинг, chunking і embeddings документів належать до офлайн-індексації й виконуються, коли документи додають чи змінюють. Онлайн-шлях — це embedding запиту, retrieval, збирання контексту й генерація.
why.en: Parsing, chunking and embedding documents belong to offline indexing and run when documents are added or changed. The online path is the query embedding, retrieval, context assembly and generation.

#### 8

uk: У top-8 потрапили пʼять майже однакових чанків з різних версій однієї сторінки. Навіщо їх дедуплікувати перед prompt?
en: The top 8 includes five near-identical chunks from different versions of one page. Why deduplicate them before the prompt?

- [ ] uk: Модель відмовляється відповідати, якщо бачить повтори
  en: The model refuses to answer when it sees repeats
- [x] uk: Повтори зʼїдають token budget і витісняють інші джерела
  en: Repeats eat the token budget and crowd out other sources
- [ ] uk: Дублікати ламають HNSW-індекс під час наступного пошуку
  en: Duplicates break the HNSW index during the next search
- [ ] uk: Через повтори embedding запиту стає менш точним
  en: Repeats make the query embedding noticeably less accurate

why.uk: Пʼять копій одного тексту не додають інформації, але займають місце, де могли б бути інші релевантні джерела. До того ж різні версії можуть суперечити одна одній, тож варто лишити найсвіжішу.
why.en: Five copies of one text add no information but take the place of other relevant sources. Besides, different versions may contradict each other, so it is worth keeping the latest one.

#### 9

uk: Навіщо в prompt загортати кожен чанк у тег на кшталт `<document id="7">`?
en: Why wrap each chunk in the prompt in a tag like `<document id="7">`?

- [ ] uk: Без тегів API не прийме текст довший за кілька тисяч токенів
  en: Without tags the API rejects text over a few thousand tokens
- [ ] uk: Теги вмикають у моделі окремий режим пошуку по документах
  en: Tags turn on a separate document search mode in the model
- [ ] uk: Теги зменшують кількість input tokens, яку рахує API
  en: Tags reduce the number of input tokens the API bills
- [x] uk: Модель відрізняє джерела від інструкцій і цитує `id`
  en: The model tells sources from instructions and cites the `id`

why.uk: Чіткі межі допомагають моделі не плутати текст документів з інструкціями та між собою, а `id` дає стабільне посилання, яке код потім перевіряє серед переданих чанків. Теги не змінюють лімітів API і самі додають кілька токенів.
why.en: Clear boundaries help the model not confuse document text with instructions or documents with each other, and the `id` gives a stable reference that code then checks against the chunks passed in. Tags do not change API limits and add a few tokens themselves.

#### 10

uk: Ви передаєте документи з `"citations": {"enabled": true}` в Anthropic Messages API. Що містить відповідь?
en: You pass documents with `"citations": {"enabled": true}` to the Anthropic Messages API. What does the response contain?

- [x] uk: Текстові блоки з `citations` на точні фрагменти документів
  en: Text blocks with `citations` to exact document passages
- [ ] uk: Лише список `id` документів, використаних моделлю, без тексту
  en: Only a list of document `id`s the model used, with no text
- [ ] uk: Маркери `[1]` всередині тексту, які треба парсити самому
  en: `[1]`-style markers inside the text that you have to parse
- [ ] uk: Embeddings процитованих фрагментів для подальшого пошуку
  en: Embeddings of the cited passages for later search

why.uk: Відповідь ділиться на текстові блоки, і блок з твердженням із джерела має масив `citations` з `cited_text` і місцем у документі (діапазон символів, сторінок чи блоків). Тому маркери парсити не треба, а посилання завжди вказують на передані документи.
why.en: The response is split into text blocks, and a block with a sourced claim has a `citations` array with `cited_text` and its location in the document (a character, page or block range). So there are no markers to parse, and the references always point to the documents passed in.

#### 11

uk: Retrieval знайшов і статтю про скасування тарифу, і статтю про його налаштування. Модель відповіла лише за другою, хоча користувач питав, як скасувати тариф. Яка метрика це покаже?
en: Retrieval found both the article on cancelling a plan and the article on configuring it. The model answered only from the second one, although the user asked how to cancel. Which metric shows this?

- [ ] Faithfulness
- [ ] Context recall
- [ ] Citation precision
- [x] Answer relevancy

why.uk: Answer relevancy оцінює, наскільки відповідь стосується питання. Faithfulness і точність цитат тут високі, бо всі твердження є в контексті, а context recall оцінює retrieval, який спрацював добре.
why.en: Answer relevancy measures how well the answer addresses the question. Faithfulness and citation precision are high here because every claim is in the context, and context recall judges retrieval, which worked well.

#### 12

uk: Користувач скаржиться на неправильну відповідь, отриману вчора. Що має бути в trace запиту, щоб розібратися?
en: A user complains about a wrong answer they got yesterday. What must the request trace hold to investigate?

- [ ] uk: Лише фінальна відповідь і загальний час обробки запиту
  en: Only the final answer and the total request processing time
- [ ] uk: Лише HTTP-статус відповіді та ідентифікатор користувача
  en: Only the response's HTTP status and the user's identifier
- [x] uk: Переписаний запит, id і scores чанків, prompt і відповідь
  en: The rewritten query, chunk ids and scores, prompt and answer
- [ ] uk: Повна копія векторного індексу на момент виконання запиту
  en: A full copy of the vector index as of the time of the request

why.uk: Маючи проміжні дані кожного етапу, можна відтворити ланцюжок і побачити, де він зламався: rewriting, retrieval, збирання контексту чи генерація. Без них лишається вгадувати, а копія індексу надлишкова.
why.en: With the intermediate data of every stage you can replay the chain and see where it broke: rewriting, retrieval, context assembly or generation. Without it you are left guessing, and a copy of the index is overkill.

#### 13

uk: Чим agentic RAG відрізняється від фіксованого пайплайна?
en: How does agentic RAG differ from a fixed pipeline?

- [x] uk: Модель сама вирішує, чи шукати, що саме і скільки разів
  en: The model decides whether to search, for what and how often
- [ ] uk: Він обходиться без vector DB, бо модель памʼятає корпус
  en: It needs no vector DB, since the model remembers the corpus
- [ ] uk: Він гарантує меншу latency завдяки паралельним агентам
  en: It guarantees lower latency thanks to parallel agents
- [ ] uk: Пошук виконує окремий сервіс, а не код застосунку
  en: Search is done by a separate service rather than app code

why.uk: Retrieval стає tool, і модель викликає його за потреби: переформулює запит, шукає кілька разів для багатокрокових питань або не шукає взагалі. Ціна — більше викликів LLM і вища, менш передбачувана latency.
why.en: Retrieval becomes a tool that the model calls when needed: it rephrases the query, searches several times for multi-step questions, or does not search at all. The price is more LLM calls and higher, less predictable latency.

#### 14

uk: Команда зібрала RAG на готовому ланцюжку чи query engine фреймворку (LangChain або LlamaIndex) з налаштуваннями за замовчуванням. Що варто перевірити насамперед?
en: A team built RAG on a framework's ready-made chain or query engine (LangChain or LlamaIndex) with default settings. What should they check first?

- [ ] uk: Чи фреймворк підтримує потрібну мову програмування
  en: Whether the framework supports the right programming language
- [x] uk: Який prompt, top-k і chunking він справді використовує
  en: Which prompt, top-k and chunking it actually uses
- [ ] uk: Чи можна перейти на інший фреймворк без жодних змін коду
  en: Whether you can switch frameworks with no code changes
- [ ] uk: Чи фреймворк сам оцінює faithfulness згенерованих відповідей
  en: Whether the framework itself evaluates the faithfulness of answers

why.uk: Фреймворк швидко дає робочий пайплайн, але приховує типові prompts, розмір чанків і top-k, які прямо впливають на якість. Тому варто залогувати фінальний prompt і явно задати ці параметри, а не покладатися на значення за замовчуванням.
why.en: A framework quickly gives you a working pipeline but hides the default prompts, chunk size and top-k, which directly affect quality. So log the final prompt and set these parameters explicitly instead of relying on the defaults.

#### 15

uk: Top-20 чанків не вміщаються в token budget контексту. Як найкраще скоротити список?
en: The top 20 chunks do not fit into the context token budget. What is the best way to cut the list?

- [ ] uk: Обрізати кожен чанк до перших N токенів, щоб лишити всі
  en: Trim every chunk to its first N tokens to keep them all
- [ ] uk: Прибрати system prompt, щоб звільнити місце для чанків
  en: Drop the system prompt to make room for the chunks
- [x] uk: Відкинути найменш релевантні чанки цілком
  en: Drop the least relevant chunks whole
- [ ] uk: Відкинути чанки з найстаріших за датою документів
  en: Drop the chunks from the oldest documents by date

why.uk: Ранг після retrieval і rerank — найкращий доступний сигнал корисності, тож зрізають хвіст списку. Обрізання кожного чанка рве речення й таблиці, а дата сама собою не означає меншої релевантності.
why.en: The rank after retrieval and reranking is the best available signal of usefulness, so the tail of the list is cut. Trimming every chunk breaks sentences and tables, and a date alone does not mean lower relevance.

### Quiz: advanced

#### 1

uk: У корпоративному RAG у відповідь користувачу потрапив фрагмент з документа, до якого він не має доступу. Де правильний фікс?
en: In an enterprise RAG, a passage from a document the user has no access to ended up in their answer. Where is the right fix?

- [x] uk: Фільтр прав у самому retrieval-запиті
  en: A permission filter inside the retrieval query
- [ ] uk: Інструкція в system prompt не цитувати документи з обмеженим доступом
  en: An instruction in the system prompt not to quote restricted documents
- [ ] uk: Пост-фільтр відповіді за ключовими словами з закритих документів
  en: A post-filter on the answer by keywords from restricted documents
- [ ] uk: Окрема модель-класифікатор, що вирішує, чи можна показати відповідь
  en: A separate classifier model that decides whether the answer can be shown

why.uk: Усе, що потрапило в контекст, модель може переказати, тому доступ контролюють до генерації, на рівні даних. Prompt-інструкції та пост-фільтри ймовірнісні й обходяться перефразуванням.
why.en: Anything in the context can be retold by the model, so access is controlled before generation, at the data level. Prompt instructions and post-filters are probabilistic and are bypassed by rephrasing.

#### 2

uk: RAG відповідає правильно, але p95 latency 9 секунд: embedding запиту 100 мс, hybrid search 150 мс, rerank 400 мс, а LLM генерує близько 900 токенів. Що дасть найбільший ефект?
en: RAG answers correctly, but p95 latency is 9 seconds: query embedding 100 ms, hybrid search 150 ms, rerank 400 ms, and the LLM generates about 900 tokens. What gives the biggest effect?

- [ ] uk: Замінити pgvector на окрему vector DB з меншою latency
  en: Replace pgvector with a dedicated, lower-latency vector DB
- [x] uk: Streaming і коротший output, бо час іде на генерацію
  en: Streaming and shorter output, since generation dominates
- [ ] uk: Прибрати reranker як найповільніший етап retrieval
  en: Remove the reranker as the slowest retrieval stage
- [ ] uk: Кешувати embeddings запитів у Redis, щоб не рахувати їх повторно
  en: Cache query embeddings in Redis so they are not recomputed

why.uk: Retrieval разом займає менше секунди, а решта — генерація сотень output-токенів. Streaming скорочує час до першого токена, а коротша відповідь — загальний час; оптимізація retrieval дасть частки секунди.
why.en: Retrieval takes under a second in total, and the rest is the generation of hundreds of output tokens. Streaming cuts the time to first token, and a shorter answer cuts the total; optimising retrieval saves fractions of a second.

#### 3

uk: Корпус — 40 сторінок політик компанії, які змінюються раз на квартал, а модель має context window 200K токенів. Що розумно зробити?
en: The corpus is 40 pages of company policies that change once a quarter, and the model has a 200K-token context window. What is sensible?

- [ ] uk: Обовʼязково будувати hybrid search з reranker для точності
  en: Always build hybrid search with a reranker for precision
- [ ] uk: Зробити fine-tuning моделі на цих 40 сторінках політик
  en: Fine-tune the model on these 40 pages of policies
- [ ] uk: Ділити на чанки по 100 токенів заради точності
  en: Split into 100-token chunks for precision
- [x] uk: Весь корпус у prompt з prompt caching
  en: The whole corpus in the prompt with prompt caching

why.uk: Невеликий корпус повністю вміщається в контекст, а prompt caching робить повторні запити дешевими й швидкими; Anthropic радить саме так для баз знань до ~200K токенів. Повний пайплайн retrieval тут додає складність і точки відмови без гарантованого виграшу.
why.en: A small corpus fits entirely in the context, and prompt caching makes repeated requests cheap and fast; Anthropic recommends exactly this for knowledge bases under ~200K tokens. A full retrieval pipeline adds complexity and failure points here with no guaranteed gain.

#### 4

uk: Модель посилається на джерело [3], але цього факту в документі 3 немає. Як системно з цим боротися?
en: The model cites source [3], but the fact is not in document 3. How do you tackle this systematically?

- [ ] uk: Попросити модель у prompt уважніше ставити посилання
  en: Ask the model in the prompt to be more careful with citations
- [ ] uk: Знизити `temperature` до 0, щоб посилання стали точнішими й стабільними
  en: Lower `temperature` to 0 so the citations become accurate and stable
- [x] uk: Перевіряти цитати програмно чи брати їх з Citations API
  en: Check citations in code or take them from the Citations API
- [ ] uk: Показувати користувачу відповідь без жодних посилань
  en: Show the user the answer without any citations at all

why.uk: Citations API повертає точні процитовані фрагменти з документів, а для власного формату можна перевіряти, що процитований текст справді є в джерелі. Faithfulness в eval показує, чи проблема зменшилася; прохання в prompt і `temperature` цього не гарантують.
why.en: The Citations API returns the exact cited passages from the documents, and for a custom format you can check that the cited text really exists in the source. Faithfulness in evals shows whether the problem shrank; prompt requests and `temperature` guarantee nothing.

#### 5

uk: RAG дав неправильну відповідь. Як визначити, чи винен retrieval, чи генерація?
en: RAG gave a wrong answer. How do you tell whether retrieval or generation is at fault?

- [ ] uk: Перезапустити запит з `temperature` 0 і подивитися, чи зміниться відповідь
  en: Rerun the request at `temperature` 0 and see whether the answer changes
- [x] uk: Перевірити, чи є відповідь у контексті: нема — retrieval, є — генерація
  en: Check if the context holds the answer: no is retrieval, yes is generation
- [ ] uk: Порівняти довжину відповіді з еталонною відповіддю в eval set
  en: Compare the answer's length with the reference answer in the eval set
- [ ] uk: Замінити LLM на більшу модель: якщо помилка лишилася, винен retrieval
  en: Swap in a larger LLM: if the error stays, retrieval is to blame

why.uk: Якщо потрібного факту немає серед переданих чанків (низький context recall), модель не могла відповісти правильно — це проблема retrieval чи chunking. Якщо факт є, а відповідь йому суперечить (низька faithfulness), винні prompt, збирання контексту чи модель. Тому RAG оцінюють окремими метриками для кожного етапу.
why.en: If the needed fact is not among the chunks passed in (low context recall), the model could not answer correctly: a retrieval or chunking problem. If the fact is there and the answer contradicts it (low faithfulness), the prompt, context assembly or the model is at fault. That is why RAG is evaluated with separate metrics per stage.

#### 6

uk: Після переходу на agentic RAG якість на багатокрокових питаннях зросла, але прості FAQ-питання стали втричі дорожчими й повільнішими. Що робити?
en: After moving to agentic RAG, quality on multi-step questions rose, but simple FAQ questions became three times as costly and slow. What do you do?

- [x] uk: Прості питання — у пайплайн, агенту — ліміт кроків
  en: Route simple questions to the pipeline; cap agent steps
- [ ] uk: Повернутися до фіксованого пайплайна для всіх типів запитів
  en: Return to the fixed pipeline for every type of request
- [ ] uk: Взяти більшу модель, щоб агент шукав рідше й швидше
  en: Use a larger model so the agent searches less often and faster
- [ ] uk: Прибрати reranker, щоб компенсувати додаткові виклики LLM
  en: Remove the reranker to offset the extra LLM calls

why.uk: Agentic RAG виправданий там, де потрібні кілька пошуків; для питання з відповіддю в одному чанку фіксований пайплайн дешевший і передбачуваніший. Router (класифікатор або дешева модель) і ліміт ітерацій поєднують переваги обох підходів.
why.en: Agentic RAG pays off where several searches are needed; for a question answered by one chunk, the fixed pipeline is cheaper and more predictable. A router (a classifier or a cheap model) and an iteration cap combine the strengths of both.

#### 7

uk: Сервіс обробляє 100 тис. запитів на день, і треба стежити за hallucinations у production. Який підхід розумний?
en: The service handles 100k requests a day, and you need to monitor hallucinations in production. Which approach is sensible?

- [ ] uk: Запускати LLM-judge на кожній відповіді перед показом користувачу
  en: Run an LLM judge on every answer before showing it to the user
- [x] uk: Дешеві перевірки на всіх, LLM-judge на вибірці, звірений з людьми
  en: Cheap checks on all, an LLM judge on a sample, checked by humans
- [ ] uk: Покладатися на кнопку «дизлайк» як єдиний сигнал якості
  en: Rely on the "dislike" button as the one and only quality signal
- [ ] uk: Раз на квартал вручну перечитувати кілька десятків відповідей
  en: Manually reread a few dozen answers once a quarter

why.uk: Детерміновані перевірки (валідність citations, відмова за порожнього контексту) дешеві й працюють на кожному запиті. LLM-judge на вибірці показує тренд faithfulness без подвоєння вартості й latency, а його узгодженість з людською розміткою треба перевіряти.
why.en: Deterministic checks (citation validity, refusal on empty context) are cheap and run on every request. An LLM judge on a sample shows the faithfulness trend without doubling cost and latency, and its agreement with human labels must be verified.

#### 8

uk: Faithfulness на eval set — 0,95, але експерти знаходять у відповідях застарілі ціни. Що найімовірніше?
en: Faithfulness on the eval set is 0.95, yet experts find outdated prices in the answers. What is most likely?

- [ ] uk: Оцінювач faithfulness зламаний і завищує всі оцінки
  en: The faithfulness evaluator is broken and inflates every score
- [ ] uk: Модель ігнорує контекст і бере ціни зі своїх знань
  en: The model ignores the context and uses prices it learned
- [x] uk: Модель точно переказує застарілі чанки з індексу
  en: The model faithfully retells stale chunks from the index
- [ ] uk: Eval set замалий, щоб faithfulness щось означала
  en: The eval set is too small for faithfulness to mean anything

why.uk: Faithfulness перевіряє лише відповідність контексту, а не істинність: якщо в індексі лишилися старі версії, відповідь буде «вірною» хибному джерелу. Потрібні correctness проти еталону і контроль свіжості індексу; а якби модель ігнорувала контекст, faithfulness була б низькою.
why.en: Faithfulness checks only agreement with the context, not truth: if old versions remain in the index, the answer is "faithful" to a wrong source. You need correctness against a reference and index freshness control; and if the model ignored the context, faithfulness would be low.

#### 9

uk: Щоб зекономити, команда кешує готові відповіді за embedding запиту. Що тут найнебезпечніше?
en: To save money, the team caches finished answers keyed by the query embedding. What is the biggest danger?

- [ ] uk: Кеш займе забагато памʼяті в Redis і сповільнить сервіс
  en: The cache uses too much Redis memory and slows the service
- [x] uk: Відповідь піде користувачу без прав або після зміни джерел
  en: Answers reach users without access or outlive source changes
- [ ] uk: Embedding запиту доведеться рахувати двічі на кожен запит
  en: The query embedding must be computed twice per request
- [ ] uk: Streaming перестане працювати для всіх закешованих відповідей
  en: Streaming no longer works for any of the cached answers

why.uk: Відповідь, згенерована з чанків, доступних одному користувачу, може потрапити до іншого без прав, а після оновлення документа кеш повертає стару версію. Ключ кешу має враховувати обсяг доступу і версію індексу, а сам кеш — інвалідовуватися під час переіндексації.
why.en: An answer generated from chunks one user can access may reach another user without access, and after a document update the cache returns the old version. The cache key must include the access scope and index version, and the cache must be invalidated on re-indexing.

#### 10

uk: Після мінорного оновлення RAG-фреймворку якість відповідей непомітно впала, бо змінився вбудований prompt. Яка практика запобігла б цьому?
en: After a minor upgrade of the RAG framework, answer quality quietly dropped because a built-in prompt changed. Which practice would have prevented it?

- [ ] uk: Оновлювати залежності не частіше ніж раз на рік
  en: Update dependencies at most once a year
- [ ] uk: Перейти на фреймворк, де prompts змінюються рідше
  en: Switch to a framework whose prompts change less
- [ ] uk: Читати changelog лише для мажорних релізів фреймворку
  en: Read the changelog only for major framework releases
- [x] uk: Фіксувати версії, мати свій prompt і eval у CI
  en: Pin versions, own the prompt, run evals in CI

why.uk: Власний явний prompt не залежить від типових значень бібліотеки, зафіксовані версії роблять оновлення свідомим, а eval set у CI ловить регресію до production. Рідкі оновлення чи читання changelog не захищають від непомітних змін поведінки.
why.en: An explicit prompt of your own does not depend on library defaults, pinned versions make upgrades deliberate, and an eval set in CI catches the regression before production. Rare upgrades or reading changelogs do not protect against quiet behaviour changes.

## Skill: graph-rag

uk: GraphRAG та knowledge graphs
en: GraphRAG and knowledge graphs
requires: rag-pipelines, structured-output

### Description

uk: Коли vector RAG не справляється: multi-hop питання, агрегації й глобальні питання про весь корпус, питання про звʼязки між сутностями. Витягування сутностей і звʼязків через LLM у property graph, entity resolution і дедуплікація, основи Neo4j і Cypher. Community detection і community summaries у Microsoft GraphRAG, local search проти global search, LightRAG як легша альтернатива, hybrid retrieval з графа й векторів. Ризики text-to-Cypher, вартість індексації, оновлення графа при зміні документів і порівняння з plain RAG на одному eval-наборі.
en: When vector RAG falls short: multi-hop questions, aggregations and global questions about the whole corpus, questions about relations between entities. Extracting entities and relations with an LLM into a property graph, entity resolution and deduplication, Neo4j and Cypher basics. Community detection and community summaries in Microsoft GraphRAG, local search versus global search, LightRAG as a lighter alternative, and hybrid retrieval from the graph and vectors. The risks of text-to-Cypher, the cost of indexing, keeping the graph updated as documents change, and comparing with plain RAG on the same eval set.

### Sources

- [From Local to Global: A Graph RAG Approach (arXiv)](https://arxiv.org/abs/2404.16130)
- [Microsoft GraphRAG](https://microsoft.github.io/graphrag/)
- [LightRAG](https://github.com/HKUDS/LightRAG)
- [Neo4j: Cypher manual](https://neo4j.com/docs/cypher-manual/current/introduction/)
- [Neo4j GraphRAG for Python](https://neo4j.com/docs/neo4j-graphrag-python/current/)

### Tasks

- uk: Запустити Neo4j у Docker, вручну створити граф з 20 сутностей (люди, компанії, проєкти) і написати Cypher-запити: сусіди вузла, шлях довжиною 2–3 між двома сутностями, агрегація за типом звʼязку.
  en: Run Neo4j in Docker, create a graph of 20 entities (people, companies, projects) by hand, and write Cypher queries: a node's neighbours, a path of length 2–3 between two entities, an aggregation by relation type.
- uk: Взяти 30 повʼязаних документів (наприклад, статті Wikipedia про 10 AI-компаній, їхніх засновників і продукти), витягнути сутності й звʼязки LLM у Pydantic-схему (`Person`, `Company`, `Product`; `FOUNDED`, `WORKS_AT`, `PRODUCES`…), завантажити в Neo4j через `MERGE` і записати precision на 5 документах: правильні трійки / витягнуті трійки. (Платний API, < $0.5.)
  en: Take 30 related documents (e.g., Wikipedia articles about 10 AI companies, their founders and products). Extract entities and relations with an LLM into a Pydantic schema (`Person`, `Company`, `Product`; `FOUNDED`, `WORKS_AT`, `PRODUCES`…), load them into Neo4j with `MERGE`, and record precision on 5 documents: correct triples / extracted triples. (Paid API, < $0.5.)
- uk: Додати entity resolution: обʼєднати варіанти назв однієї сутності («OpenAI», «OpenAI Inc.», «Open AI») через нормалізацію і схожість embeddings з порогом; показати кількість вузлів до й після та 5 помилкових злиттів, якщо вони є.
  en: Add entity resolution: merge name variants of one entity ("OpenAI", "OpenAI Inc.", "Open AI") with normalisation and embedding similarity above a threshold; show the node count before and after, and up to 5 wrong merges, if there are any.
- uk: Проіндексувати ті самі 30 документів через Microsoft GraphRAG (`graphrag init`, `graphrag index`, дешева модель, орієнтовно $1-3) і поставити 5 питань у режимах `local` і `global`; записати загальні tokens індексації з логів і таблицю питання | режим | відповідь правильна/часткова/хибна | відмінність одним рядком.
  en: Index the same 30 documents with Microsoft GraphRAG (`graphrag init`, `graphrag index`, a cheap model, roughly $1-3) and ask 5 questions in `local` and `global` mode. Record the total indexing tokens from the logs and a table: question | mode | answer correct/partial/wrong | one-line difference.
- uk: Проіндексувати ті самі 30 документів через LightRAG, поставити 10 питань із задачі 4 (5 × 2 режими) і додати до таблиці задачі 4 колонки LightRAG: час індексації, tokens/вартість індексації, відповідь правильна/часткова/хибна.
  en: Index the same 30 documents with LightRAG, ask the 10 questions from task 4 (5 × 2 modes), and add LightRAG columns to task 4's table: indexing time, indexing tokens/cost, answer correct/partial/wrong.
- uk: Реалізувати hybrid retrieval: vector search знаходить стартові чанки, з них беруться згадані сутності, а граф додає звʼязки до 2 hops; порівняти контекст і відповідь з plain vector RAG на 5 multi-hop питаннях.
  en: Implement hybrid retrieval: vector search finds seed chunks, the entities they mention are taken, and the graph adds relations up to 2 hops; compare the context and the answer with plain vector RAG on 5 multi-hop questions.

### Project

uk: GraphRAG над 200+ повʼязаними статтями англійської Вікіпедії про AI-компанії, їхніх засновників і продукти (30 статей із task 2, розширені через MediaWiki API або HF-датасет `wikimedia/wikipedia`), з Neo4j у Docker: (1) конвеєр витягує сутності й звʼязки за фіксованою схемою, робить entity resolution і інкрементально оновлює граф при зміні документа, не перебудовуючи все; (2) три режими retrieval через один інтерфейс: plain vector RAG, graph-based (local search і global search по summaries спільнот) і hybrid; (3) eval-набір з 60+ питань, по 20+ кожного типу (single-hop, multi-hop, global), і таблиця mode | тип питання | частка правильних за LLM-as-judge, де суддю відкалібровано на 30+ відповідях з ручною розміткою, а його згода з ними (і Cohen's kappa) записана; (4) таблиця mode | p50 latency | p95 latency, вартість індексації всього корпусу й оновлення одного документа ($ і токени) та висновок, для яких типів питань граф окупається. (Платний API, ~$2–5 з `claude-haiku-5-5` для витягування, summaries і відповідей та `claude-opus-5-5` для судді; з Opus усюди ~$20+.)
en: GraphRAG over 200+ related English Wikipedia articles about AI companies, their founders and products (task 2's 30 articles extended through the MediaWiki API or the `wikimedia/wikipedia` HF dataset), with Neo4j in Docker: (1) the pipeline extracts entities and relations with a fixed schema, does entity resolution and updates the graph incrementally when a document changes, without rebuilding everything; (2) three retrieval modes behind one interface: plain vector RAG, graph-based (local search and global search over community summaries) and hybrid; (3) an eval set of 60+ questions, 20+ of each type (single-hop, multi-hop, global), and a table mode | question type | share correct by LLM-as-judge, where the judge is calibrated on 30+ manually labelled answers and its agreement with them (and Cohen's kappa) is recorded; (4) a table mode | p50 latency | p95 latency, the cost of indexing the whole corpus and of updating one document ($ and tokens), and a conclusion on which question types make the graph pay off. (Paid API, ~$2–5 with `claude-haiku-5-5` for extraction, summaries and answers and `claude-opus-5-5` for the judge; ~$20+ with Opus everywhere.)

### Quiz: basic

#### 1

uk: Яке питання plain vector RAG найгірше обробляє?
en: Which question does plain vector RAG handle worst?

- [ ] uk: «Яка ціна тарифу Pro?» — відповідь є в одному абзаці документації
  en: "What is the price of the Pro plan?" — the answer sits in one paragraph of the docs
- [x] uk: «Які основні теми повторюються в усіх скаргах за рік?»
  en: "What main themes recur across all complaints of the year?"
- [ ] uk: «Як налаштувати SSO через Okta?» — є окрема сторінка з інструкцією
  en: "How do I set up SSO with Okta?" — there is a separate how-to page
- [ ] uk: «Що означає код помилки E1042?» — код згадано в одному документі
  en: "What does error code E1042 mean?" — the code appears in one document

why.uk: Глобальне питання потребує огляду всього корпусу, а top-k чанків дає лише кілька фрагментів. GraphRAG відповідає на такі питання через community summaries, а точкові питання добре закриває звичайний retrieval.
why.en: A global question needs an overview of the whole corpus, while top-k chunks give only a few fragments. GraphRAG answers such questions with community summaries, and pinpoint questions are covered well by ordinary retrieval.

#### 2

uk: Що таке multi-hop питання?
en: What is a multi-hop question?

- [ ] uk: Питання, яке користувач ставить у кілька повідомлень одного діалогу
  en: A question that a user asks over several messages of one conversation
- [ ] uk: Питання, на яке модель відповідає кількома мовами одночасно
  en: A question that the model answers in several languages at once
- [x] uk: Питання, де треба поєднати факти з кількох документів
  en: A question that needs facts chained from several documents
- [ ] uk: Питання, яке retrieval виконує кілька разів для більшої стабільності результату
  en: A question that retrieval runs several times for a more stable result

why.uk: Наприклад, «Хто керує компанією, яка купила постачальника X?»: один документ про угоду, інший про керівника. Звʼязки в графі дозволяють пройти цей ланцюжок, а схожість embeddings часто знаходить лише першу ланку.
why.en: For example, "Who runs the company that bought supplier X?": one document covers the deal, another the CEO. Graph relations let you walk this chain, while embedding similarity often finds only the first link.

#### 3

uk: Навіщо в GraphRAG entity resolution?
en: Why does GraphRAG need entity resolution?

- [x] uk: Щоб різні написання однієї сутності стали одним вузлом графа
  en: So that different spellings of one entity become one graph node
- [ ] uk: Щоб визначити, який тип сутності (людина чи компанія) має кожен вузол
  en: To decide which entity type (person or company) every node has
- [ ] uk: Щоб прибрати з графа сутності, які згадані лише в одному документі
  en: To remove entities mentioned in only one document from the graph
- [ ] uk: Щоб перекласти назви сутностей однією мовою перед індексацією
  en: To translate entity names into one language before indexing

why.uk: LLM витягує «IBM», «I.B.M.» і «International Business Machines» як різні сутності, і звʼязки розпадаються на кілька вузлів. Без злиття обхід графа й community detection дають неповні результати.
why.en: An LLM extracts "IBM", "I.B.M." and "International Business Machines" as different entities, and the relations split across several nodes. Without merging, graph traversal and community detection give incomplete results.

#### 4

uk: Чим global search відрізняється від local search у Microsoft GraphRAG?
en: How does global search differ from local search in Microsoft GraphRAG?

- [ ] uk: Global шукає по всіх індексах організації, local — лише по одному проєкту
  en: Global searches all of the organisation's indexes, local only one project
- [ ] uk: Global використовує зовнішній web search, local — лише власний корпус
  en: Global uses external web search, local only the own corpus
- [ ] uk: Global працює без LLM, а local викликає модель для кожного вузла
  en: Global works without an LLM, while local calls the model for every node
- [x] uk: Global іде через community summaries, local — від сутностей
  en: Global uses community summaries, local starts from entities

why.uk: Global search проходить map-reduce по звітах про спільноти й відповідає на питання про корпус загалом. Local search знаходить сутності з питання і збирає їхніх сусідів, звʼязки й повʼязані чанки.
why.en: Global search runs map-reduce over community reports and answers questions about the corpus as a whole. Local search finds the question's entities and gathers their neighbours, relations and linked chunks.

#### 5

uk: Що робить цей Cypher-запит: `MATCH (p:Person)-[:WORKS_AT]->(c:Company {name: 'Acme'}) RETURN p.name`?
en: What does this Cypher query do: `MATCH (p:Person)-[:WORKS_AT]->(c:Company {name: 'Acme'}) RETURN p.name`?

- [ ] uk: Створює звʼязок `WORKS_AT` між усіма людьми й компанією Acme
  en: Creates a `WORKS_AT` relation between every person and the Acme company
- [x] uk: Повертає імена людей, повʼязаних з Acme звʼязком `WORKS_AT`
  en: Returns the names of people linked to Acme by a `WORKS_AT` relation
- [ ] uk: Повертає всі компанії, в яких працює хоча б одна людина
  en: Returns every company where at least one person works
- [ ] uk: Видаляє людей, які працюють в Acme, і повертає їхні імена
  en: Deletes the people who work at Acme and returns their names

why.uk: `MATCH` шукає шаблон шляху у графі: вузол `Person`, спрямований звʼязок `WORKS_AT` і вузол `Company` з властивістю `name`. Створення робить `CREATE` чи `MERGE`, видалення — `DELETE`.
why.en: `MATCH` looks for a path pattern in the graph: a `Person` node, a directed `WORKS_AT` relation and a `Company` node with a `name` property. Creation is `CREATE` or `MERGE`, deletion is `DELETE`.

#### 6

uk: Чому індексація корпусу в Microsoft GraphRAG значно дорожча, ніж у plain vector RAG?
en: Why is indexing a corpus with Microsoft GraphRAG much more expensive than with plain vector RAG?

- [ ] uk: Граф зберігається в окремій платній базі, а вектори можна тримати в PostgreSQL
  en: The graph is stored in a separate paid database, while vectors can live in PostgreSQL
- [ ] uk: GraphRAG використовує embedding-моделі з більшою розмірністю векторів
  en: GraphRAG uses embedding models with a larger vector dimension
- [x] uk: LLM викликається на кожен чанк для витягування й ще раз для звітів про спільноти
  en: An LLM is called for every chunk to extract, and again for community reports
- [ ] uk: Кожен чанк індексується кілька разів з різним розміром вікна
  en: Every chunk is indexed several times with different window sizes

why.uk: Vector RAG рахує лише embeddings, а GraphRAG проганяє через LLM увесь корпус (витягування, gleanings, описи сутностей) і генерує summary для кожної спільноти. Тому вартість індексації треба оцінити на вибірці до запуску на всьому корпусі.
why.en: Vector RAG only computes embeddings, while GraphRAG runs the whole corpus through an LLM (extraction, gleanings, entity descriptions) and generates a summary for every community. So the indexing cost should be estimated on a sample before running on the whole corpus.

#### 7

uk: У property graph треба зберегти, з якого року людина працює в компанії. Де це природно зберігати?
en: In a property graph you need to store the year a person started working at a company. Where does this naturally go?

- [ ] uk: В окремому вузлі `Year`, повʼязаному і з людиною, і з компанією
  en: In a separate `Year` node linked to both the person and the company
- [ ] uk: У властивості вузла `Person`, бо рік стосується людини
  en: In a property of the `Person` node, since the year belongs to the person
- [x] uk: У властивості звʼязку `WORKS_AT` між людиною й компанією
  en: In a property of the `WORKS_AT` relation between person and company
- [ ] uk: У label звʼязку, наприклад `WORKS_AT_2021`
  en: In the relation label, for example `WORKS_AT_2021`

why.uk: У property graph звʼязки, як і вузли, мають властивості, тож факт про сам звʼязок (дата початку, роль) зберігається на ньому. Властивість на `Person` зламається, щойно людина працюватиме у двох компаніях, а рік у типі звʼязку робить запити незручними.
why.en: In a property graph relations, like nodes, have properties, so a fact about the relation itself (start date, role) lives on it. A property on `Person` breaks as soon as the person works at two companies, and a year in the relation type makes queries awkward.

#### 8

uk: Конвеєр витягування двічі обробив той самий документ і завантажив сутності через `CREATE (:Company {name: 'Acme'})`. Що буде в графі?
en: The extraction pipeline processed the same document twice and loaded entities with `CREATE (:Company {name: 'Acme'})`. What ends up in the graph?

- [x] uk: Два окремі вузли `Company` з назвою Acme
  en: Two separate `Company` nodes named Acme
- [ ] uk: Один вузол, бо Neo4j сам відкидає вузли з однаковими властивостями
  en: One node, because Neo4j drops nodes with identical properties by itself
- [ ] uk: Помилка, бо `name` автоматично стає унікальним ключем вузла
  en: An error, because `name` automatically becomes the node's unique key
- [ ] uk: Один вузол, у якого властивість `name` стане списком з двох значень
  en: One node whose `name` property becomes a list of two values

why.uk: `CREATE` завжди створює новий вузол, тож повторне завантаження дублює сутності. `MERGE` спершу шукає вузол за шаблоном і створює його лише за відсутності, а uniqueness constraint на `name` гарантує це на рівні бази.
why.en: `CREATE` always makes a new node, so a repeated load duplicates entities. `MERGE` first looks for a node matching the pattern and creates it only if none exists, and a uniqueness constraint on `name` enforces this at the database level.

#### 9

uk: Що поверне запит `MATCH (a:Person {name: 'Ann'})-[:KNOWS*1..2]-(b:Person) RETURN DISTINCT b.name`?
en: What does the query `MATCH (a:Person {name: 'Ann'})-[:KNOWS*1..2]-(b:Person) RETURN DISTINCT b.name` return?

- [ ] uk: Лише людей, з якими Ann повʼязана рівно двома звʼязками `KNOWS`
  en: Only people linked to Ann by exactly two `KNOWS` relations
- [ ] uk: Людей, яких знає Ann, але лише за вихідними звʼязками від Ann
  en: People Ann knows, but only via relations going out from Ann
- [ ] uk: Перші дві людини, яких знає Ann, у порядку створення звʼязків
  en: The first two people Ann knows, in the order the relations were created
- [x] uk: Людей, досяжних від Ann за 1 або 2 кроки `KNOWS` у будь-який бік
  en: People reachable from Ann in 1 or 2 `KNOWS` steps in either direction

why.uk: `*1..2` задає шлях змінної довжини від одного до двох звʼязків, а відсутність стрілки означає будь-який напрямок. `DISTINCT` прибирає повтори, коли до людини веде кілька шляхів.
why.en: `*1..2` sets a variable-length path of one to two relations, and the missing arrow means any direction. `DISTINCT` removes repeats when several paths lead to the same person.

#### 10

uk: Навіщо в prompt для витягування з LLM задавати фіксований список типів сутностей і звʼязків?
en: Why give the LLM a fixed list of entity and relation types in the extraction prompt?

- [ ] uk: Щоб модель працювала швидше, бо короткий список зменшує кількість output-токенів
  en: So the model runs faster, because a short list reduces the number of output tokens
- [x] uk: Інакше модель вигадує близькі типи (`WORKS_AT`, `EMPLOYED_BY`) і граф дробиться
  en: Otherwise it invents near-duplicate types (`WORKS_AT`, `EMPLOYED_BY`) and splits the graph
- [ ] uk: Бо Neo4j не дає створити тип звʼязку, якого немає в заздалегідь оголошеній схемі
  en: Because Neo4j refuses to create any relation type that is missing from a predeclared schema
- [ ] uk: Щоб модель не витягувала сутності, яких немає в тексті документа
  en: So the model does not extract entities that are absent from the document text

why.uk: Без схеми той самий факт отримує різні назви типів, і запит за одним типом пропускає решту. Neo4j схему типів не вимагає, а від галюцинацій сутностей список типів сам не захищає.
why.en: Without a schema the same fact gets different type names, and a query for one type misses the rest. Neo4j does not require a type schema, and a type list alone does not protect against hallucinated entities.

#### 11

uk: Що таке спільноти (communities) у Microsoft GraphRAG?
en: What are communities in Microsoft GraphRAG?

- [ ] uk: Групи документів з однаковим автором чи джерелом, задані в метаданих
  en: Groups of documents with the same author or source, set in metadata
- [ ] uk: Кластери чанків, близьких за embeddings, знайдені через k-means
  en: Clusters of chunks with close embeddings, found with k-means
- [x] uk: Групи щільно повʼязаних сутностей, знайдені алгоритмом Leiden
  en: Groups of densely linked entities, found by Leiden on the graph
- [ ] uk: Групи користувачів, які ставлять схожі питання до системи
  en: Groups of users who ask the system similar questions

why.uk: GraphRAG запускає ієрархічний Leiden на графі сутностей і отримує вкладені рівні спільнот. Для кожної LLM пише community report, і саме їх використовує global search.
why.en: GraphRAG runs hierarchical Leiden on the entity graph and gets nested levels of communities. An LLM writes a community report for each one, and these reports are what global search uses.

#### 12

uk: Питання: «Скільки постачальників компанії Acme зареєстровано в Німеччині?» Чому граф тут кращий за vector RAG?
en: Question: "How many of Acme's suppliers are registered in Germany?" Why does a graph beat vector RAG here?

- [ ] uk: Vector RAG не вміє шукати назви країн, бо вони погано кодуються в embeddings
  en: Vector RAG cannot search for country names because they embed poorly
- [ ] uk: Граф зберігає документи повністю, а vector RAG — лише короткі уривки
  en: The graph stores whole documents, while vector RAG keeps only short excerpts
- [ ] uk: LLM краще рахує, коли факти подано у вигляді трійок, а не тексту
  en: An LLM counts better when facts are given as triples rather than text
- [x] uk: Запит до графа рахує всі звʼязки, а top-k чанків може містити лише частину
  en: A graph query counts every relation, while top-k chunks may hold only some

why.uk: Агрегація потребує повного набору фактів: Cypher-запит з `count()` проходить усі звʼязки `SUPPLIES`, а vector RAG дає моделі лише кілька найсхожіших чанків. Відповідь тоді залежить від того, що випадково потрапило в top-k.
why.en: An aggregation needs the full set of facts: a Cypher query with `count()` walks every `SUPPLIES` relation, while vector RAG gives the model only a few most similar chunks. The answer then depends on what happened to land in the top-k.

#### 13

uk: Чим LightRAG насамперед відрізняється від Microsoft GraphRAG?
en: What mainly sets LightRAG apart from Microsoft GraphRAG?

- [x] uk: Не будує community reports і легше додає нові документи
  en: It builds no community reports and adds new documents more easily
- [ ] uk: Не використовує LLM для витягування, лише правила й NER-моделі
  en: It uses no LLM for extraction, only rules and NER models
- [ ] uk: Зберігає граф лише в Neo4j, тоді як GraphRAG — у файлах Parquet
  en: It stores the graph only in Neo4j, while GraphRAG uses Parquet files
- [ ] uk: Підтримує лише local search, без питань про весь корпус
  en: It supports only local search, with no questions about the whole corpus

why.uk: LightRAG теж витягує сутності й звʼязки через LLM, але замість спільнот і їхніх звітів поєднує пошук за сутностями й за звʼязками/темами (режими `local`, `global`, `hybrid`, `mix`). Без перерахунку спільнот нові документи просто додаються до графа.
why.en: LightRAG also extracts entities and relations with an LLM, but instead of communities and their reports it combines retrieval by entities and by relations/themes (modes `local`, `global`, `hybrid`, `mix`). With no communities to recompute, new documents are simply merged into the graph.

#### 14

uk: Як працює `VectorCypherRetriever` з бібліотеки `neo4j-graphrag`?
en: How does `VectorCypherRetriever` from the `neo4j-graphrag` library work?

- [ ] uk: LLM перетворює питання на Cypher, а вектори не використовуються зовсім
  en: An LLM turns the question into Cypher, and vectors are not used at all
- [ ] uk: Виконує Cypher-запит, а потім сортує результати за embeddings питання
  en: It runs a Cypher query, then sorts the results by the question's embedding
- [x] uk: Vector index знаходить вузли, а Cypher-запит розширює їх по графу
  en: Vector search finds nodes, then Cypher expands them in the graph
- [ ] uk: Зберігає embeddings у властивостях звʼязків замість вузлів
  en: It stores embeddings in relation properties instead of nodes

why.uk: Retriever спершу робить vector search по vector index у Neo4j, а потім для кожного знайденого вузла виконує ваш `retrieval_query`, який додає сусідні сутності й звʼязки. Text-to-Cypher робить інший клас, `Text2CypherRetriever`.
why.en: The retriever first runs vector search on a Neo4j vector index, then for each found node runs your `retrieval_query`, which adds neighbouring entities and relations. Text-to-Cypher is a different class, `Text2CypherRetriever`.

#### 15

uk: Навіщо кожній сутності й звʼязку в графі зберігати посилання на чанки, з яких їх витягнуто?
en: Why should every entity and relation in the graph keep links to the chunks it was extracted from?

- [ ] uk: Щоб Neo4j міг швидше знаходити вузли за текстом документа
  en: So Neo4j can find nodes faster by the document text
- [x] uk: Щоб цитувати джерело й прибирати факти при зміні документа
  en: To cite the source and remove facts when a document changes
- [ ] uk: Щоб entity resolution працював без порівняння embeddings
  en: So entity resolution works without comparing embeddings
- [ ] uk: Щоб зменшити кількість вузлів, обʼєднавши сутність із чанком
  en: To reduce the node count by merging the entity with its chunk

why.uk: Provenance дає змогу показати користувачу оригінальний текст як підтвердження і знайти всі факти документа, коли його змінили чи видалили. Без нього граф лише накопичує твердження, які неможливо перевірити.
why.en: Provenance lets you show the user the original text as evidence and find all facts of a document when it is changed or deleted. Without it the graph only piles up claims that cannot be checked.

### Quiz: advanced

#### 1

uk: Команда хоче GraphRAG для бази знань підтримки, де 90% питань — «як зробити X» з відповіддю в одній статті. Що варто зробити спершу?
en: A team wants GraphRAG for a support knowledge base where 90% of questions are "how do I do X" with the answer in one article. What should come first?

- [x] uk: Eval за типами питань: де саме помиляється plain RAG
  en: An eval by question type: where exactly plain RAG fails
- [ ] uk: Одразу проіндексувати всю базу через GraphRAG, бо граф кращий за вектори
  en: Index the whole base with GraphRAG right away, because a graph beats vectors
- [ ] uk: Замінити vector store на Neo4j і перенести туди всі embeddings
  en: Replace the vector store with Neo4j and move all embeddings there
- [ ] uk: Перейти на text-to-Cypher, щоб модель сама будувала запити до графа
  en: Switch to text-to-Cypher so the model builds the graph queries itself

why.uk: Точкові питання добре закриває hybrid search з reranking, а граф додає вартість індексації й підтримки. Граф виправданий, коли eval показує провали саме на multi-hop чи глобальних питаннях.
why.en: Pinpoint questions are covered well by hybrid search with reranking, and a graph adds indexing and maintenance cost. A graph is justified when the eval shows failures specifically on multi-hop or global questions.

#### 2

uk: Документи оновлюються щодня, а повна переіндексація в Microsoft GraphRAG займає 6 годин і коштує $400. Як підтримувати граф актуальним?
en: Documents change daily, while a full re-index in Microsoft GraphRAG takes 6 hours and costs $400. How do you keep the graph current?

- [ ] uk: Перебудовувати граф раз на місяць і показувати користувачам дату оновлення
  en: Rebuild the graph once a month and show users the update date
- [ ] uk: Перестати оновлювати граф і відповідати на нові питання лише через vector RAG
  en: Stop updating the graph and answer new questions only with vector RAG
- [ ] uk: Щодня перебудовувати граф повністю, але на дешевшій моделі
  en: Rebuild the graph fully every day, but on a cheaper model
- [x] uk: Обробляти лише змінені документи й зачеплені спільноти
  en: Process only changed documents and the affected communities

why.uk: Витягування з незмінених документів не треба повторювати: зміни мапляться на сутності, звʼязки від видалених текстів прибираються, а summaries перераховуються лише для зачеплених спільнот. Дешевша модель на витягуванні часто помітно погіршує якість графа.
why.en: Extraction from unchanged documents does not need repeating: changes map onto entities, relations from removed text are dropped, and summaries are recomputed only for affected communities. A cheaper model for extraction often noticeably degrades the graph.

#### 3

uk: Агент генерує Cypher з питання користувача й виконує його в Neo4j, де є дані всіх клієнтів. Що найважливіше зробити?
en: An agent generates Cypher from the user's question and runs it in Neo4j, which holds every customer's data. What matters most?

- [ ] uk: Додати в prompt приклади Cypher, щоб модель рідше помилялася в синтаксисі
  en: Add Cypher examples to the prompt so the model makes fewer syntax errors
- [x] uk: Read-only доступ, фільтр за клієнтом на сервері й таймаути
  en: Read-only access, a server-side customer filter and timeouts
- [ ] uk: Логувати згенеровані запити, щоб потім знайти небезпечні
  en: Log the generated queries so dangerous ones can be found later
- [ ] uk: Перевіряти відповідь моделі на наявність слів `DELETE` і `DETACH`
  en: Check the model's answer for the words `DELETE` and `DETACH`

why.uk: Text-to-Cypher має ті самі ризики, що й text-to-SQL: запис, витік чужих даних і важкі обходи графа. Права в базі, фільтр за клієнтом, заданий сервером, і таймаути працюють незалежно від моделі; пошук слів легко обійти.
why.en: Text-to-Cypher has the same risks as text-to-SQL: writes, leaking others' data and expensive traversals. Database permissions, a server-set customer filter and timeouts work regardless of the model; keyword checks are easy to bypass.

#### 4

uk: Hybrid retrieval (вектори + 2 hops по графу) підвищив якість на multi-hop питаннях, але на single-hop якість впала, а контекст виріс утричі. Що робити?
en: Hybrid retrieval (vectors + 2 graph hops) improved multi-hop quality, but single-hop quality dropped and the context tripled. What should you do?

- [ ] uk: Залишити hybrid для всіх питань, бо multi-hop важливіші
  en: Keep hybrid for all questions, because multi-hop matters more
- [ ] uk: Повернутися до plain RAG і прибрати граф з системи повністю
  en: Go back to plain RAG and remove the graph from the system entirely
- [x] uk: Маршрутизувати за типом питання й обмежувати розширення по графу
  en: Route by question type and limit the graph expansion
- [ ] uk: Збільшити кількість hops до 3, щоб контекст став повнішим
  en: Increase the hops to 3 so the context becomes more complete

why.uk: Розширення по графу додає шум у прості питання. Router (класифікатор чи LLM) вмикає граф лише там, де він допомагає, а ранжування сусідів і ліміт на кількість фактів тримають контекст компактним.
why.en: Graph expansion adds noise to simple questions. A router (a classifier or an LLM) enables the graph only where it helps, and ranking neighbours with a cap on the number of facts keeps the context compact.

#### 5

uk: Global search у Microsoft GraphRAG на вузьке питання про один контракт дає розмиту відповідь, працює довго й дорого. Що зробити?
en: Global search in Microsoft GraphRAG gives a vague answer to a narrow question about one contract, and it is slow and expensive. What should you do?

- [ ] uk: Перейти на нижчий рівень спільнот, щоб global search бачив більше деталей
  en: Switch to a lower community level so global search sees more detail
- [ ] uk: Збільшити context window моделі, щоб усі звіти вмістилися в один виклик
  en: Increase the model's context window so all reports fit into one call
- [x] uk: Конкретні питання слати в local search, а global лишити для тем
  en: Send specific questions to local search, keep global for themes
- [ ] uk: Перебудувати індекс з дрібнішими чанками, щоб звіти стали точнішими
  en: Rebuild the index with smaller chunks so the reports become more precise

why.uk: Global search робить map-reduce по community reports усього рівня, тож для точкового факту він дорогий і узагальнює. Нижчий рівень спільнот лише збільшує кількість звітів і вартість, а local search іде від сутностей і їхніх чанків.
why.en: Global search runs map-reduce over the community reports of a whole level, so for a pinpoint fact it is costly and generalises. A lower community level only adds more reports and cost, while local search starts from entities and their chunks.

#### 6

uk: Після entity resolution з низьким порогом схожості вузол «Mercury» поєднав планету, компанію й музиканта, і multi-hop відповіді стали абсурдними. Як побудувати resolution надійніше?
en: After entity resolution with a low similarity threshold, the node "Mercury" merged the planet, a company and a musician, and multi-hop answers became absurd. How do you make resolution more reliable?

- [ ] uk: Підняти поріг до 0,99, щоб обʼєднувалися лише майже ідентичні назви
  en: Raise the threshold to 0.99 so only near-identical names get merged
- [x] uk: Зливати в межах типу з урахуванням контексту й перевіряти хаби
  en: Merge only within a type, using context, and review merges of hub nodes
- [ ] uk: Відмовитися від entity resolution, бо дублікати менш шкідливі за злиття
  en: Drop entity resolution, because duplicates are less harmful than merges
- [ ] uk: Обʼєднувати лише сутності, що згадані в одному й тому самому документі
  en: Merge only entities mentioned in one and the same document

why.uk: Однакова назва не означає однакову сутність, тож блокування за типом, порівняння описів і сусідів та ручна перевірка злиттів, що створюють вузли з великою кількістю звʼязків, ловлять помилки. Поріг 0,99 повертає дублікати «OpenAI» / «OpenAI Inc.», а злиття лише в межах документа пропускає головну користь.
why.en: The same name does not mean the same entity, so blocking by type, comparing descriptions and neighbours, and reviewing merges that create high-degree nodes catch the errors. A 0.99 threshold brings back duplicates like "OpenAI" / "OpenAI Inc.", and merging only within one document misses the main benefit.

#### 7

uk: Ручна перевірка показала, що з чанків по 1200 токенів LLM витягує лише близько половини звʼязків. Який підхід і яка його ціна?
en: A manual check showed that from 1200-token chunks the LLM extracts only about half of the relations. Which approach, and what does it cost?

- [ ] uk: Збільшити чанки, щоб модель бачила більше контексту й знаходила більше звʼязків
  en: Make chunks larger so the model sees more context and finds more relations
- [ ] uk: Підняти temperature, щоб модель активніше пропонувала нові звʼязки
  en: Raise the temperature so the model proposes new relations more eagerly
- [ ] uk: Додати звʼязки між усіма сутностями одного чанка як `RELATED_TO`
  en: Add `RELATED_TO` relations between all entities of one chunk
- [x] uk: Менші чанки або gleanings: більше звʼязків, але більше викликів LLM
  en: Smaller chunks or gleanings: more relations, but more LLM calls

why.uk: На довгому вході модель пропускає частину фактів, тож менші чанки чи повторні проходи «що ще пропущено» (`max_gleanings` у GraphRAG) підвищують recall витягування. Обидва варіанти множать кількість викликів, тому ефект варто міряти на розміченій вибірці.
why.en: On long inputs the model misses some facts, so smaller chunks or repeated "what did you miss" passes (`max_gleanings` in GraphRAG) raise extraction recall. Both multiply the number of calls, so the effect should be measured on a labelled sample.

#### 8

uk: Text2Cypher часто генерує запити з типами звʼязків, яких немає в графі, або з неправильним напрямком стрілки, і повертає порожній результат. Що допоможе найбільше?
en: Text2Cypher often generates queries with relation types that do not exist in the graph or with the wrong arrow direction, and returns an empty result. What helps most?

- [x] uk: Реальна схема в prompt, валідація запиту й шаблони для частих питань
  en: Real schema in the prompt, query validation, templates for common questions
- [ ] uk: Перейти на більшу модель і прибрати схему з prompt, щоб звільнити контекст
  en: Switch to a larger model and drop the schema from the prompt to free up context
- [ ] uk: Замінити всі звʼязки на ненапрямлені, щоб напрямок ніколи не мав значення
  en: Make all relations undirected so that direction never matters
- [ ] uk: Повторювати той самий запит до моделі, доки результат не стане непорожнім
  en: Retry the same model request until the result is non-empty

why.uk: Модель вигадує типи, коли не бачить схеми, тож схема з напрямками в prompt, перевірка запиту (наприклад, `EXPLAIN` і звірка зі схемою) з повтором за помилкою та параметризовані шаблони для частих намірів прибирають більшість збоїв. Neo4j зберігає всі звʼязки напрямленими, і непорожній результат ще не означає правильний.
why.en: The model invents types when it cannot see the schema, so the schema with directions in the prompt, query validation (for example `EXPLAIN` plus a schema check) with a retry on error, and parameterised templates for common intents remove most failures. Neo4j stores every relation as directed, and a non-empty result is not necessarily a correct one.

#### 9

uk: Документ відкликали з корпусу, але відповіді досі містять факти з нього, бо його сутності й звʼязки лишилися в графі. Як це правильно влаштувати?
en: A document was withdrawn from the corpus, but answers still contain facts from it, because its entities and relations stayed in the graph. How should this be designed?

- [ ] uk: Видаляти всі сутності, які згадані в цьому документі, разом з їхніми звʼязками
  en: Delete every entity mentioned in this document together with its relations
- [ ] uk: Лишити граф як є, а документ лише прибрати з vector index
  en: Leave the graph as is and only remove the document from the vector index
- [x] uk: Видаляти факти, у яких не лишилося джерел, і оновлювати зачеплені описи
  en: Delete facts left without sources and refresh the affected descriptions
- [ ] uk: Позначати сутності документа як застарілі й показувати їх з приміткою
  en: Mark the document's entities as stale and show them with a note

why.uk: Сутність чи звʼязок можуть підтверджуватися кількома документами, тож видаляти треба лише ті, в яких після відкликання не лишилося жодного джерела. Решті треба перерахувати описи й community summaries, бо в них досі вшито текст відкликаного документа.
why.en: An entity or relation may be backed by several documents, so only those left with no source after the withdrawal should be deleted. The rest need their descriptions and community summaries recomputed, because the withdrawn document's text is still baked into them.

#### 10

uk: Як оцінити відповіді на глобальні питання («Які головні ризики згадуються в усіх звітах?»), де немає одної правильної відповіді?
en: How do you evaluate answers to global questions ("What are the main risks mentioned across all reports?") that have no single correct answer?

- [ ] uk: Рахувати recall@10 по чанках, які retrieval повернув для питання
  en: Compute recall@10 over the chunks retrieval returned for the question
- [ ] uk: Порівнювати відповідь з еталоном через exact match після нормалізації
  en: Compare the answer with a reference via exact match after normalising
- [ ] uk: Обирати режим, чия відповідь довша, бо вона охоплює більше тем
  en: Pick the mode whose answer is longer, since it covers more topics
- [x] uk: Попарний LLM-суддя за повнотою й різноманітністю, звірений з людьми
  en: Pairwise LLM judge on comprehensiveness and diversity, human-checked

why.uk: У статті про GraphRAG відповіді порівнювали попарно за comprehensiveness, diversity і empowerment, бо еталона для таких питань немає. Суддю треба калібрувати на ручній розмітці й перемішувати порядок відповідей, бо LLM-судді мають position bias і схильні до довших відповідей.
why.en: The GraphRAG paper compared answers pairwise on comprehensiveness, diversity and empowerment, since such questions have no reference answer. The judge must be calibrated on human labels and the answer order shuffled, because LLM judges have position bias and favour longer answers.

## Skill: search-relevance

uk: Пошукові рушії та релевантність (OpenSearch / Elasticsearch)
en: Search engines and relevance (OpenSearch / Elasticsearch)
requires: vector-search

### Description

uk: Inverted index і analyzers (tokenizers, token filters, мовні analyzers, synonyms), BM25 і його параметри `k1` та `b`, mappings і типи полів (`text` проти `keyword`, multi-fields). Bool queries (`must`, `should`, `filter`, `must_not`), boosting і `function_score`, різниця між filter context і query context. Поля `knn_vector` / `dense_vector` і k-NN пошук, hybrid search з нормалізацією scores, RRF і search pipelines в OpenSearch. Aliases і reindex без простою, оцінювання релевантності через judgment lists, nDCG і Ranking Evaluation API, основи learning to rank через OpenSearch LTR plugin.
en: The inverted index and analyzers (tokenizers, token filters, language analyzers, synonyms), BM25 and its `k1` and `b` parameters, mappings and field types (`text` versus `keyword`, multi-fields). Bool queries (`must`, `should`, `filter`, `must_not`), boosting and `function_score`, and the difference between filter context and query context. `knn_vector` / `dense_vector` fields and k-NN search, hybrid search with score normalization, RRF and search pipelines in OpenSearch. Aliases and zero-downtime reindexing, relevance evaluation with judgment lists, nDCG and the Ranking Evaluation API, and the basics of learning to rank with the OpenSearch LTR plugin.

### Sources

- [OpenSearch: Text analysis](https://docs.opensearch.org/latest/analyzers/)
- [OpenSearch: Hybrid search](https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/index/)
- [OpenSearch: Learning to Rank](https://docs.opensearch.org/latest/search-plugins/ltr/index/)
- [Elasticsearch: Query DSL, query and filter context](https://www.elastic.co/docs/explore-analyze/query-filter/languages/querydsl)
- [Elasticsearch: Ranking evaluation API](https://www.elastic.co/docs/api/elasticsearch/operation/operation-rank-eval)
- [Elasticsearch: Aliases](https://www.elastic.co/docs/manage-data/data-store/aliases)

### Tasks

- uk: Запустити OpenSearch 2.x/3.x у Docker як single-node (`discovery.type=single-node`, `DISABLE_SECURITY_PLUGIN=true` або `OPENSEARCH_INITIAL_ADMIN_PASSWORD`, ~2 GB RAM для Docker). Через `_analyze` пропустити 10 фраз (з великими літерами, діакритикою на кшталт "Café", множиною й апострофами) через `standard`, `english` і власний analyzer (`lowercase`, `asciifolding`, `stemmer`). Записати таблицю: фраза | токени `standard` | токени `english` | токени custom | що змінилося.
  en: Run OpenSearch 2.x/3.x in Docker as a single node (`discovery.type=single-node`, `DISABLE_SECURITY_PLUGIN=true` or `OPENSEARCH_INITIAL_ADMIN_PASSWORD`, about 2 GB RAM for Docker). Use `_analyze` to run 10 phrases (with capitals, diacritics such as "Café", plurals and apostrophes) through `standard`, `english` and a custom analyzer (`lowercase`, `asciifolding`, `stemmer`). Record a table: phrase | `standard` tokens | `english` tokens | custom tokens | what changed.
- uk: Завантажити як каталог ~2 000 товарів з Amazon Shopping Queries (ESCI, англійська частина) і створити для нього mapping: `title` як `text` з multi-field `title.keyword`, `brand` як `keyword` (з `product_brand`), `price` як `float` (синтетична ціна); показати, чому `term`-запит по `title` не знаходить товар, а по `title.keyword` знаходить.
  en: Load about 2,000 products from Amazon Shopping Queries (ESCI, English part) as the catalogue and create its mapping: `title` as `text` with a `title.keyword` multi-field, `brand` as `keyword` (from `product_brand`), `price` as `float` (a synthetic price); show why a `term` query on `title` misses the product while one on `title.keyword` finds it.
- uk: До індексу каталогу з попереднього завдання додати search-time analyzer із `synonym_graph` на 20 inline-синонімів. Записати таблицю для 5 запитів: запит | top-5 id без синонімів | top-5 id із синонімами | нові документи.
  en: Add a search-time analyzer with an inline `synonym_graph` of 20 synonyms to the catalogue index from the previous task. Record a table for 5 queries: query | top-5 ids without synonyms | top-5 ids with synonyms | new documents.
- uk: Перевести синоніми у файл (`synonyms_path`, файл змонтовано через Docker volume у config-теку OpenSearch) з `updateable: true` у search analyzer. Додати новий синонім у файл і викликати `POST /_plugins/_refresh_search_analyzers/<index>` (в Elasticsearch це `_reload_search_analyzers`). Показати, що запит із новим синонімом знаходить документ без reindex і без закриття індексу.
  en: Move the synonyms to a file (`synonyms_path`, mounted into the OpenSearch config folder through a Docker volume) with `updateable: true` on the search analyzer. Add a new synonym to the file and call `POST /_plugins/_refresh_search_analyzers/<index>` (in Elasticsearch it is `_reload_search_analyzers`). Show that a query using the new synonym finds the document without a reindex and without closing the index.
- uk: Додати до mapping каталогу поле `in_stock` (`boolean`, синтетичні значення). Написати bool query з `must` (`match` по `title`), `filter` (`range` по `price` і `term` по `in_stock`) і `should` з boost для одного `brand`. Через `explain: true` показати, що `filter` не додає до `_score`, а `must` і `should` додають, і записати внесок кожної частини для top-3 документів.
  en: Add an `in_stock` (`boolean`, synthetic values) field to the catalogue mapping. Write a bool query with `must` (`match` on `title`), `filter` (`range` on `price` and `term` on `in_stock`) and `should` with a boost for one `brand`. Use `explain: true` to show that `filter` adds nothing to `_score` while `must` and `should` do, and record each part's contribution for the top-3 documents.
- uk: Взяти товари ESCI, проіндексовані в Task 2. Порахувати embeddings `title + description` локально через `sentence-transformers/all-MiniLM-L6-v2` (384 виміри, CPU) і записати їх у поле `knn_vector`. Налаштувати search pipeline з `normalization-processor` (`min_max`, `arithmetic_mean` з вагами, наприклад 0.3/0.7) і `hybrid` query. На 20 запитах із розміченими релевантними товарами записати таблицю: запит | precision@5 BM25 | k-NN | hybrid, і середнє по кожному методу.
  en: Use the ESCI products indexed in Task 2. Compute embeddings of `title + description` locally with `sentence-transformers/all-MiniLM-L6-v2` (384 dims, CPU) and store them in a `knn_vector` field. Configure a search pipeline with `normalization-processor` (`min_max`, `arithmetic_mean` with weights, e.g. 0.3/0.7) and a `hybrid` query. On 20 queries with labelled relevant products, record a table: query | precision@5 BM25 | k-NN | hybrid, plus the mean per method.
- uk: Створити індекс `products_v2` зі зміненим mapping, зробити `_reindex` з `products_v1` і атомарно перемкнути alias `products` одним запитом `_aliases` з `remove` і `add`. Під час reindex і перемикання скрипт запитує alias кожні 50 ms. Вивести кількість запитів, помилок і порожніх відповідей; помилок і порожніх відповідей має бути 0.
  en: Create a `products_v2` index with a changed mapping, `_reindex` from `products_v1` and switch the `products` alias atomically with one `_aliases` request containing `remove` and `add`. During the reindex and the switch, a script queries the alias every 50 ms. Print the number of requests, errors and empty responses; errors and empty responses must be 0.

### Project

uk: Сервіс пошуку товарів на OpenSearch (Docker, single node) над каталогом Amazon ESCI (англійська частина) із task 2: (1) mapping з власними analyzers і synonyms, а зміни синонімів застосовуються без простою; (2) hybrid search BM25 + k-NN (embeddings `all-MiniLM-L6-v2` із task 6) через search pipeline з нормалізацією та вагами, підібраними на judgment list, плюс filters за `price`, `in_stock` і `brand`, що не впливають на score; (3) judgment list з 50+ запитів ESCI з оцінками 0–3 із міток ESCI (Exact 3, Substitute 2, Complement 1, Irrelevant 0), усі оцінені товари яких є в індексі, і скрипт, що рахує nDCG@10 (власною реалізацією або через Ranking Evaluation API) до й після кожної зміни, з таблицею в README change | nDCG@10 | delta; (4) зміна mapping розгортається через новий індекс і атомарне перемикання alias, а скрипт, що опитує alias кожні 50 ms під час reindex і перемикання, звітує 0 помилок і 0 порожніх відповідей.
en: A product search service on OpenSearch (Docker, single node) over the Amazon ESCI catalogue (English part) from task 2: (1) a mapping with custom analyzers and synonyms, where synonym changes are applied without downtime; (2) hybrid BM25 + k-NN search (`all-MiniLM-L6-v2` embeddings from task 6) through a search pipeline with normalization and weights tuned on the judgment list, plus `price`, `in_stock` and `brand` filters that do not affect the score; (3) a judgment list of 50+ ESCI queries with grades 0–3 taken from the ESCI labels (Exact 3, Substitute 2, Complement 1, Irrelevant 0), with all their judged products in the index, and a script that computes nDCG@10 (own implementation or the Ranking Evaluation API) before and after every change, with a README table change | nDCG@10 | delta; (4) a mapping change is rolled out through a new index and an atomic alias switch, and a script that queries the alias every 50 ms during the reindex and the switch reports 0 errors and 0 empty responses.

### Quiz: basic

#### 1

uk: Що зберігає inverted index?
en: What does an inverted index store?

- [ ] uk: Для кожного документа — відсортований список усіх його слів
  en: For every document, a sorted list of all its words
- [x] uk: Для кожного терма — список документів, де він трапляється
  en: For every term, the list of documents where it occurs
- [ ] uk: Для кожного документа — його embedding для швидкого пошуку
  en: For every document, its embedding for fast search
- [ ] uk: Для кожного запиту — кешований результат минулого пошуку
  en: For every query, a cached result of a previous search

why.uk: Inverted index відображає терм у posting list документів (з частотами й позиціями), тож пошук за словом не переглядає всі документи. Embeddings зберігаються в окремих структурах для k-NN, наприклад HNSW.
why.en: An inverted index maps a term to a posting list of documents (with frequencies and positions), so a word search does not scan every document. Embeddings live in separate k-NN structures such as HNSW.

#### 2

uk: Чим поле `text` відрізняється від `keyword`?
en: How does a `text` field differ from a `keyword` field?

- [ ] uk: `text` зберігає до 256 символів, а `keyword` — довільну довжину
  en: `text` stores up to 256 characters, while `keyword` stores any length
- [ ] uk: `keyword` підтримує повнотекстовий пошук, а `text` — лише точний збіг
  en: `keyword` supports full-text search, while `text` supports only exact matches
- [ ] uk: Обидва однакові, різниця лише в тому, як поле показується в Dashboards
  en: Both are the same; the only difference is how the field shows in Dashboards
- [x] uk: `text` розбивається analyzer на терми, `keyword` — ні
  en: `text` is split into terms by an analyzer, `keyword` is not

why.uk: `text` потрібен для повнотекстового пошуку, а `keyword` — для точних фільтрів, сортування й агрегацій. Тому часто роблять multi-field: `title` як `text` і `title.keyword` як `keyword`.
why.en: `text` serves full-text search, while `keyword` serves exact filters, sorting and aggregations. That is why a multi-field is common: `title` as `text` and `title.keyword` as `keyword`.

#### 3

uk: Чим умова в `filter` bool query відрізняється від умови в `must`?
en: How does a clause in a bool query's `filter` differ from one in `must`?

- [x] uk: `filter` не впливає на score і може кешуватися
  en: `filter` does not affect the score and can be cached
- [ ] uk: `filter` застосовується після пошуку до вже повернутих результатів
  en: `filter` is applied after the search to the results already returned
- [ ] uk: `filter` працює лише з числовими полями та датами
  en: `filter` works only with numeric and date fields
- [ ] uk: `filter` повертає документи, які не відповідають умові
  en: `filter` returns the documents that do not match the clause

why.uk: Обидва обмежують набір документів, але `must` у query context ще й додає до score, а `filter` у filter context лише відбирає «так/ні». Умови на кшталт ціни, наявності чи tenant мають бути в `filter`, щоб не змінювати ранжування.
why.en: Both restrict the set of documents, but `must` in query context also adds to the score, while `filter` in filter context only selects yes/no. Clauses such as price, availability or tenant belong in `filter` so they do not change the ranking.

#### 4

uk: Що регулює параметр `b` у BM25?
en: What does the `b` parameter control in BM25?

- [ ] uk: Максимальну кількість термів запиту, що враховуються у score
  en: The maximum number of query terms counted in the score
- [ ] uk: Вагу рідкісних термів порівняно з частими в усьому індексі
  en: The weight of rare terms compared with frequent ones across the index
- [x] uk: Наскільки сильно score нормалізується за довжиною документа
  en: How strongly the score is normalised by document length
- [ ] uk: Поріг, нижче якого документи не потрапляють у результати
  en: The threshold below which documents are dropped from the results

why.uk: При `b = 0` довжина документа не враховується, при `b = 1` — нормалізація повна (за замовчуванням 0.75). `k1` керує насиченням частоти терма, а вагу рідкісних термів дає IDF.
why.en: With `b = 0` document length is ignored, with `b = 1` normalisation is full (the default is 0.75). `k1` controls term frequency saturation, and the weight of rare terms comes from IDF.

#### 5

uk: Навіщо в hybrid search нормалізувати scores перед обʼєднанням?
en: Why are scores normalised before combining them in hybrid search?

- [ ] uk: Щоб скоротити кількість документів, які повертає кожен запит
  en: To cut the number of documents each query returns
- [x] uk: Шкали BM25 і k-NN різні, тож одна з них домінує
  en: BM25 and k-NN scales differ, so one of them dominates
- [ ] uk: Щоб scores можна було показати користувачу у відсотках
  en: So that scores can be shown to the user as percentages
- [ ] uk: Щоб пришвидшити k-NN пошук за рахунок меншої точності
  en: To speed up k-NN search at the cost of precision

why.uk: BM25 необмежений і залежить від запиту, а схожість векторів лежить у вузькому діапазоні. Normalization processor (min_max чи l2) зводить їх до спільної шкали перед зваженим обʼєднанням; RRF обходить проблему, працюючи з рангами.
why.en: BM25 is unbounded and query-dependent, while vector similarity lies in a narrow range. A normalization processor (min_max or l2) brings them to a common scale before the weighted combination; RRF sidesteps the problem by working with ranks.

#### 6

uk: Що таке judgment list?
en: What is a judgment list?

- [ ] uk: Журнал запитів користувачів з кількістю кліків по кожному
  en: A log of user queries with the number of clicks on each
- [ ] uk: Список правил boosting, які застосовуються до певних запитів
  en: A list of boosting rules applied to specific queries
- [ ] uk: Перелік документів, які заборонено показувати в результатах
  en: A list of documents that must never appear in results
- [x] uk: Набір запитів з оцінками релевантності документів для кожного
  en: A set of queries with relevance grades of documents for each

why.uk: Judgment list (від експертів або виведений з кліків) дає базу для nDCG, precision@k і Ranking Evaluation API. Без нього зміни analyzers і boosting оцінюють за кількома запитами на око.
why.en: A judgment list (from experts or derived from clicks) is the basis for nDCG, precision@k and the Ranking Evaluation API. Without it, changes to analyzers and boosting are judged by eye on a few queries.

#### 7

uk: Документ повторює слово «warranty» 40 разів, щоб піднятися в пошуку. Що в BM25 обмежує цей ефект?
en: A document repeats the word "warranty" 40 times to climb the rankings. What in BM25 limits this effect?

- [ ] uk: Параметр `b`, що обрізає terms, які трапляються понад 10 разів
  en: The `b` parameter, which cuts off terms occurring more than 10 times
- [ ] uk: IDF, який зменшується, коли терм часто трапляється в документі
  en: IDF, which drops when a term occurs often within a document
- [x] uk: Параметр `k1`: внесок частоти терма насичується
  en: The `k1` parameter: the term frequency contribution saturates
- [ ] uk: Ніщо: score у BM25 росте лінійно з частотою терма
  en: Nothing: the BM25 score grows linearly with term frequency

why.uk: У BM25 внесок term frequency росте дедалі повільніше й наближається до межі, а `k1` задає, як швидко настає насичення. IDF залежить від кількості документів з термом у всьому індексі, а не від повторів в одному документі.
why.en: In BM25 the term frequency contribution grows ever more slowly towards a ceiling, and `k1` sets how fast it saturates. IDF depends on how many documents in the whole index contain the term, not on repeats within one document.

#### 8

uk: Запит «the warranty period» знаходить документи, і майже весь score дає слово «warranty». Чому?
en: The query "the warranty period" finds documents, and almost all of the score comes from the word "warranty". Why?

- [ ] uk: BM25 враховує лише перший значущий терм запиту, а решту ігнорує
  en: BM25 only counts the first meaningful term of the query and ignores the rest
- [x] uk: Воно рідкісне в індексі й має високий IDF, а «the» — майже нульовий
  en: It is rare in the index, so its IDF is high; "the" adds almost nothing
- [ ] uk: Довші слова в BM25 отримують більшу вагу, ніж короткі
  en: Longer words get more weight in BM25 than short ones
- [ ] uk: Analyzer завжди видаляє з запиту всі слова, крім іменників
  en: The analyzer always removes every word from the query except nouns

why.uk: IDF дає високу вагу термам, що трапляються в небагатьох документах, і майже нульову — словам на кшталт «the», які є всюди. Тож у score домінують рідкісні, інформативні терми.
why.en: IDF gives high weight to terms found in few documents and almost zero to words like "the" that are everywhere. So rare, informative terms dominate the score.

#### 9

uk: У якому порядку працюють частини analyzer?
en: In what order do the parts of an analyzer run?

- [ ] uk: Tokenizer → character filters → token filters
  en: Tokenizer → character filters → token filters
- [ ] uk: Token filters → tokenizer → character filters
  en: Token filters → tokenizer → character filters
- [ ] uk: Character filters → token filters → tokenizer
  en: Character filters → token filters → tokenizer
- [x] uk: Character filters → tokenizer → token filters
  en: Character filters → tokenizer → token filters

why.uk: Character filters змінюють сирий текст (наприклад, прибирають HTML), tokenizer ділить його на токени, а token filters далі змінюють токени: lowercase, stemming, synonyms. Tokenizer в analyzer рівно один, фільтрів може бути скільки завгодно.
why.en: Character filters change the raw text (for example, stripping HTML), the tokenizer splits it into tokens, and token filters then change the tokens: lowercase, stemming, synonyms. An analyzer has exactly one tokenizer and any number of filters.

#### 10

uk: Поле `title` має тип `text` зі `standard` analyzer. Запит `{"term": {"title": "iPhone"}}` нічого не знаходить, хоча товар «iPhone 15» є. Чому?
en: The `title` field is `text` with the `standard` analyzer. The query `{"term": {"title": "iPhone"}}` finds nothing, though the product "iPhone 15" exists. Why?

- [x] uk: `term` не аналізує запит, а в індексі лежить токен `iphone`
  en: `term` does not analyse the query, and the index holds the token `iphone`
- [ ] uk: `term` шукає лише по полях типу `keyword` і на `text` завжди порожній
  en: `term` only searches `keyword` fields and is always empty on `text`
- [ ] uk: `standard` analyzer відкидає назви брендів як stop words
  en: The `standard` analyzer drops brand names as stop words
- [ ] uk: `term` вимагає збігу з усім значенням поля, тобто «iPhone 15»
  en: `term` requires a match with the whole field value, that is "iPhone 15"

why.uk: `standard` analyzer переводить токени в нижній регістр, тож індекс містить `iphone` і `15`, а `term` шукає точний токен `iPhone` без аналізу. Запит `match` пропускає текст через той самий analyzer і знаходить товар.
why.en: The `standard` analyzer lowercases tokens, so the index holds `iphone` and `15`, while `term` looks for the exact token `iPhone` without analysis. A `match` query runs the text through the same analyzer and finds the product.

#### 11

uk: Bool query має `filter` за ціною й `should` за брендом Apple, без `must`. Що буде з товарами в межах ціни, але іншого бренду?
en: A bool query has a `filter` on price and a `should` on the brand Apple, with no `must`. What happens to products within the price range but of another brand?

- [ ] uk: Їх не буде в результатах, бо хоча б одна умова `should` має збігтися
  en: They will not be returned, because at least one `should` clause must match
- [ ] uk: Запит поверне помилку, бо `should` без `must` не дозволено
  en: The query fails, because `should` without `must` is not allowed
- [x] uk: Вони будуть у результатах, але нижче за товари Apple
  en: They will be returned, but ranked below the Apple products
- [ ] uk: Вони будуть у результатах з тим самим score, що й Apple
  en: They will be returned with the same score as Apple products

why.uk: Якщо в bool є `filter` або `must`, `minimum_should_match` за замовчуванням дорівнює 0, тож `should` лише додає score. Обовʼязковим хоча б один `should` стає лише тоді, коли немає ні `must`, ні `filter`.
why.en: If the bool has a `filter` or `must`, `minimum_should_match` defaults to 0, so `should` only adds score. At least one `should` becomes required only when there is no `must` or `filter`.

#### 12

uk: Чому synonyms зазвичай застосовують на час пошуку через `synonym_graph`, а не під час індексації?
en: Why are synonyms usually applied at search time with `synonym_graph` rather than at index time?

- [ ] uk: Synonyms під час індексації не підтримуються ні в OpenSearch, ні в Elasticsearch
  en: Index-time synonyms are supported in neither OpenSearch nor Elasticsearch
- [ ] uk: Search-time synonyms роблять індекс меншим, а пошук завжди швидшим
  en: Search-time synonyms make the index smaller and search always faster
- [ ] uk: На час пошуку synonyms застосовуються лише до полів типу `keyword`
  en: At search time synonyms apply only to `keyword` fields
- [x] uk: Список можна змінити без reindex, а багатослівні synonyms працюють коректно
  en: The list changes without a reindex, and multi-word synonyms work right

why.uk: Synonyms, вшиті в індекс під час індексації, після зміни списку вимагають reindex, а search-time список можна оновити через reload analyzers. `synonym_graph` правильно будує граф токенів для фраз на кшталт «ny» → «new york», а index-time так не вміє.
why.en: Synonyms baked into the index at index time need a reindex when the list changes, while a search-time list can be updated with a reload of analyzers. `synonym_graph` builds a correct token graph for phrases like "ny" → "new york", which index time cannot do.

#### 13

uk: Чому для judgment list з оцінками 0–3 зазвичай беруть nDCG@10, а не precision@10?
en: Why is nDCG@10 usually chosen over precision@10 for a judgment list with grades 0–3?

- [ ] uk: Precision@10 не можна порахувати, якщо в індексі менше 10 документів
  en: Precision@10 cannot be computed if the index holds fewer than 10 documents
- [x] uk: nDCG враховує оцінку й позицію, а precision — лише так/ні
  en: nDCG uses grade and position; precision only a yes/no in the top 10
- [ ] uk: nDCG не потребує оцінок релевантності, бо рахується з кліків
  en: nDCG needs no relevance grades, since it is computed from clicks
- [ ] uk: Precision@10 враховує лише перший релевантний документ у списку
  en: Precision@10 only counts the first relevant document in the list

why.uk: nDCG дає більший внесок документам з оцінкою 3, ніж з 1, і зменшує внесок нижчих позицій, а потім нормалізує на ідеальне ранжування. Precision@10 лише рахує частку релевантних у топ-10 і не бачить ні ступеня, ні порядку.
why.en: nDCG gives a grade-3 document more weight than a grade-1 one and discounts lower positions, then normalises by the ideal ranking. Precision@10 only counts the share of relevant results in the top 10 and sees neither grade nor order.

#### 14

uk: Користувач шукає «iphnoe». Що допоможе знайти «iphone» без окремого словника виправлень?
en: A user searches for "iphnoe". What helps find "iphone" without a separate spelling dictionary?

- [x] uk: `match` з `"fuzziness": "AUTO"` допускає помилки
  en: `match` with `"fuzziness": "AUTO"` allows a few edits
- [ ] uk: `term`-запит, бо він порівнює терми посимвольно
  en: A `term` query, because it compares terms character by character
- [ ] uk: Stemmer в analyzer, який зводить слово до кореня
  en: A stemmer in the analyzer that reduces the word to its stem
- [ ] uk: `wildcard`-запит `iph*` з автоматично доданою зірочкою
  en: A `wildcard` query `iph*` with an automatically added star

why.uk: Fuzzy matching шукає терми на відстані Levenshtein до 1–2 редагувань (з `AUTO` дозволена кількість залежить від довжини слова), а перестановка двох сусідніх літер за замовчуванням рахується як одне редагування. Stemmer не виправляє помилки, він лише зводить форми слова до кореня.
why.en: Fuzzy matching finds terms within a Levenshtein distance of 1–2 edits (with `AUTO` the allowed number depends on word length), and swapping two adjacent letters counts as one edit by default. A stemmer does not fix typos; it only reduces word forms to a stem.

#### 15

uk: Що робить Ranking Evaluation API (`_rank_eval`)?
en: What does the Ranking Evaluation API (`_rank_eval`) do?

- [ ] uk: Перенавчає параметри BM25 під набір запитів з оцінками
  en: Retrains the BM25 parameters on a set of rated queries
- [ ] uk: Збирає кліки користувачів і перетворює їх на оцінки релевантності
  en: Collects user clicks and turns them into relevance grades
- [ ] uk: Показує, з чого складається score одного документа для одного запиту
  en: Shows what makes up one document's score for one query
- [x] uk: Виконує набір запитів з оцінками документів і рахує метрику якості
  en: Runs rated queries and computes a ranking quality metric

why.uk: Ви передаєте запити, оцінки документів і метрику (precision, recall, MRR, DCG з нормалізацією, ERR), а API повертає загальне значення, деталі за кожним запитом і документи без оцінки. Розклад score одного документа дає `explain`, а не `_rank_eval`.
why.en: You pass queries, document ratings and a metric (precision, recall, MRR, DCG with normalisation, ERR), and the API returns the overall value, per-query details and unrated documents. A breakdown of one document's score comes from `explain`, not `_rank_eval`.

### Quiz: advanced

#### 1

uk: Треба змінити analyzer поля `title` в індексі з 20M документів, а пошук не може зупинятися. Як це зробити?
en: The analyzer of the `title` field has to change in an index of 20M documents, and search cannot stop. How do you do it?

- [ ] uk: Оновити mapping поля через `_mapping` — нові документи індексуватимуться вже по-новому
  en: Update the field mapping with `_mapping` — new documents will be indexed the new way
- [ ] uk: Видалити індекс і створити заново вночі, коли трафік мінімальний
  en: Delete the index and recreate it at night when traffic is lowest
- [x] uk: Новий індекс з новим mapping, `_reindex`, потім атомарне перемикання alias
  en: A new index with the new mapping, `_reindex`, then an atomic alias switch
- [ ] uk: Додати новий analyzer як `search_analyzer`, не чіпаючи вже проіндексовані дані
  en: Add the new analyzer as a `search_analyzer` without touching indexed data

why.uk: Analyzer індексації не можна змінити на наявному полі, а різні analyzers для індексації й пошуку дають неузгоджені терми. Застосунок читає й пише через alias, тож перемикання на новий індекс непомітне й дозволяє rollback.
why.en: The index-time analyzer of an existing field cannot be changed, and different analyzers at index and search time produce mismatched terms. The application reads and writes through an alias, so switching to the new index is invisible and allows rollback.

#### 2

uk: Після переходу на hybrid search nDCG@10 загалом виріс, але запити з точними артикулами («SKU-48213») стали гіршими. Що робити?
en: After moving to hybrid search, overall nDCG@10 rose, but queries with exact part numbers ("SKU-48213") got worse. What should you do?

- [x] uk: Міряти nDCG за типами запитів і для кодів робити точний `term`-пошук
  en: Measure nDCG per query type and run an exact `term` lookup for codes
- [ ] uk: Залишити як є, бо середній nDCG важливіший за окремий тип запитів
  en: Leave it, because the average nDCG matters more than one query type
- [ ] uk: Повністю прибрати k-NN, бо він погіршує точні збіги
  en: Remove k-NN entirely, because it hurts exact matches
- [ ] uk: Перенавчити embedding-модель на артикулах товарів
  en: Retrain the embedding model on the product part numbers

why.uk: Середня метрика ховає регресію на важливому сегменті. Embeddings погано розрізняють коди, тож для таких запитів виявляють шаблон і роблять `term`-пошук по `keyword` полю або змінюють ваги нормалізації.
why.en: An average metric hides a regression in an important segment. Embeddings tell codes apart poorly, so for such queries you detect the pattern and run a `term` query on a `keyword` field or change the normalisation weights.

#### 3

uk: Маркетинг просить піднімати в результатах нові й популярні товари. Як це зробити, не зламавши релевантність?
en: Marketing wants new and popular products ranked higher. How do you do it without breaking relevance?

- [ ] uk: Сортувати результати за датою додавання замість score
  en: Sort the results by date added instead of by score
- [ ] uk: Додати до всіх нових товарів у назву ключові слова популярних запитів
  en: Add popular query keywords to the titles of all new products
- [ ] uk: Фільтрувати старі товари, щоб вони взагалі не зʼявлялися
  en: Filter out old products so they never appear
- [x] uk: `function_score` з decay за датою та обмеженим boost популярності
  en: `function_score` with a date decay and a capped popularity boost

why.uk: `function_score` змішує текстову релевантність з бізнес-сигналами (`gauss` decay, `field_value_factor` з `log1p` і `max_boost`). Сортування за датою ігнорує текст, а зміну ваг треба перевіряти nDCG, щоб не поховати релевантні документи.
why.en: `function_score` mixes text relevance with business signals (`gauss` decay, `field_value_factor` with `log1p` and `max_boost`). Sorting by date ignores the text, and weight changes must be checked with nDCG so relevant documents are not buried.

#### 4

uk: Команда хоче додати learning to rank. Що має бути готовим перед тим, як тренувати модель?
en: A team wants to add learning to rank. What must be in place before training a model?

- [ ] uk: Кластер з GPU для inference моделі ранжування на кожен запит
  en: A GPU cluster to run the ranking model on every request
- [x] uk: Judgment list, набір features і baseline nDCG поточного ранжування
  en: A judgment list, a feature set and a baseline nDCG of the current ranking
- [ ] uk: Повна заміна BM25 на k-NN пошук, бо LTR працює лише з векторами
  en: A full replacement of BM25 with k-NN, because LTR works only with vectors
- [ ] uk: Мінімум мільйон розмічених запитів, інакше модель не навчиться
  en: At least a million labelled queries, otherwise the model will not learn

why.uk: LTR plugin переранжовує top-N кандидатів моделлю (наприклад, XGBoost чи RankLib), натренованою на features (BM25 полів, свіжість, популярність) і judgments. Без baseline неможливо довести, що модель краща за налаштований вручну запит.
why.en: The LTR plugin reranks the top-N candidates with a model (for example, XGBoost or RankLib) trained on features (field BM25, freshness, popularity) and judgments. Without a baseline you cannot prove the model beats the hand-tuned query.

#### 5

uk: Команда обирає для hybrid search в OpenSearch між `normalization-processor` (min_max з вагами) і RRF через `score-ranker-processor`. Який аргумент правильний?
en: A team is choosing for hybrid search in OpenSearch between `normalization-processor` (min_max with weights) and RRF via `score-ranker-processor`. Which argument is correct?

- [ ] uk: RRF завжди точніший, бо враховує точні значення scores обох запитів
  en: RRF is always more accurate, because it uses the exact scores of both queries
- [x] uk: RRF не треба калібрувати, але він не бачить величини scores
  en: RRF needs no calibration but ignores how large the scores are
- [ ] uk: Min_max не залежить від розподілу scores, тому ваги не треба перевіряти
  en: Min_max does not depend on the score distribution, so weights need no checking
- [ ] uk: Обидва способи дають однаковий порядок, різниця лише у швидкості
  en: Both give the same order; the only difference is speed

why.uk: RRF дивиться лише на ранги, тож стійкий до різних шкал без налаштування, але не бачить, наскільки впевнено один retriever виділив документ. Min_max з вагами може дати кращий результат, якщо ваги підібрано на judgment list, проте чутливий до викидів у scores.
why.en: RRF looks only at ranks, so it is robust to different scales without tuning, but cannot see how confidently one retriever singled out a document. Weighted min_max can do better when the weights are tuned on a judgment list, but it is sensitive to outlier scores.

#### 6

uk: Reindex у новий індекс триває 3 години, а товари весь час оновлюються в старому через alias. Після перемикання alias частина змін зникла. Як цього уникнути?
en: Reindexing into a new index takes 3 hours, while products keep being updated in the old one via the alias. After the alias switch some changes were gone. How do you avoid this?

- [ ] uk: Запускати `_reindex` з `wait_for_completion=true`, щоб він бачив нові записи
  en: Run `_reindex` with `wait_for_completion=true` so it sees new writes
- [ ] uk: Перемикати alias до завершення reindex, щоб нові записи йшли в новий індекс
  en: Switch the alias before the reindex finishes so new writes go to the new index
- [x] uk: Писати в обидва індекси або доганяти зміни після reindex за часом оновлення
  en: Write to both indexes or replay changes made since the reindex started
- [ ] uk: Збільшити кількість shards нового індексу, щоб reindex ішов швидше
  en: Add more shards to the new index so the reindex runs faster

why.uk: `_reindex` копіює знімок стану на момент старту, тож пізніші записи в старий індекс у новий не потрапляють. Потрібен dual write на час міграції або повторний прохід за `updated_at` (чи чергою змін) перед атомарним перемиканням alias.
why.en: `_reindex` copies a snapshot taken when it starts, so later writes to the old index do not reach the new one. You need dual writes during the migration or a catch-up pass by `updated_at` (or a change queue) before the atomic alias switch.

#### 7

uk: Індекс з 5000 документів розбито на 5 shards, і схожі документи на той самий запит отримують помітно різний score залежно від shard. Чому і що робити?
en: An index of 5,000 documents is split into 5 shards, and similar documents get noticeably different scores for the same query depending on the shard. Why, and what to do?

- [ ] uk: Replica-shards мають застарілі дані, тож треба вимкнути replicas
  en: Replica shards hold stale data, so replicas should be disabled
- [ ] uk: BM25 непридатний для кількох shards, тож треба перейти на k-NN
  en: BM25 does not work with several shards, so you should switch to k-NN
- [ ] uk: Analyzer на різних shards різний, тож треба оновити mapping
  en: The analyzer differs between shards, so the mapping must be updated
- [x] uk: IDF рахується по shard; дати 1 shard чи `dfs_query_then_fetch`
  en: IDF is per shard; use 1 shard or `dfs_query_then_fetch`

why.uk: За замовчуванням (`query_then_fetch`) статистика термів береться з кожного shard окремо, і на малих індексах вона сильно різниться. Малому індексу досить одного shard, а `dfs_query_then_fetch` збирає глобальну статистику ціною додаткового кроку на кожен запит.
why.en: By default (`query_then_fetch`) term statistics come from each shard separately, and on small indexes they differ a lot. A small index is fine with one shard, while `dfs_query_then_fetch` gathers global statistics at the cost of an extra round per query.

#### 8

uk: Після додавання 300 synonyms recall зріс, але на популярних запитах зʼявилися нерелевантні товари (на «apple» — груші й фруктові соки). Що робити?
en: After adding 300 synonyms recall went up, but popular queries started showing irrelevant products ("apple" now brings pears and fruit juices). What should you do?

- [ ] uk: Перенести synonyms на час індексації, щоб вони застосовувалися точніше
  en: Move synonyms to index time so they are applied more precisely
- [x] uk: Односторонні правила (`=>`) і перевірка кожного на judgment list
  en: One-way rules (`=>`), each tested against the judgment list
- [ ] uk: Видалити всі synonyms, бо вони завжди знижують precision
  en: Remove all synonyms, because they always lower precision
- [ ] uk: Підняти boost оригінального терма в усіх запитах до 10
  en: Raise the boost of the original term in every query to 10

why.uk: Двосторонні групи на кшталт «apple, fruit» розширюють кожен запит в обидва боки, тоді як `ipod => ipod, apple` розширює лише потрібний напрямок. Кожне правило варто міряти через nDCG до й після, бо synonyms — це компроміс між recall і precision, а не безкоштовний приріст.
why.en: Two-way groups like "apple, fruit" expand every query in both directions, while `ipod => ipod, apple` expands only the needed one. Each rule should be measured with nDCG before and after, since synonyms trade precision for recall rather than coming for free.

#### 9

uk: LTR-модель добре показала себе офлайн, але в production nDCG упав. Features для навчання рахували окремим Python-скриптом. Що найімовірніше не так?
en: An LTR model looked good offline, but nDCG dropped in production. Training features were computed by a separate Python script. What is most likely wrong?

- [ ] uk: LTR plugin не підтримує моделі, навчені поза OpenSearch
  en: The LTR plugin does not support models trained outside OpenSearch
- [ ] uk: Модель треба застосовувати до всіх документів індексу, а не до топу
  en: The model must be applied to all documents of the index, not the top
- [x] uk: Features скрипта й запиту різні; логувати їх через `ltr_log`
  en: Script and query-time features differ; log them with `ltr_log`
- [ ] uk: Judgment list був завеликим, і модель перенавчилася на ньому
  en: The judgment list was too large, and the model overfit it

why.uk: Якщо features для навчання рахуються інакше, ніж featureset у плагіні під час `sltr`, модель бачить у production інші дані (train/serve skew). Feature logging через `ltr_log` записує значення з того самого featureset, а модель застосовують через `rescore` до top-N, бо на всьому індексі це занадто дорого.
why.en: If training features are computed differently from the plugin featureset used at `sltr` time, the model sees other data in production (train/serve skew). Feature logging with `ltr_log` records values from the same featureset, and the model is applied via `rescore` to the top-N, because the whole index is too expensive.

#### 10

uk: Judgment list вирішили будувати з логів кліків: «клікнули — релевантний, не клікнули — ні». Яка головна пастка?
en: The team decided to build the judgment list from click logs: "clicked means relevant, not clicked means not". What is the main trap?

- [x] uk: Position bias: верхні позиції клікають частіше, хоч би що там було
  en: Position bias: top results get more clicks whatever their relevance
- [ ] uk: Кліків завжди забагато, тож логи доведеться сильно семплювати перед розміткою
  en: There are always too many clicks, so the logs must be heavily sampled before labelling
- [ ] uk: Кліки не можна зберігати в OpenSearch, лише в окремій базі даних
  en: Clicks cannot be stored in OpenSearch, only in a separate database
- [ ] uk: nDCG не можна порахувати з бінарних оцінок, лише з оцінок 0–3
  en: nDCG cannot be computed from binary grades, only from grades 0–3

why.uk: Користувачі клікають згори вниз, тож кліки значною мірою відтворюють поточне ранжування, а документи, яких не показали, ніколи не отримають оцінки. Треба враховувати позицію (click models, interleaving чи рандомізацію) і доповнювати кліки ручною розміткою.
why.en: Users click top-down, so clicks largely reproduce the current ranking, and documents that were never shown never get a grade. You need to account for position (click models, interleaving or randomisation) and supplement clicks with manual labelling.
