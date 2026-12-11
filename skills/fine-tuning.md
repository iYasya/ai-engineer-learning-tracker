# Fine-tuning Engineer

uk: Fine-tuning Engineer
en: Fine-tuning Engineer
order: 8

## Summary

uk: Дотреновує відкриті моделі під задачі продукту: готує датасети, проводить SFT через LoRA і QLoRA та preference tuning (DPO і споріднені методи). Відповідає за те, щоб дотренована модель вимірювано перевершувала базову з prompts, не втрачала загальних здібностей і передавалася в serving у відтворюваному вигляді.
en: Adapts open-weight models to product tasks: prepares datasets, runs SFT with LoRA and QLoRA, and does preference tuning (DPO and related methods). Owns making sure the tuned model measurably beats the prompted base model, keeps its general abilities and is handed over to serving in a reproducible form.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| docker-ci | 2 | 3 |
| ml-basics | 2 | 3 |
| llm-basics | 3 | 4 |
| pytorch | 3 | 4 |
| gpu-fundamentals | 2 | 3 |
| quantization | 1 | 2 |
| model-serving | 1 | 2 |
| experiment-tracking | 2 | 3 |
| prompt-engineering | 2 | 2 |
| eval-design | 2 | 3 |
| llm-as-judge | 2 | 3 |
| synthetic-data | 1 | 2 |
| hf-transformers | 3 | 4 |
| fine-tuning-data | 3 | 4 |
| peft-lora | 3 | 4 |
| preference-tuning | 2 | 4 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: hf-transformers

uk: Hugging Face Transformers
en: Hugging Face Transformers
requires: pytorch, llm-basics

### Description

uk: Екосистема Hugging Face для відкритих моделей: Hub і фіксація версій через `revision`, `AutoTokenizer` та `AutoModelForCausalLM` з `dtype` і `device_map`, генерація через `generate` і `GenerationConfig`, padding та attention mask. Бібліотека `datasets` (`map`, streaming), `Trainer` з `TrainingArguments`, data collators, safetensors і публікація моделі з model card.
en: The Hugging Face ecosystem for open-weight models: the Hub and version pinning with `revision`, `AutoTokenizer` and `AutoModelForCausalLM` with `dtype` and `device_map`, generation with `generate` and `GenerationConfig`, padding and the attention mask. The `datasets` library (`map`, streaming), `Trainer` with `TrainingArguments`, data collators, safetensors and publishing a model with a model card.

### Sources

- [Transformers documentation](https://huggingface.co/docs/transformers/index)
- [Transformers: Text generation](https://huggingface.co/docs/transformers/llm_tutorial)
- [Transformers: Trainer](https://huggingface.co/docs/transformers/main_classes/trainer)
- [Hugging Face LLM Course: Fine-tuning a pretrained model](https://huggingface.co/learn/llm-course/chapter3/1)
- [Datasets documentation](https://huggingface.co/docs/datasets/index)
- [Safetensors documentation](https://huggingface.co/docs/safetensors/index)

### Tasks

- uk: Завантажити instruct-модель на 0.5-1.5B через `AutoModelForCausalLM.from_pretrained` з `dtype=torch.bfloat16` і `device_map="auto"`, згенерувати відповідь через `generate` з власним `GenerationConfig` і порівняти його з `generation_config.json` моделі.
  en: Load a 0.5-1.5B instruct model with `AutoModelForCausalLM.from_pretrained` using `dtype=torch.bfloat16` and `device_map="auto"`, generate a reply via `generate` with your own `GenerationConfig` and compare it with the model's `generation_config.json`.
- uk: Згенерувати відповіді одним batch для 8 prompts різної довжини з right і left padding та показати, чому decoder-only моделі потрібен left padding разом з `attention_mask`.
  en: Generate replies in one batch for 8 prompts of different lengths with right and left padding and show why a decoder-only model needs left padding together with `attention_mask`.
- uk: Завантажити датасет через `datasets`, токенізувати його `map(batched=True, num_proc=4)`, відфільтрувати задовгі приклади і побудувати гістограму довжин у токенах.
  en: Load a dataset with `datasets`, tokenize it with `map(batched=True, num_proc=4)`, filter out overly long examples and plot a histogram of lengths in tokens.
- uk: Дотренувати невелику encoder-модель (наприклад, ModernBERT або DistilBERT) на класифікацію через `Trainer` з `eval_strategy`, `load_best_model_at_end` і `compute_metrics`, що рахує macro F1.
  en: Fine-tune a small encoder model (for example, ModernBERT or DistilBERT) for classification with `Trainer` using `eval_strategy`, `load_best_model_at_end` and a `compute_metrics` that reports macro F1.
- uk: Зібрати batch через `DataCollatorForLanguageModeling(tokenizer, mlm=False)`, перевірити, що `labels` повторюють `input_ids`, а padding замінено на -100, і пояснити, що станеться з EOS, якщо `pad_token` дорівнює `eos_token`.
  en: Build a batch with `DataCollatorForLanguageModeling(tokenizer, mlm=False)`, check that `labels` repeat `input_ids` with padding replaced by -100, and explain what happens to EOS when `pad_token` equals `eos_token`.
- uk: Опублікувати модель і tokenizer у приватний репозиторій на Hub з model card (дані, гіперпараметри, обмеження), а потім завантажити їх за конкретним commit hash через `revision`.
  en: Publish the model and tokenizer to a private Hub repository with a model card (data, hyperparameters, limitations), then load them by a specific commit hash via `revision`.

### Project

uk: Класифікатор звернень на дотренованій encoder-моделі: (1) скрипт навчання на `Trainer` з конфігом у YAML при повторному запуску з тим самим seed відтворює macro F1 у межах 1 процентного пункту; (2) датасет і модель версіоновані на Hub, а inference завантажує модель за зафіксованою `revision`; (3) FastAPI endpoint робить batch inference з padding і повертає мітку з ймовірністю; (4) model card містить метрики на test split, опис даних і відомі обмеження.
en: A ticket classifier built on a fine-tuned encoder model: (1) a `Trainer` training script with a YAML config reproduces macro F1 within 1 percentage point when re-run with the same seed; (2) the dataset and the model are versioned on the Hub, and inference loads the model at a pinned `revision`; (3) a FastAPI endpoint does batch inference with padding and returns the label with its probability; (4) the model card holds test-split metrics, a description of the data and known limitations.

### Quiz: basic

#### 1

uk: Чому для batch-генерації decoder-only моделлю використовують left padding?
en: Why is left padding used for batched generation with a decoder-only model?

- [ ] uk: Бо tokenizer взагалі не вміє додавати pad праворуч для таких моделей
  en: Because the tokenizer is unable to add pad on the right for such models
- [ ] uk: Щоб padding-токени не рахувалися в розмір context window моделі
  en: So padding tokens do not count towards the model's context window
- [x] uk: Щоб нові токени йшли одразу після останнього реального токена
  en: So new tokens follow straight after the last real token
- [ ] uk: Бо attention mask діє лише на токени на початку послідовності
  en: Because the attention mask only applies to tokens at the start

why.uk: Модель продовжує послідовність з її кінця. З right padding між prompt і новими токенами опиняються pad-токени, і генерація псується; left padding вирівнює всі prompts по правому краю.
why.en: The model continues a sequence from its end. With right padding, pad tokens sit between the prompt and the new tokens and generation degrades; left padding aligns all prompts on the right edge.

#### 2

uk: Що означає значення -100 у `labels` для моделі з Transformers?
en: What does the value -100 in `labels` mean for a Transformers model?

- [x] uk: Позиція не враховується в loss (`ignore_index` у cross-entropy)
  en: The position is excluded from the loss (`ignore_index` in cross-entropy)
- [ ] uk: Токен на цій позиції замінюється на pad під час навчання
  en: The token at this position is replaced by pad during training
- [ ] uk: Позиція отримує мінімальну вагу в loss, але все одно в нього входить
  en: The position gets a minimal weight in the loss but still counts towards it
- [ ] uk: Tokenizer пропускає цей токен під час декодування
  en: The tokenizer skips this token when decoding

why.uk: Cross-entropy у PyTorch за замовчуванням ігнорує позиції з -100. Так маскують padding, а також prompt, якщо loss має рахуватися лише на відповіді.
why.en: PyTorch cross-entropy ignores positions labelled -100 by default. This is how padding is masked, and the prompt too when the loss should cover only the answer.

#### 3

uk: Що робить `device_map="auto"` у `from_pretrained`?
en: What does `device_map="auto"` do in `from_pretrained`?

- [ ] uk: Автоматично квантизує модель, щоб вона влізла в GPU
  en: Quantizes the model automatically so it fits on the GPU
- [ ] uk: Запускає data parallel навчання на всіх доступних GPU цієї машини
  en: Starts data-parallel training on all available GPUs of the machine
- [ ] uk: Обирає найшвидший dtype для вашої моделі GPU
  en: Picks the fastest dtype for your GPU model
- [x] uk: Розподіляє шари між доступними GPU, CPU і, за потреби, диском
  en: Spreads layers across the available GPUs, CPU and, if needed, disk

why.uk: Accelerate розставляє шари по пристроях так, щоб модель вмістилася, заповнюючи спершу GPU. Це розподіл для inference, а не data parallel навчання, і точність ваг він не змінює.
why.en: Accelerate places layers on devices so the model fits, filling the GPUs first. It is placement for inference, not data-parallel training, and it does not change weight precision.

#### 4

uk: Чому ваги в Hub зберігають у safetensors, а не в pickle-файлах `.bin`?
en: Why are weights on the Hub stored as safetensors rather than pickle `.bin` files?

- [ ] uk: Ваги стискаються і займають приблизно вдвічі менше місця
  en: Weights are compressed and take about half the space
- [x] uk: Завантаження не виконує код і швидке завдяки memory mapping
  en: Loading runs no code and is fast thanks to memory mapping
- [ ] uk: Формат зберігає лише bf16, тому сумісний з усіма GPU
  en: The format stores only bf16, so it works on every GPU
- [ ] uk: Файл містить також tokenizer і chat template моделі
  en: The file also holds the model's tokenizer and chat template

why.uk: Pickle під час розпакування може виконати довільний код, тож чужий `.bin` небезпечний. Safetensors зберігає лише тензори й метадані та дозволяє читати їх без копіювання; розмір той самий, а tokenizer лежить окремо.
why.en: Unpickling can run arbitrary code, so a third-party `.bin` is a risk. Safetensors stores only tensors and metadata and can be read without copying; the size is the same, and the tokenizer lives in separate files.

#### 5

uk: Що відбувається, коли ви передаєте `trust_remote_code=True` під час завантаження моделі?
en: What happens when you pass `trust_remote_code=True` while loading a model?

- [ ] uk: Hub перевіряє цифровий підпис автора перед завантаженням ваг
  en: The Hub checks the author's digital signature before downloading weights
- [x] uk: На вашій машині виконується Python-код моделі з репозиторію
  en: The model's Python code from the repository runs on your machine
- [ ] uk: Ваги завантажуються без перевірки контрольних сум
  en: Weights are downloaded without checksum verification
- [ ] uk: Tokenizer береться з іншого репозиторію, ніж сама модель
  en: The tokenizer is taken from a different repository than the model itself

why.uk: Прапорець дозволяє імпортувати й виконати власні модулі моделі з репозиторію. Тому його вмикають лише для перевірених репозиторіїв і разом із зафіксованою `revision`.
why.en: The flag allows importing and running the model's custom modules from the repository. That is why it is enabled only for trusted repositories and together with a pinned `revision`.

#### 6

uk: Ви навчаєте `AutoModelForCausalLM` і передаєте `labels`. Як вони мають співвідноситися з `input_ids`?
en: You train an `AutoModelForCausalLM` and pass `labels`. How should they relate to `input_ids`?

- [ ] uk: Бути вручну зсунутими на один токен вліво перед викликом forward
  en: Be shifted one token to the left by hand before the forward pass
- [ ] uk: Містити лише останній токен кожної послідовності в batch
  en: Contain only the last token of each sequence in the batch
- [x] uk: Збігатися з ними: зсув на один токен модель робить сама
  en: Match them: the model applies the one-token shift itself
- [ ] uk: Бути one-hot векторами розміром з увесь словник tokenizer
  en: Be one-hot vectors the size of the whole tokenizer vocabulary

why.uk: Causal LM у Transformers зсуває logits і labels всередині forward, тож labels — це копія `input_ids` з -100 на позиціях, які не треба вчити. Ручний зсув призведе до подвійного зсуву.
why.en: Causal LMs in Transformers shift logits and labels inside the forward pass, so labels are a copy of `input_ids` with -100 where nothing should be learned. Shifting by hand produces a double shift.

### Quiz: advanced

#### 1

uk: Навчання LLM зі словником на 150k токенів іде нормально, але `Trainer` падає з OOM на етапі evaluation з `compute_metrics`. Що найімовірніше і як виправити?
en: Training an LLM with a 150k-token vocabulary runs fine, but `Trainer` hits OOM during evaluation with `compute_metrics`. What is the likely cause and fix?

- [x] uk: Накопичуються logits усього eval-набору; звести їх через `preprocess_logits_for_metrics`
  en: Logits of the whole eval set pile up; reduce them via `preprocess_logits_for_metrics`
- [ ] uk: В eval вимикається gradient checkpointing; ввімкнути його і для evaluation
  en: Eval disables gradient checkpointing; enable it for evaluation as well
- [ ] uk: Eval batch за замовчуванням удвічі більший; зменшити `per_device_eval_batch_size`
  en: The eval batch defaults to twice the train one; lower `per_device_eval_batch_size`
- [ ] uk: Модель копіюється в fp32 для метрик; перейти на bf16 для evaluation
  en: The model is copied to fp32 for metrics; switch evaluation to bf16

why.uk: `Trainer` збирає predictions для `compute_metrics`, а розмір logits — це добуток batch, довжини і словника. `preprocess_logits_for_metrics` (наприклад, argmax) і `eval_accumulation_steps` прибирають це навантаження; градієнтів в eval немає, тож checkpointing тут ні до чого.
why.en: `Trainer` gathers predictions for `compute_metrics`, and the size of the logits is batch times length times vocabulary. `preprocess_logits_for_metrics` (for example, argmax) and `eval_accumulation_steps` remove that load; eval has no gradients, so checkpointing is irrelevant.

#### 2

uk: Після fine-tuning модель ніколи не зупиняється і генерує до `max_new_tokens`. У tokenizer `pad_token` дорівнює `eos_token`, а collator маскує pad у labels. Яка ймовірна причина?
en: After fine-tuning the model never stops and generates up to `max_new_tokens`. The tokenizer's `pad_token` equals `eos_token`, and the collator masks pad in the labels. What is the likely cause?

- [ ] uk: `max_new_tokens` у `GenerationConfig` має пріоритет над EOS
  en: `max_new_tokens` in `GenerationConfig` takes priority over EOS
- [ ] uk: Під час навчання не викликався `generate`, тож стоп-критерії не збереглися
  en: `generate` was never called in training, so stop criteria were not saved
- [ ] uk: bf16 не може точно представити id токена EOS
  en: bf16 cannot represent the EOS token id exactly
- [x] uk: EOS у кінці прикладів теж отримав -100, і модель не вчилася його генерувати
  en: EOS at the end of examples also got -100, so the model never learned to emit it

why.uk: Collator замінює на -100 усі токени з id pad, включно зі справжнім EOS. Рішення — окремий pad-токен або маска, побудована за `attention_mask`, а не за id токена.
why.en: The collator replaces every token with the pad id by -100, including the real EOS. The fix is a separate pad token or a mask built from `attention_mask` rather than from the token id.

#### 3

uk: Inference-сервіс завантажує модель з Hub за назвою репозиторію. Чому в production варто вказувати `revision` з commit hash?
en: An inference service loads a model from the Hub by repository name. Why pin `revision` to a commit hash in production?

- [ ] uk: Без `revision` Hub віддає ваги з жорсткішим rate limit на завантаження
  en: Without `revision` the Hub serves weights under a stricter download rate limit
- [x] uk: Новий push у репозиторій не змінить модель у production непомітно
  en: A new push to the repo will not silently change the production model
- [ ] uk: Лише з commit hash ваги кешуються на локальному диску
  en: Only with a commit hash are weights cached on the local disk
- [ ] uk: Без `revision` з Hub завантажується найперша версія моделі
  en: Without `revision` the very first model version is loaded from the Hub

why.uk: Без `revision` завантажується поточна голова гілки `main`, і автор може змінити ваги, tokenizer чи chat template. Commit hash дає відтворюваність і захищає від непомітної підміни.
why.en: Without `revision` the current head of `main` is loaded, and the author can change weights, tokenizer or chat template. A commit hash gives reproducibility and protects against silent substitution.

#### 4

uk: Корпус для навчання займає 500 GB, а на машині 200 GB диска. Як подавати дані в навчання?
en: The training corpus is 500 GB and the machine has 200 GB of disk. How do you feed the data to training?

- [ ] uk: Завантажити повністю і покластися на memory mapping Arrow
  en: Download it fully and rely on Arrow memory mapping
- [ ] uk: Розбити корпус на частини і навчати окрему модель на кожній
  en: Split the corpus into parts and train a separate model on each
- [x] uk: `load_dataset(..., streaming=True)` з shuffle buffer
  en: `load_dataset(..., streaming=True)` with a shuffle buffer
- [ ] uk: Перетворити корпус на pandas DataFrame і читати частинами
  en: Convert the corpus to a pandas DataFrame and read it in chunks

why.uk: Streaming читає `IterableDataset` по ходу навчання без повного завантаження. Ціна — немає довільного доступу і `len`, тож потрібні `max_steps` і перемішування через буфер; memory mapping економить RAM, але не диск.
why.en: Streaming reads an `IterableDataset` as training goes without a full download. The cost is no random access and no `len`, so you need `max_steps` and buffer-based shuffling; memory mapping saves RAM, not disk.

## Skill: fine-tuning-data

uk: Дані для fine-tuning
en: Fine-tuning data
requires: hf-transformers

### Description

uk: Коли fine-tuning має сенс порівняно з prompts і RAG, формати даних для SFT (language modeling, prompt-completion, conversational `messages`), chat templates і `apply_chat_template`. Loss лише на відповідях асистента, EOS, `max_length` і packing, дедуплікація, decontamination та розбиття на train/val/test без витоків.
en: When fine-tuning makes sense compared with prompts and RAG, SFT data formats (language modeling, prompt-completion, conversational `messages`), chat templates and `apply_chat_template`. Loss on assistant answers only, EOS, `max_length` and packing, deduplication, decontamination and leak-free train/val/test splits.

### Sources

- [Transformers: Chat templates](https://huggingface.co/docs/transformers/chat_templating)
- [TRL: Dataset formats and types](https://huggingface.co/docs/trl/dataset_formats)
- [TRL: SFT Trainer](https://huggingface.co/docs/trl/sft_trainer)
- [OpenAI: Supervised fine-tuning](https://developers.openai.com/api/docs/guides/supervised-fine-tuning)
- [Zhou et al.: LIMA, Less Is More for Alignment](https://arxiv.org/abs/2305.11206)
- [Lee et al.: Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499)

### Tasks

- uk: Зібрати з 300+ реальних або публічних діалогів JSONL у conversational форматі (`messages` з ролями) і валідувати його Pydantic-схемою: ролі чергуються, останнє повідомлення від `assistant`, порожніх текстів немає.
  en: Build a conversational JSONL (`messages` with roles) from 300+ real or public dialogues and validate it with a Pydantic schema: roles alternate, the last message is from `assistant`, there are no empty texts.
- uk: Відрендерити один діалог через `apply_chat_template(tokenize=False)` для двох сімейств моделей (наприклад, Qwen і Llama) з `add_generation_prompt` True і False та перевірити, що кожна відповідь асистента закінчується end-of-turn токеном.
  en: Render one dialogue with `apply_chat_template(tokenize=False)` for two model families (for example, Qwen and Llama) with `add_generation_prompt` True and False, and check that every assistant reply ends with the end-of-turn token.
- uk: Побудувати labels, де loss рахується лише на токенах асистента: вручну через маску -100 і через `assistant_only_loss=True` у TRL (chat template потребує `{% generation %}`; для частини сімейств TRL додає його сам), а потім вивести токени поруч із маскою і переконатися, що обидва варіанти збігаються.
  en: Build labels where the loss covers only assistant tokens, by hand with a -100 mask and via `assistant_only_loss=True` in TRL (the chat template needs `{% generation %}`; TRL patches it in for some model families), then print the tokens next to the mask and confirm both variants match.
- uk: Побудувати розподіл довжин прикладів у токенах, обрати `max_length`, порахувати частку обрізаних прикладів і порівняти кількість padding-токенів на епоху з packing і без нього.
  en: Plot the distribution of example lengths in tokens, choose `max_length`, count the share of truncated examples and compare the number of padding tokens per epoch with and without packing.
- uk: Знайти точні та майже-дублікати (MinHash через `datasketch`) і прибрати з train приклади, що перетинаються з eval-набором за 13-gram.
  en: Find exact and near duplicates (MinHash with `datasketch`) and remove from train the examples that overlap the eval set by 13-grams.
- uk: Переглянути вручну 100 випадкових прикладів, розмітити типи проблем (хибна відповідь, обрізаний текст, PII, чужий стиль) і додати автоматичні фільтри для трьох найчастіших.
  en: Review 100 random examples by hand, label the problem types (wrong answer, truncated text, PII, off-style) and add automatic filters for the three most frequent ones.

### Project

uk: Pipeline підготовки SFT-датасету з сирих логів підтримки: (1) одна команда будує conversational датасет з версією і публікує його в приватний репозиторій на Hub з dataset card; (2) звіт показує кількість прикладів до і після кожного фільтра (дедуплікація, довжина, PII, якість); (3) автоматичний тест перевіряє, що test split не перетинається з train ні за клієнтом, ні за 13-gram; (4) скрипт виводить відрендерений приклад з маскою loss, де видно, що рахуються лише токени асистента разом з EOS.
en: A pipeline that prepares an SFT dataset from raw support logs: (1) one command builds a versioned conversational dataset and publishes it to a private Hub repository with a dataset card; (2) a report shows the example count before and after every filter (deduplication, length, PII, quality); (3) an automated test checks that the test split overlaps train neither by customer nor by 13-grams; (4) a script prints a rendered example with its loss mask, showing that only assistant tokens plus EOS are counted.

### Quiz: basic

#### 1

uk: Яку проблему fine-tuning вирішує краще, ніж RAG?
en: Which problem does fine-tuning solve better than RAG?

- [ ] uk: Відповіді на основі внутрішніх даних, що оновлюються щодня
  en: Answers grounded in internal data that changes every day
- [x] uk: Стабільний формат, стиль або поведінку на вузькій задачі
  en: A stable format, style or behaviour on a narrow task
- [ ] uk: Посилання на джерела для кожного твердження у відповідях моделі
  en: Citations to the sources in the model's answers for every claim
- [ ] uk: Доступ до приватних документів з правами кожного користувача
  en: Access to private documents with per-user permissions

why.uk: Fine-tuning змінює поведінку моделі: формат, тон, вузьку навичку. Свіжі дані, цитування і права доступу природно дає retrieval під час запиту, а не ваги моделі.
why.en: Fine-tuning changes the model's behaviour: format, tone, a narrow skill. Fresh data, citations and access control come naturally from retrieval at request time, not from model weights.

#### 2

uk: Що робить `add_generation_prompt=True` в `apply_chat_template`?
en: What does `add_generation_prompt=True` do in `apply_chat_template`?

- [ ] uk: Додає system prompt за замовчуванням з шаблону, якщо його не передали
  en: Adds the default system prompt from the template when none is given
- [ ] uk: Вмикає генерацію EOS у кінці відповіді
  en: Turns on EOS generation at the end of the reply
- [ ] uk: Обрізає найстаріші ходи історії, щоб вона влізла в context window
  en: Trims the oldest turns of the history so it fits the context window
- [x] uk: Додає заголовок ходу асистента, з якого модель почне відповідь
  en: Appends the assistant turn header the model starts answering from

why.uk: Прапорець потрібен на inference, щоб prompt закінчувався початком ходу асистента. Для навчальних прикладів з готовою відповіддю його не додають, інакше в кінці зʼявиться зайвий порожній заголовок асистента.
why.en: The flag is for inference, so the prompt ends with the start of the assistant turn. Training examples that already contain the answer do not use it, or an extra empty assistant header is appended at the end.

#### 3

uk: Навіщо в SFT маскувати loss на токенах system і user?
en: Why mask the loss on system and user tokens in SFT?

- [x] uk: Щоб модель вчилася генерувати відповіді, а не відтворювати запити
  en: So the model learns to generate answers, not to reproduce requests
- [ ] uk: Щоб скоротити кількість токенів, що проходять через модель
  en: To cut the number of tokens that pass through the model
- [ ] uk: Щоб модель узагалі не бачила запитів користувачів під час навчання
  en: So the model never sees the users' requests at any point during training
- [ ] uk: Бо токени користувача не мають ids у словнику моделі
  en: Because user tokens have no ids in the model's vocabulary

why.uk: Модель усе одно бачить увесь діалог як контекст, але градієнт іде лише від токенів відповіді. Так вона не витрачає ємність на імітацію запитів.
why.en: The model still sees the whole dialogue as context, but the gradient comes only from answer tokens. That way it spends no capacity on imitating requests.

#### 4

uk: У прикладах для SFT відповіді не закінчуються EOS або end-of-turn токеном. Що станеться після навчання?
en: In the SFT examples the replies do not end with an EOS or end-of-turn token. What happens after training?

- [ ] uk: Навчання впаде з помилкою tokenizer
  en: Training fails with a tokenizer error
- [ ] uk: Модель почне давати помітно коротші відповіді
  en: The model starts giving noticeably shorter replies
- [x] uk: Модель погано зупиняється і генерує зайвий текст
  en: The model stops poorly and generates extra text
- [ ] uk: Нічого: EOS однаково додасть сам inference-сервер
  en: Nothing: the inference server adds the EOS itself anyway

why.uk: Модель вчиться зупинятися лише тоді, коли бачить у labels токен завершення. Без нього вона продовжує писати, вигадує наступні ходи або доходить до ліміту токенів.
why.en: The model learns to stop only when it sees the end token in the labels. Without it, it keeps writing, invents further turns or runs into the token limit.

#### 5

uk: Що таке packing у контексті SFT?
en: What is packing in the context of SFT?

- [ ] uk: Стиснення прикладів gzip перед передачею на GPU
  en: Compressing examples with gzip before sending them to the GPU
- [ ] uk: Ділення довгих прикладів на кілька частин з перекриттям між ними
  en: Splitting long examples into several overlapping parts
- [ ] uk: Сортування прикладів за довжиною в межах batch, щоб зменшити padding
  en: Sorting examples by length within a batch to cut padding
- [x] uk: Склеювання кількох коротких прикладів в одну послідовність
  en: Joining several short examples into one sequence

why.uk: Packing заповнює послідовність до `max_length` кількома прикладами замість padding, тож менше обчислень іде на порожні токени. Важливо, щоб приклади не бачили один одного через attention.
why.en: Packing fills a sequence up to `max_length` with several examples instead of padding, so less compute is spent on empty tokens. It matters that examples do not see each other through attention.

#### 6

uk: Навіщо робити decontamination train-набору відносно eval-набору?
en: Why decontaminate the training set against the eval set?

- [x] uk: Щоб метрики на eval не завищувалися через запамʼятовування
  en: So eval metrics are not inflated by memorisation
- [ ] uk: Щоб прибрати з train токсичний, образливий і небезпечний контент
  en: To remove toxic, offensive and harmful content from train
- [ ] uk: Щоб зменшити розмір train і прискорити навчання
  en: To shrink train and speed up training
- [ ] uk: Щоб train і eval мали однаковий розподіл тем і рівнів складності
  en: So train and eval have the same topic distribution and difficulty

why.uk: Якщо eval-приклади або їхні близькі копії потрапили в train, модель може просто їх памʼятати, і метрика переоцінить якість на нових даних.
why.en: If eval examples or near copies of them get into train, the model can simply memorise them and the metric overstates quality on new data.

### Quiz: advanced

#### 1

uk: Треба навчити модель формату і стилю відповідей підтримки. Є 30000 відповідей, згенерованих сильнішою моделлю без перевірки, і 1000 відповідей, перевірених експертами. З чого почати?
en: You need to teach a model the format and style of support replies. There are 30000 replies generated by a stronger model without review and 1000 replies checked by experts. Where do you start?

- [ ] uk: З 30000: для SFT обсяг важливіший за якість прикладів
  en: With the 30000: for SFT volume matters more than example quality
- [ ] uk: Обʼєднати обидва набори без фільтрації, щоб покрити більше випадків
  en: Merge both sets without filtering to cover more cases
- [x] uk: З 1000 перевірених: якість і різноманітність важать більше за обсяг
  en: With the 1000 checked ones: quality and diversity matter more than volume
- [ ] uk: З 30000, але лише однієї епохи, щоб шум не встиг вплинути
  en: With the 30000 but only a single epoch, so the noise has no time to matter

why.uk: LIMA показала, що для формату і стилю достатньо порівняно невеликого якісного набору, а неперевірені дані переносять помилки вчителя в модель. Синтетичні дані можна додати згодом, після фільтрації й вимірювання ефекту.
why.en: LIMA showed that a fairly small high-quality set is enough for format and style, while unreviewed data carries the teacher's errors into the model. Synthetic data can be added later, after filtering and measuring its effect.

#### 2

uk: Ви дотренували base-модель без chat template, використавши власний формат діалогу. Як забезпечити правильну роботу в serving?
en: You fine-tuned a base model with no chat template using your own dialogue format. How do you make sure serving works correctly?

- [ ] uk: Нічого не робити: vLLM сам визначає потрібний template за архітектурою моделі
  en: Do nothing: vLLM infers the right template from the model architecture
- [x] uk: Зберегти template разом з tokenizer моделі і подавати запити саме ним
  en: Save the template with the model's tokenizer and serve requests with it
- [ ] uk: Навчати без template, щоб модель працювала з будь-яким форматом
  en: Train without a template so the model works with any format
- [ ] uk: На inference взяти template популярної instruct-моделі
  en: Use a popular instruct model's template at inference

why.uk: Модель знає лише той формат, на якому навчалася. Template, збережений у файлах tokenizer, підхоплюють `apply_chat_template` і inference-сервери, тож навчання і serving не розходяться.
why.en: The model knows only the format it was trained on. A template saved in the tokenizer files is picked up by `apply_chat_template` and inference servers, so training and serving do not diverge.

#### 3

uk: Після SFT довгі відповіді моделі часто обриваються посередині. У датасеті 15% прикладів довші за `max_length`, залишений за замовчуванням (1024 у TRL). Що сталося?
en: After SFT the model's long replies often break off midway. In the dataset 15% of examples are longer than `max_length`, left at its default (1024 in TRL). What happened?

- [ ] uk: Context window моделі замалий для таких відповідей
  en: The model's context window is too small for such replies
- [ ] uk: Learning rate завеликий для довгих прикладів
  en: The learning rate is too high for long examples
- [ ] uk: Packing склеїв довгі приклади з короткими й зламав структуру
  en: Packing glued long examples to short ones and broke their structure
- [x] uk: Обрізання прибрало кінці відповідей з EOS, і модель їх вивчила
  en: Truncation cut off reply endings with EOS, and the model learned that

why.uk: Обрізаний приклад учить модель обривати текст без завершення. Довгі приклади треба відфільтрувати або підняти `max_length`, а частку обрізаних перевіряти до навчання.
why.en: A truncated example teaches the model to cut text off without an ending. Long examples should be filtered out or `max_length` raised, and the truncated share checked before training.

#### 4

uk: Ви увімкнули packing, і якість на коротких діалогах впала. Перевірка показала, що в packed послідовностях токени бачать попередні приклади. Що виправити?
en: You enabled packing and quality on short dialogues dropped. A check showed that tokens in packed sequences attend to earlier examples. What do you fix?

- [x] uk: Packing з урахуванням меж прикладів через `position_ids`
  en: Packing that respects example boundaries via `position_ids`
- [ ] uk: Вимкнути маскування loss, щоб модель бачила весь контекст
  en: Turn off loss masking so the model sees the whole context
- [ ] uk: Збільшити `max_length`, щоб у кожну packed послідовність вміщалося більше прикладів
  en: Raise `max_length` so more examples fit in each packed sequence
- [ ] uk: Перемішати приклади всередині кожної packed послідовності
  en: Shuffle the examples inside each packed sequence

why.uk: Наївна конкатенація дає спільну causal mask на всю послідовність, тож приклад «бачить» чужі діалоги. Packing з `position_ids` для кожного прикладу і attention kernels, що їх враховують (наприклад, FlashAttention varlen), прибирає цей витік.
why.en: Naive concatenation shares one causal mask across the sequence, so an example "sees" other dialogues. Packing with per-example `position_ids` and attention kernels that respect them (for example, FlashAttention varlen) removes this leak.

## Skill: peft-lora

uk: PEFT: LoRA і QLoRA
en: PEFT: LoRA and QLoRA
requires: hf-transformers, gpu-fundamentals

### Description

uk: LoRA як low-rank оновлення `W + BA` до заморожених ваг: rank, `lora_alpha`, `target_modules` і кількість trainable параметрів. QLoRA з 4-bit NF4 базою, gradient checkpointing, оцінка памʼяті для full fine-tuning, LoRA та QLoRA, підбір learning rate, збереження і злиття адаптерів, а також порівняння дотренованої моделі з базовою, включно з catastrophic forgetting. Unsloth як спосіб пришвидшити LoRA і QLoRA та зменшити памʼять на одному GPU.
en: LoRA as a low-rank update `W + BA` to frozen weights: rank, `lora_alpha`, `target_modules` and the number of trainable parameters. QLoRA with a 4-bit NF4 base, gradient checkpointing, memory estimates for full fine-tuning, LoRA and QLoRA, learning rate choice, saving and merging adapters, and comparing the tuned model with the base, catastrophic forgetting included. Unsloth as a way to speed up LoRA and QLoRA and cut memory use on a single GPU.

### Sources

- [Hu et al.: LoRA, Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)
- [Dettmers et al.: QLoRA, Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314)
- [PEFT: LoRA](https://huggingface.co/docs/peft/package_reference/lora)
- [TRL: LoRA Without Regret](https://huggingface.co/docs/trl/lora_without_regret)
- [Biderman et al.: LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673)
- [EleutherAI lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)
- [Unsloth documentation](https://unsloth.ai/docs)

### Tasks

- uk: Обгорнути модель на 0.5-1.5B у `LoraConfig` з r 8, 16 і 64 для `target_modules` лише в attention та `"all-linear"`, вивести `print_trainable_parameters()` і звірити з ручним розрахунком для одного шару.
  en: Wrap a 0.5-1.5B model in `LoraConfig` with r 8, 16 and 64 for attention-only `target_modules` and for `"all-linear"`, print `print_trainable_parameters()` and check it against a hand calculation for one layer.
- uk: Провести SFT через `SFTTrainer` з `peft_config` на датасеті з навички «Дані для fine-tuning», логувати train і val loss в experiment tracker і порівняти розмір файлів адаптера з розміром базової моделі.
  en: Run SFT with `SFTTrainer` and a `peft_config` on the dataset from the "Fine-tuning data" skill, log train and val loss to an experiment tracker and compare the adapter's file size with the base model's.
- uk: Запустити QLoRA для моделі на 7-8B на одному GPU 24 GB (`BitsAndBytesConfig` з `nf4`, double quantization, compute dtype bf16, gradient checkpointing), записати пікову памʼять і час кроку та порівняти з LoRA на bf16 базі або зафіксувати OOM.
  en: Run QLoRA for a 7-8B model on a single 24 GB GPU (`BitsAndBytesConfig` with `nf4`, double quantization, bf16 compute dtype, gradient checkpointing), record peak memory and step time, and compare with LoRA on a bf16 base or record the OOM.
- uk: Перебрати learning rate (наприклад, 2e-5, 2e-4 і 1e-3) і rank (8 і 64) та порівняти val loss і метрику задачі на held-out наборі.
  en: Sweep the learning rate (for example, 2e-5, 2e-4 and 1e-3) and rank (8 and 64) and compare val loss and the task metric on a held-out set.
- uk: Злити адаптер з bf16 версією базової моделі через `merge_and_unload()` і перевірити на 20 prompts, що logits злитої і незлитої моделі збігаються в межах допуску.
  en: Merge the adapter into a bf16 copy of the base model with `merge_and_unload()` and check on 20 prompts that the merged and unmerged models' logits match within tolerance.
- uk: Порівняти базову модель з few-shot prompt і дотреновану на held-out наборі задачі, а через lm-evaluation-harness (наприклад, IFEval або MMLU) виміряти, скільки загальних здібностей втрачено.
  en: Compare the base model with a few-shot prompt and the tuned model on the task's held-out set, and use lm-evaluation-harness (for example, IFEval or MMLU) to measure how much general ability was lost.
- uk: Повторити QLoRA-запуск через Unsloth (`FastLanguageModel`) з тими самими даними й гіперпараметрами і порівняти пікову памʼять, час кроку та val loss зі стандартним PEFT + TRL.
  en: Repeat the QLoRA run with Unsloth (`FastLanguageModel`) on the same data and hyperparameters, and compare peak memory, step time and val loss with the standard PEFT + TRL setup.

### Project

uk: Дотренована через QLoRA модель для вузької задачі (наприклад, витяг полів з листів у JSON): (1) скрипт навчання з конфігом відтворюється одним запуском на GPU 24 GB, а run з гіперпараметрами і кривими loss збережено в experiment tracker; (2) звіт порівнює базову модель з prompt, дотреновану модель і API-модель на 200+ held-out прикладах за метрикою задачі; (3) зміна результату на загальному бенчмарку з lm-evaluation-harness виміряна і задокументована; (4) адаптер опубліковано окремо від бази, і він запускається в inference-сервері як LoRA або у злитому вигляді.
en: A model tuned with QLoRA for a narrow task (for example, extracting fields from emails into JSON): (1) the training script with its config reproduces in one run on a 24 GB GPU, and the run with hyperparameters and loss curves is stored in an experiment tracker; (2) a report compares the prompted base model, the tuned model and an API model on 200+ held-out examples using the task metric; (3) the change on a general benchmark from lm-evaluation-harness is measured and documented; (4) the adapter is published separately from the base and runs in an inference server as a LoRA or merged.

### Quiz: basic

#### 1

uk: Що саме навчається в LoRA?
en: What exactly is trained in LoRA?

- [ ] uk: Усі ваги моделі, але з набагато меншим learning rate, ніж зазвичай
  en: All of the model's weights, only with a much lower learning rate than usual
- [ ] uk: Лише `lm_head` поверх замороженої моделі разом з embeddings
  en: Only `lm_head` on top of the frozen model, plus the embeddings
- [ ] uk: Менша копія моделі з меншою кількістю шарів, дистильована з оригіналу
  en: A smaller copy of the model with fewer layers, distilled from the original
- [x] uk: Дві малі матриці на шар, чий добуток додається до ваги
  en: Two small matrices per layer whose product is added to the weight

why.uk: LoRA заморожує `W` і навчає `B` та `A` рангу r, так що оновлення дорівнює `BA`. Кількість trainable параметрів падає на порядки, а `lm_head` зазвичай не чіпають.
why.en: LoRA freezes `W` and trains `B` and `A` of rank r, so the update equals `BA`. The number of trainable parameters drops by orders of magnitude, and `lm_head` is usually left alone.

#### 2

uk: Що дає збільшення rank `r` у LoRA?
en: What does increasing the LoRA rank `r` give you?

- [ ] uk: Менший файл адаптера на диску і швидше завантаження
  en: A smaller adapter file on disk and faster loading
- [x] uk: Більше trainable параметрів і ємності оновлення
  en: More trainable parameters and update capacity
- [ ] uk: Швидший inference після злиття адаптера з базовою моделлю
  en: Faster inference after merging the adapter into the base
- [ ] uk: Менше памʼяті під активації на кожному кроці навчання
  en: Less memory for activations during each training step

why.uk: Кількість параметрів адаптера росте лінійно з r, а з нею і здатність вивчити складніше оновлення. Після злиття розмір матриць той самий, тож швидкість inference не змінюється.
why.en: The adapter's parameter count grows linearly with r, and so does its ability to learn a more complex update. After merging the matrix shapes are unchanged, so inference speed stays the same.

#### 3

uk: Що відрізняє QLoRA від звичайної LoRA?
en: What distinguishes QLoRA from plain LoRA?

- [ ] uk: Адаптери навчаються в 4-bit NF4, а базова модель лишається в bf16
  en: Adapters train in 4-bit NF4 while the base model stays in bf16
- [ ] uk: Модель квантизується після навчання, щоб пришвидшити inference
  en: The model is quantized after training to make inference faster
- [x] uk: База заморожена в 4-bit NF4, а адаптери навчаються у bf16
  en: The base is frozen in 4-bit NF4 while adapters train in bf16
- [ ] uk: Градієнти зберігаються в 4-bit для економії памʼяті
  en: Gradients are stored in 4-bit to save memory

why.uk: QLoRA тримає ваги бази у 4-bit NF4 (з double quantization), розпаковуючи їх для обчислень у bf16, а градієнти йдуть лише в адаптери вищої точності. Так модель на 7-8B вміщається для навчання в один споживчий GPU.
why.en: QLoRA keeps base weights in 4-bit NF4 (with double quantization), dequantizing them to bf16 for compute, and gradients flow only into higher-precision adapters. That is how a 7-8B model fits on a single consumer GPU for training.

#### 4

uk: Що робить gradient checkpointing?
en: What does gradient checkpointing do?

- [x] uk: Зберігає менше активацій і перераховує їх під час backward
  en: Keeps fewer activations and recomputes them during backward
- [ ] uk: Зберігає checkpoint моделі на диск кожні N кроків, щоб звільнити GPU
  en: Saves a model checkpoint to disk every N steps to free GPU memory
- [ ] uk: Обрізає завеликі градієнти до заданої норми, економлячи памʼять активацій
  en: Clips oversized gradients to a set norm to save activation memory
- [ ] uk: Пропускає оновлення ваг, коли градієнт надто малий для помітного ефекту
  en: Skips weight updates whenever the gradient is too small to matter

why.uk: Це обмін обчислень на памʼять: активації частини шарів не зберігаються, а рахуються вдруге в backward. Крок стає повільнішим, зате вміщаються довші послідовності або більший batch.
why.en: It trades compute for memory: activations of some layers are not stored but recomputed in backward. Steps get slower, but longer sequences or a larger batch fit.

#### 5

uk: Яку роль відіграє `lora_alpha`?
en: What role does `lora_alpha` play?

- [ ] uk: Задає learning rate лише для матриць адаптера
  en: Sets the learning rate for the adapter matrices only
- [ ] uk: Визначає частку шарів моделі, до яких додають адаптери
  en: Sets the share of model layers that get adapters
- [x] uk: Масштабує оновлення з множником `lora_alpha / r`
  en: Scales the update by a factor of `lora_alpha / r`
- [ ] uk: Задає ймовірність dropout у матрицях адаптера
  en: Sets the dropout probability in the adapter matrices

why.uk: Оновлення `BA` множиться на `lora_alpha / r` (або на `lora_alpha / sqrt(r)` з rsLoRA). Dropout задає окремий `lora_dropout`, а шари обирають через `target_modules`.
why.en: The update `BA` is multiplied by `lora_alpha / r` (or by `lora_alpha / sqrt(r)` with rsLoRA). Dropout is the separate `lora_dropout`, and layers are chosen with `target_modules`.

#### 6

uk: Чому LoRA-адаптери зручно зберігати і поширювати?
en: Why are LoRA adapters convenient to store and distribute?

- [ ] uk: Адаптер містить усі ваги моделі у стиснутому вигляді
  en: An adapter holds all model weights in compressed form
- [x] uk: Адаптер займає мегабайти, а база спільна для всіх варіантів
  en: An adapter takes megabytes, and the base is shared by all variants
- [ ] uk: Адаптер підходить до будь-якої моделі будь-якого розміру
  en: An adapter fits any model of any size
- [ ] uk: Адаптеру не потрібен tokenizer, бо він вбудований у ваги
  en: An adapter needs no tokenizer because it is built into the weights

why.uk: Адаптер — це лише матриці A і B для обраних шарів, тож він важить мегабайти, а не гігабайти. Він привʼязаний до конкретної базової моделі і використовує її tokenizer.
why.en: An adapter is just the A and B matrices for the chosen layers, so it weighs megabytes, not gigabytes. It is tied to one specific base model and uses its tokenizer.

### Quiz: advanced

#### 1

uk: Чому full fine-tuning моделі на 8B з AdamW у mixed precision не вміщається в один GPU на 80 GB, а QLoRA тієї ж моделі вміщається в 24 GB?
en: Why does full fine-tuning of an 8B model with AdamW in mixed precision not fit on one 80 GB GPU, while QLoRA of the same model fits in 24 GB?

- [ ] uk: Активації моделі на 8B завжди займають понад 80 GB
  en: Activations of an 8B model always take over 80 GB
- [x] uk: Ваги, градієнти і стани AdamW займають близько 16 байтів на параметр
  en: Weights, gradients and AdamW states take about 16 bytes per parameter
- [ ] uk: Full fine-tuning потребує fp32 для всіх обчислень forward і backward
  en: Full fine-tuning needs fp32 for every forward and backward computation
- [ ] uk: AdamW тримає копію всіх batch даних на GPU
  en: AdamW keeps a copy of every data batch on the GPU

why.uk: bf16 ваги (2) + градієнти (2) + fp32 master weights (4) + два моменти AdamW (8) дають близько 16 байтів, тобто понад 120 GB для 8B ще до активацій. У QLoRA база займає близько 0.5 байта на параметр, а градієнти і стани оптимізатора є лише в адаптерів.
why.en: bf16 weights (2) + gradients (2) + fp32 master weights (4) + two AdamW moments (8) come to about 16 bytes, over 120 GB for 8B before activations. In QLoRA the base takes about 0.5 bytes per parameter, and gradients and optimizer states exist only for the adapters.

#### 2

uk: Ви навчили QLoRA-адаптер і хочете віддати в serving одну злиту модель. Як це правильно зробити?
en: You trained a QLoRA adapter and want to ship one merged model to serving. What is the right way?

- [x] uk: Злити з bf16 копією бази, а квантизувати результат окремо
  en: Merge into a bf16 copy of the base, then quantize separately
- [ ] uk: Злити адаптер безпосередньо в 4-bit базу, на якій він навчався
  en: Merge the adapter straight into the 4-bit base it was trained on
- [ ] uk: Віддати лише адаптер, бо QLoRA-адаптери злити неможливо
  en: Ship only the adapter, because QLoRA adapters cannot be merged
- [ ] uk: Квантизувати адаптер у 4-bit і додати його до ваг бази
  en: Quantize the adapter to 4-bit and add it to the base weights

why.uk: Додавання оновлення до 4-bit ваг вимагає повторного округлення і вносить помилку. Злиття у bf16 копію бази дає точну модель, яку потім можна квантизувати відкаліброваним методом або обслуговувати з незлитим адаптером.
why.en: Adding the update to 4-bit weights requires re-rounding and introduces error. Merging into a bf16 copy of the base gives an exact model that can then be quantized with a calibrated method, or the adapter can be served unmerged.

#### 3

uk: Команда хоче донавчити модель на 20B токенів коду нової мови програмування. Чого очікувати від LoRA з малим rank порівняно з full fine-tuning?
en: A team wants to continue training a model on 20B tokens of code in a new programming language. What should they expect from low-rank LoRA compared with full fine-tuning?

- [ ] uk: Такої самої якості, бо LoRA математично еквівалентна full fine-tuning
  en: The same quality, because LoRA is mathematically equivalent to full fine-tuning
- [ ] uk: Кращої якості, бо low-rank оновлення краще узагальнює на нових даних
  en: Better quality, because a low-rank update generalises better on new data
- [ ] uk: Гіршого збереження загальних здібностей, ніж у full fine-tuning
  en: Worse retention of general abilities than full fine-tuning
- [x] uk: Засвоєння меншої частки нового, хоча й меншого забування старого
  en: Learning less of the new material, while forgetting less of the old

why.uk: На великих обсягах нових знань low-rank адаптер упирається в ємність і відстає від full fine-tuning, але менше псує загальні здібності. На типових post-training датасетах LoRA на всіх лінійних шарах зазвичай майже не поступається.
why.en: On large volumes of new knowledge a low-rank adapter runs out of capacity and trails full fine-tuning, but damages general abilities less. On typical post-training datasets LoRA on all linear layers usually comes close.

#### 4

uk: Після SFT метрика на вашій задачі зросла на 12 пунктів, але модель гірше виконує загальні інструкції, і результат на IFEval упав. Що робити першим?
en: After SFT your task metric rose by 12 points, but the model follows general instructions worse and its IFEval score dropped. What do you do first?

- [ ] uk: Збільшити rank, щоб адаптер мав більше ємності одночасно для обох задач
  en: Raise the rank to give the adapter more capacity for both tasks at once
- [ ] uk: Прибрати IFEval з eval, бо він не вимірює цільову задачу
  en: Drop IFEval from the eval because it does not measure the target task
- [x] uk: Домішати загальні дані, зменшити епохи чи lr і стежити за обома eval
  en: Mix in general data, cut epochs or lr, and track both evals
- [ ] uk: Продовжити навчання ще на кілька епох, поки загальні метрики не відновляться
  en: Train for several more epochs until the general metrics recover on their own

why.uk: Це catastrophic forgetting від надто сильного зсуву на вузьких даних. Домішування загальних instruction-даних, коротше навчання і менший learning rate зменшують його, а обидва eval показують компроміс.
why.en: This is catastrophic forgetting from too strong a shift towards narrow data. Mixing in general instruction data, shorter training and a lower learning rate reduce it, and the two evals show the trade-off.

## Skill: preference-tuning

uk: Preference tuning (DPO та споріднені методи)
en: Preference tuning (DPO and related methods)
requires: peft-lora, fine-tuning-data, llm-as-judge

### Description

uk: Навчання на парах «краща / гірша відповідь»: формат `prompt`, `chosen`, `rejected`, RLHF з reward model проти DPO, роль reference model і параметра `beta`, метрики `rewards/margins` та `rewards/accuracies`. KTO для непарного feedback, GRPO з перевірюваними reward-функціями, а також reward hacking, length bias і оцінка через pairwise win rate.
en: Training on "better / worse answer" pairs: the `prompt`, `chosen`, `rejected` format, RLHF with a reward model versus DPO, the role of the reference model and the `beta` parameter, the `rewards/margins` and `rewards/accuracies` metrics. KTO for unpaired feedback, GRPO with verifiable reward functions, plus reward hacking, length bias and evaluation through pairwise win rate.

### Sources

- [Rafailov et al.: Direct Preference Optimization](https://arxiv.org/abs/2305.18290)
- [Ouyang et al.: Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155)
- [TRL: DPO Trainer](https://huggingface.co/docs/trl/dpo_trainer)
- [Ethayarajh et al.: KTO, Model Alignment as Prospect Theoretic Optimization](https://arxiv.org/abs/2402.01306)
- [TRL: KTO Trainer](https://huggingface.co/docs/trl/kto_trainer)
- [TRL: GRPO Trainer](https://huggingface.co/docs/trl/grpo_trainer)

### Tasks

- uk: Завантажити `trl-lib/ultrafeedback_binarized`, розібрати формат `prompt`/`chosen`/`rejected` у conversational вигляді і перетворити власні дані в той самий формат з валідацією.
  en: Load `trl-lib/ultrafeedback_binarized`, study the conversational `prompt`/`chosen`/`rejected` format and convert your own data into the same format with validation.
- uk: Згенерувати 4 відповіді своєї SFT-моделі на кожен з 300 prompts, оцінити їх правилом або judge, скласти пари «найкраща / найгірша» і відкинути пари з нічиєю.
  en: Generate 4 replies from your SFT model for each of 300 prompts, score them with a rule or a judge, build "best / worst" pairs and drop tied pairs.
- uk: Навчити DPO з LoRA поверх SFT-моделі через `DPOTrainer` з `beta` 0.05, 0.1 і 0.5 та порівняти `rewards/margins`, `rewards/accuracies` і якість на held-out prompts.
  en: Train DPO with LoRA on top of the SFT model via `DPOTrainer` with `beta` 0.05, 0.1 and 0.5, and compare `rewards/margins`, `rewards/accuracies` and quality on held-out prompts.
- uk: Порахувати середню довжину відповідей до і після DPO та pairwise win rate проти SFT-моделі через judge з перестановкою позицій, а окремо — win rate на парах схожої довжини.
  en: Measure the average reply length before and after DPO and the pairwise win rate against the SFT model with a position-swapped judge, and separately the win rate on pairs of similar length.
- uk: Перетворити thumbs up/down з логів (або симульовані оцінки) у непарний формат, навчити KTO і порівняти результат з DPO на тих самих prompts.
  en: Turn thumbs up/down from logs (or simulated ratings) into the unpaired format, train KTO and compare the result with DPO on the same prompts.
- uk: Навчити малу модель через `GRPOTrainer` з reward-функцією, що перевіряє валідність JSON і правильність полів, і побудувати графіки середнього reward та частки валідних відповідей.
  en: Train a small model with `GRPOTrainer` using a reward function that checks JSON validity and field correctness, and plot the mean reward and the share of valid replies.

### Project

uk: Покращення SFT-моделі через preference tuning: (1) pipeline збирає on-policy пари з відповідей SFT-моделі і зберігає їх як версіонований датасет; (2) DPO-адаптер навчається одним скриптом, а run з `beta`, reward-метриками і кривими збережено в experiment tracker; (3) звіт містить pairwise win rate проти SFT з bootstrap confidence interval і зміну середньої довжини відповідей; (4) регресійний набір перевіряє, що частка відмов і валідність формату не погіршилися.
en: Improving an SFT model with preference tuning: (1) a pipeline collects on-policy pairs from the SFT model's replies and stores them as a versioned dataset; (2) the DPO adapter trains with one script, and the run with `beta`, reward metrics and curves is stored in an experiment tracker; (3) a report gives the pairwise win rate against SFT with a bootstrap confidence interval and the change in average reply length; (4) a regression set checks that the refusal rate and format validity did not get worse.

### Quiz: basic

#### 1

uk: Як виглядає запис у датасеті для DPO?
en: What does a record in a DPO dataset look like?

- [x] uk: `prompt` з кращою (`chosen`) і гіршою (`rejected`) відповіддю
  en: A `prompt` with a better (`chosen`) and a worse (`rejected`) reply
- [ ] uk: `prompt` з еталонною відповіддю і числовою оцінкою від 1 до 10
  en: A `prompt` with a reference reply and a numeric score from 1 to 10
- [ ] uk: Лише `chosen` відповіді, а `rejected` генеруються під час навчання
  en: Only `chosen` replies, while `rejected` ones are generated during training
- [ ] uk: Два різні `prompt` з однаковою відповіддю на обидва
  en: Two different `prompt`s with the same reply to both

why.uk: DPO вчиться на порівняннях: для одного prompt є відповідь, якій віддали перевагу, і відхилена. Абсолютні оцінки і генерація під час навчання притаманні іншим методам.
why.en: DPO learns from comparisons: for one prompt there is a preferred reply and a rejected one. Absolute scores and generation during training belong to other methods.

#### 2

uk: Що DPO прибирає з класичного RLHF-pipeline з PPO?
en: What does DPO remove from the classic RLHF pipeline with PPO?

- [ ] uk: Reference model і будь-яке обмеження відходу моделі від неї
  en: The reference model and any limit on how far the policy can drift
- [ ] uk: Потребу в даних з людськими перевагами
  en: The need for human preference data
- [x] uk: Окрему reward model і online RL з генерацією під час навчання
  en: A separate reward model and online RL with generation during training
- [ ] uk: Етап SFT перед навчанням на перевагах
  en: The SFT stage before preference training

why.uk: DPO виводить loss, що напряму оптимізує ту саму ціль на парах переваг без явної reward model і без семплінгу. Reference model і дані переваг лишаються, а SFT перед DPO зазвичай теж роблять.
why.en: DPO derives a loss that directly optimises the same objective on preference pairs without an explicit reward model and without sampling. The reference model and preference data remain, and SFT before DPO is usually still done.

#### 3

uk: Як параметр `beta` впливає на DPO?
en: How does the `beta` parameter affect DPO?

- [ ] uk: Більше `beta` — швидше зростає learning rate
  en: Higher `beta` makes the learning rate ramp up faster
- [x] uk: Більше `beta` — модель сильніше тримається reference
  en: Higher `beta` keeps the model closer to the reference
- [ ] uk: `beta` задає частку пар, що потрапляють у batch
  en: `beta` sets the share of pairs that go into a batch
- [ ] uk: Більше `beta` — довші відповіді наприкінці навчання
  en: Higher `beta` gives longer replies after training

why.uk: `beta` відповідає силі KL-обмеження: з більшим значенням модель менше відходить від reference, з меншим — агресивніше підлаштовується під пари. Типові значення в межах 0.01-0.5.
why.en: `beta` corresponds to the strength of the KL constraint: with a larger value the model drifts less from the reference, with a smaller one it fits the pairs more aggressively. Typical values lie in the 0.01-0.5 range.

#### 4

uk: Навіщо DPO потрібна reference model?
en: Why does DPO need a reference model?

- [ ] uk: Вона на льоту генерує `rejected` відповіді під час навчання
  en: It generates the `rejected` replies on the fly during training
- [ ] uk: Вона оцінює пари і відкидає шумні приклади перед кожною епохою
  en: It scores the pairs and discards noisy examples before each epoch
- [ ] uk: Її ваги оновлюються разом з моделлю, щоб навчання було стабільним
  en: Its weights are updated together with the model to keep training stable
- [x] uk: Implicit reward рахується відносно її ймовірностей
  en: The implicit reward is computed relative to its probabilities

why.uk: Implicit reward у DPO — це `beta`, помножена на log відношення ймовірностей відповіді в моделі, що навчається, і в замороженій reference. З LoRA reference часто отримують просто вимкненням адаптера.
why.en: The DPO implicit reward is `beta` times the log ratio of a reply's probability under the trained model and under the frozen reference. With LoRA the reference is often obtained by simply disabling the adapter.

#### 5

uk: Які дані потрібні для KTO?
en: What data does KTO need?

- [x] uk: Окремі оцінки «добре / погано» без пар до того самого prompt
  en: Separate "good / bad" labels without pairs for the same prompt
- [ ] uk: Ранжовані списки з трьох і більше різних відповідей на кожен prompt
  en: Ranked lists of three or more different replies for each prompt
- [ ] uk: Числові reward для кожного токена від окремо навченої reward model
  en: Numeric per-token rewards produced by a separately trained reward model
- [ ] uk: Повні багатоходові діалоги без жодних оцінок і міток якості взагалі
  en: Full multi-turn dialogues with no quality labels or scores of any kind

why.uk: KTO працює з непарним бінарним сигналом, як-от thumbs up/down у продукті, тож не потрібно збирати дві відповіді на один prompt.
why.en: KTO works with an unpaired binary signal, such as in-product thumbs up/down, so there is no need to collect two replies to one prompt.

#### 6

uk: Чому DPO зазвичай запускають поверх SFT-моделі, а не прямо з base-моделі?
en: Why is DPO usually run on top of an SFT model rather than straight from the base model?

- [ ] uk: DPO не застосувати до base-моделі, бо в неї немає chat template
  en: DPO cannot run on a base model, as base models lack a chat template
- [ ] uk: SFT створює reward model, яка потрібна для DPO
  en: SFT produces the reward model that DPO needs
- [x] uk: Модель уже знає формат, тож пари ближчі до її власних відповідей
  en: The model already knows the format, so pairs are closer to its outputs
- [ ] uk: Без SFT неможливо завантажити reference model
  en: Without SFT the reference model cannot be loaded

why.uk: DPO уточнює вибір між відповідями, а не вчить формат з нуля. Якщо пари далекі від того, що модель генерує сама, сигнал слабшає, і навчання стає менш стабільним.
why.en: DPO refines the choice between replies rather than teaching the format from scratch. If the pairs are far from what the model generates itself, the signal weakens and training gets less stable.

### Quiz: advanced

#### 1

uk: Під час DPO `rewards/accuracies` швидко дійшла до 1.0, margins ростуть, але judge частіше обирає SFT-модель, а відповіді стали вдвічі довшими. Що відбувається і що робити?
en: During DPO `rewards/accuracies` quickly reached 1.0 and margins keep growing, but the judge now prefers the SFT model and replies have doubled in length. What is happening and what do you do?

- [ ] uk: Навчання ще не зійшлося; додати ще кілька епох, доки judge нарешті не погодиться
  en: Training has not converged yet; add more epochs until the judge finally agrees
- [ ] uk: Judge помиляється, бо reward-метрики вже ідеальні
  en: The judge is wrong, because the reward metrics are already perfect
- [ ] uk: Замало `rejected` прикладів; продублювати їх для балансу
  en: There are too few `rejected` examples; duplicate them for balance
- [x] uk: Модель експлуатує length bias: балансувати пари, підняти `beta`, менше кроків
  en: The model exploits length bias: balance pairs, raise `beta`, fewer steps

why.uk: Якщо `chosen` у даних систематично довші, найлегший спосіб збільшити margin — писати довше. Ідеальні reward-метрики на train означають overoptimization, а не якість; її показують незалежний eval і контроль довжини.
why.en: If `chosen` replies are systematically longer, the easiest way to grow the margin is to write more. Perfect train reward metrics signal overoptimization, not quality; an independent eval with length control shows the real picture.

#### 2

uk: Треба покращити генерацію SQL, і є набір задач з тестами, що перевіряють результат запиту. Який підхід природніший?
en: You need to improve SQL generation, and there is a task set with tests that check the query result. Which approach fits more naturally?

- [ ] uk: KTO на випадкових відповідях з оцінкою від judge
  en: KTO on random replies scored by a judge
- [ ] uk: DPO на парах відповідей сильнішої моделі з ретельною людською розміткою
  en: DPO on pairs of a stronger model's replies with careful human labels
- [x] uk: Online RL (наприклад, GRPO) з reward від виконання тестів
  en: Online RL (for example, GRPO) with a reward from running the tests
- [ ] uk: Reward model, навчена передбачати, якої довжини мають бути правильні відповіді
  en: A reward model trained to predict how long the correct replies should be

why.uk: Коли правильність перевіряється програмно, verifiable reward дає точний сигнал для власних відповідей моделі без розмітки. GRPO порівнює кілька відповідей на один prompt у групі й не потребує окремої value model.
why.en: When correctness is checked programmatically, a verifiable reward gives an exact signal on the model's own replies without labelling. GRPO compares several replies to one prompt within a group and needs no separate value model.

#### 3

uk: Ви взяли публічний preference-датасет з відповідями інших моделей, і DPO майже не покращує вашу модель. Що найімовірніше допоможе?
en: You took a public preference dataset with other models' replies, and DPO barely improves your model. What is most likely to help?

- [x] uk: Зібрати пари з відповідей власної моделі (on-policy) і розмітити їх
  en: Build pairs from your own model's replies (on-policy) and label them
- [ ] uk: Зменшити `beta` до нуля, щоб прибрати будь-яке обмеження
  en: Lower `beta` to zero to remove any constraint
- [ ] uk: Повністю прибрати reference model, щоб модель могла змінюватися вільніше
  en: Drop the reference model entirely so the model can change more freely
- [ ] uk: Поміняти місцями `chosen` і `rejected` у частині пар
  en: Swap `chosen` and `rejected` in some of the pairs

why.uk: Відповіді інших моделей мають низьку ймовірність під вашою моделлю, тож градієнт вчить розрізняти чужі тексти, а не виправляти власні помилки. On-policy пари цілять у те, що модель справді генерує.
why.en: Other models' replies have low probability under your model, so the gradient teaches it to tell foreign texts apart rather than fix its own mistakes. On-policy pairs target what the model actually generates.

#### 4

uk: Під час DPO log-ймовірності і `chosen`, і `rejected` відповідей падають, хоча margin росте. Як це інтерпретувати?
en: During DPO the log-probabilities of both `chosen` and `rejected` replies fall while the margin grows. How should this be read?

- [ ] uk: Це баг реалізації: у коректному DPO ймовірність `chosen` може лише зростати й ніколи не падає
  en: It is an implementation bug: in a correct DPO the `chosen` likelihood can only ever rise
- [x] uk: DPO оптимізує різницю, а не ймовірність `chosen`; допомагає SFT loss на `chosen`
  en: DPO optimises the gap, not the `chosen` likelihood; an SFT loss on `chosen` helps
- [ ] uk: Reference model оновлюється разом з моделлю, тому падають усі ймовірності
  en: The reference model updates with the model, so all probabilities fall
- [ ] uk: Модель забуває tokenizer, тож треба зменшити розмір словника
  en: The model is forgetting its tokenizer, so the vocabulary size must shrink

why.uk: Loss DPO залежить лише від різниці log-ratio, тому margin може рости, коли обидві ймовірності падають. Це веде до дивних відповідей поза розподілом; додатковий NLL-доданок на `chosen` (комбінація DPO і SFT loss) утримує їх.
why.en: The DPO loss depends only on the difference of log-ratios, so the margin can grow while both probabilities fall. This drifts towards odd out-of-distribution replies; an extra NLL term on `chosen` (combining DPO and SFT losses) holds them in place.
