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

- uk: Завантажити `Qwen/Qwen2.5-0.5B-Instruct` через `AutoModelForCausalLM.from_pretrained` з `dtype=torch.bfloat16` і `device_map="auto"` (на Mac піде на `mps`), згенерувати відповідь з власним `GenerationConfig` і з `model.generation_config`, та вивести таблицю відмінних параметрів (temperature, top_p, max_new_tokens, eos_token_id) і обидві відповіді.
  en: Load `Qwen/Qwen2.5-0.5B-Instruct` with `AutoModelForCausalLM.from_pretrained` using `dtype=torch.bfloat16` and `device_map="auto"` (on a Mac it goes to `mps`). Generate a reply with your own `GenerationConfig` and with `model.generation_config`, then print a table of the parameters that differ (temperature, top_p, max_new_tokens, eos_token_id) and both replies.
- uk: Згенерувати відповіді одним batch для 8 prompts різної довжини з right і left padding та показати, чому decoder-only моделі потрібен left padding разом з `attention_mask`.
  en: Generate replies in one batch for 8 prompts of different lengths with right and left padding and show why a decoder-only model needs left padding together with `attention_mask`.
- uk: Завантажити `HuggingFaceH4/ultrachat_200k` (split `train_sft`, перші 10k рядків), токенізувати tokenizer-ом з Task 1 через `map(batched=True, num_proc=4)`, відкинути приклади довші за 2048 токенів, надрукувати кількість до/після і зберегти PNG-гістограму довжин.
  en: Load `HuggingFaceH4/ultrachat_200k` (split `train_sft`, first 10k rows), tokenize it with the Task 1 tokenizer using `map(batched=True, num_proc=4)`, drop examples longer than 2048 tokens, print the counts before and after, and save a PNG histogram of the lengths.
- uk: Дотренувати `distilbert-base-uncased` на `ag_news` (5k train / 1k test, 2 епохи; MPS на Mac або безкоштовний Colab T4) через `Trainer` з `eval_strategy="epoch"`, `load_best_model_at_end` і `compute_metrics` з macro F1; надрукувати macro F1 на test.
  en: Fine-tune `distilbert-base-uncased` on `ag_news` (5k train / 1k test, 2 epochs; MPS on a Mac or a free Colab T4) with `Trainer` using `eval_strategy="epoch"`, `load_best_model_at_end` and a macro F1 `compute_metrics`, and print the test macro F1.
- uk: Зібрати batch через `DataCollatorForLanguageModeling(tokenizer, mlm=False)`, перевірити, що `labels` повторюють `input_ids`, а padding замінено на -100, і пояснити, що станеться з EOS, якщо `pad_token` дорівнює `eos_token`.
  en: Build a batch with `DataCollatorForLanguageModeling(tokenizer, mlm=False)`, check that `labels` repeat `input_ids` with padding replaced by -100, and explain what happens to EOS when `pad_token` equals `eos_token`.
- uk: Опублікувати класифікатор з Task 4 і його tokenizer у приватний репозиторій на Hub (потрібен безкоштовний акаунт HF і write token) з model card (дані, гіперпараметри, macro F1, обмеження), потім завантажити їх за commit hash через `revision` і перевірити, що передбачення на 5 прикладах збігаються з локальними.
  en: Publish the Task 4 classifier and its tokenizer to a private Hub repository (needs a free HF account and a write token) with a model card (data, hyperparameters, macro F1, limitations). Then load them by commit hash via `revision` and check that predictions on 5 examples match the local ones.

### Project

uk: Класифікатор звернень на дотренованій encoder-моделі (DistilBERT або ModernBERT) для мітки `category` (11 класів) датасету Bitext customer-support, з навчанням на MPS або безкоштовному Colab T4: (1) скрипт навчання на `Trainer` з конфігом у YAML при повторному запуску з тим самим seed відтворює macro F1 на test у межах 1 процентного пункту; (2) split датасету і модель версіоновані в приватних репозиторіях на Hub (безкоштовний акаунт HF), а inference завантажує модель за зафіксованою commit `revision`; (3) FastAPI endpoint робить batch inference з padding і повертає мітку з ймовірністю; (4) model card містить метрики на test split, опис даних і відомі обмеження.
en: A ticket classifier built on a fine-tuned encoder model (DistilBERT or ModernBERT) for the `category` label (11 classes) of the Bitext customer-support dataset, trained on MPS or a free Colab T4: (1) a `Trainer` training script with a YAML config reproduces test macro F1 within 1 percentage point when re-run with the same seed; (2) the dataset split and the model are versioned in private Hub repositories (a free HF account), and inference loads the model at a pinned commit `revision`; (3) a FastAPI endpoint does batch inference with padding and returns the label with its probability; (4) the model card holds test-split metrics, a description of the data and known limitations.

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

#### 7

uk: Модель на 1.5B параметрів завантажено з `dtype=torch.bfloat16`. Скільки приблизно памʼяті займають її ваги?
en: A 1.5B-parameter model is loaded with `dtype=torch.bfloat16`. Roughly how much memory do its weights take?

- [ ] ~1.5 GB
- [x] ~3 GB
- [ ] ~6 GB
- [ ] ~12 GB

why.uk: bf16 займає 2 байти на параметр: 1.5B × 2 B ≈ 3 GB. У fp32 було б удвічі більше, ~6 GB; activations і KV cache під час роботи додаються зверху.
why.en: bf16 takes 2 bytes per parameter: 1.5B × 2 B ≈ 3 GB. In fp32 it would be twice that, ~6 GB; activations and the KV cache come on top at runtime.

#### 8

uk: Ви викликаєте `model.generate(**inputs, do_sample=False, temperature=0.7)`. Що відбудеться?
en: You call `model.generate(**inputs, do_sample=False, temperature=0.7)`. What happens?

- [ ] uk: Буде sampling з temperature 0.7, а `do_sample` проігнорується
  en: Sampling runs with temperature 0.7 and `do_sample` is ignored
- [ ] uk: Генерація не почнеться через помилку несумісних параметрів
  en: Generation does not start because of an incompatible-parameters error
- [ ] uk: Temperature автоматично знизиться до 0, і sampling стане детермінованим
  en: Temperature drops to 0 automatically and sampling becomes deterministic
- [x] uk: Буде greedy decoding: temperature діє лише при sampling
  en: Greedy decoding runs: temperature only applies when sampling

why.uk: `do_sample=False` вмикає greedy decoding, де завжди береться найімовірніший токен, тож temperature не має на що впливати. Transformers лише попереджає про параметр, що не використовується.
why.en: `do_sample=False` selects greedy decoding, which always takes the most likely token, so temperature has nothing to affect. Transformers only warns about the unused parameter.

#### 9

uk: Prompt має 900 токенів. Чим відрізняється `generate(max_length=1000)` від `generate(max_new_tokens=1000)`?
en: A prompt is 900 tokens long. How does `generate(max_length=1000)` differ from `generate(max_new_tokens=1000)`?

- [x] uk: `max_length` враховує і prompt, тож нових токенів буде не більше 100
  en: `max_length` counts the prompt too, so there will be at most 100 new tokens
- [ ] uk: Нічим: обидва параметри обмежують лише кількість нових токенів
  en: No difference: both parameters limit only the number of new tokens
- [ ] uk: Навпаки: `max_new_tokens` враховує prompt, а `max_length` лише нові токени
  en: The reverse: `max_new_tokens` counts the prompt, `max_length` only new tokens
- [ ] uk: `max_length` обрізає prompt до 1000 токенів і на генерацію не впливає
  en: `max_length` truncates the prompt to 1000 tokens and does not affect generation

why.uk: `max_length` обмежує загальну довжину послідовності разом із prompt, а `max_new_tokens` рахує лише згенероване. Тому для prompts різної довжини зручніше `max_new_tokens`.
why.en: `max_length` caps the total sequence length including the prompt, while `max_new_tokens` counts only generated tokens. That is why `max_new_tokens` is handier for prompts of varying length.

#### 10

uk: Після `out = model.generate(**inputs)` ви робите `tokenizer.decode(out[0])` і бачите текст prompt перед відповіддю. Чому?
en: After `out = model.generate(**inputs)` you run `tokenizer.decode(out[0])` and see the prompt text before the answer. Why?

- [ ] uk: Модель повторює запит, бо не застосовано chat template
  en: The model repeats the request because no chat template was applied
- [ ] uk: `decode` додає вихідний текст, збережений у кеші tokenizer
  en: `decode` prepends the original input text stored in the tokenizer's cache
- [x] uk: `generate` повертає токени prompt разом з новими; їх треба відрізати
  en: `generate` returns the prompt tokens plus the new ones; slice them off
- [ ] uk: Через `add_generation_prompt=False` модель дублює питання у відповіді
  en: With `add_generation_prompt=False` the model echoes the question back

why.uk: Для decoder-only моделі вихід `generate` містить усю послідовність: prompt і продовження. Нові токени отримують як `out[:, inputs["input_ids"].shape[1]:]`.
why.en: For a decoder-only model the output of `generate` holds the whole sequence: the prompt and its continuation. The new tokens are `out[:, inputs["input_ids"].shape[1]:]`.

#### 11

uk: Що отримує функція `fn` у виклику `ds.map(fn, batched=True)` з бібліотеки `datasets`?
en: What does the function `fn` receive in `ds.map(fn, batched=True)` from the `datasets` library?

- [ ] uk: Один рядок як dict, але функція викликається паралельно для кожного рядка
  en: A single row as a dict, but the function is called in parallel for every row
- [ ] uk: pandas DataFrame з рядками поточного batch
  en: A pandas DataFrame with the rows of the current batch
- [ ] uk: Увесь датасет як одну Arrow-таблицю в оперативній памʼяті
  en: The whole dataset as a single Arrow table in RAM
- [x] uk: Dict, де кожній колонці відповідає список значень для batch рядків
  en: A dict that maps each column to a list of values for a batch of rows

why.uk: З `batched=True` функція працює з батчами (за замовчуванням по 1000 рядків) у вигляді dict списків, що добре пасує до швидкого tokenizer. Вона може навіть повернути іншу кількість рядків, ніж отримала.
why.en: With `batched=True` the function works on batches (1000 rows by default) as a dict of lists, which suits a fast tokenizer well. It may even return a different number of rows than it received.

#### 12

uk: `per_device_train_batch_size=4`, `gradient_accumulation_steps=8`, навчання на 2 GPU через DDP. Скільки прикладів припадає на один крок optimizer?
en: `per_device_train_batch_size=4`, `gradient_accumulation_steps=8`, training on 2 GPUs with DDP. How many examples go into one optimizer step?

- [ ] 32
- [x] 64
- [ ] 16
- [ ] 8

why.uk: Ефективний batch дорівнює 4 прикладам × 8 кроків накопичення × 2 GPU = 64. Від нього залежать learning rate і кількість кроків за епоху.
why.en: The effective batch is 4 examples × 8 accumulation steps × 2 GPUs = 64. The learning rate and the number of steps per epoch depend on it.

#### 13

uk: Чим `AutoModel.from_pretrained` відрізняється від `AutoModelForCausalLM.from_pretrained` для checkpoint на кшталт Llama?
en: How does `AutoModel.from_pretrained` differ from `AutoModelForCausalLM.from_pretrained` for a Llama-like checkpoint?

- [x] uk: Backbone без LM head: hidden states, а не logits
  en: The backbone without the LM head: hidden states, not logits
- [ ] uk: Ту саму модель з head, але завжди у fp32
  en: The same model with its head, but always in fp32
- [ ] uk: Лише config і tokenizer, без жодних ваг
  en: Only the config and the tokenizer, with no weights
- [ ] uk: `AutoModelForCausalLM` вимагає явно вказати клас архітектури
  en: `AutoModelForCausalLM` needs the architecture class named explicitly

why.uk: Обидва класи самі визначають архітектуру з `config.json`, але `AutoModel` створює лише базову модель. Для `generate` і loss мовного моделювання потрібна версія з LM head.
why.en: Both classes infer the architecture from `config.json`, but `AutoModel` builds only the base model. `generate` and the language-modeling loss need the version with the LM head.

#### 14

uk: `tokenizer(prompts, padding=True, return_tensors="pt")` падає з помилкою, що в tokenizer немає padding-токена. Яке типове виправлення?
en: `tokenizer(prompts, padding=True, return_tensors="pt")` fails with an error saying the tokenizer has no padding token. What is the usual fix?

- [ ] uk: Перейти на slow tokenizer через `use_fast=False`
  en: Switch to the slow tokenizer with `use_fast=False`
- [ ] uk: Передати `attention_mask=None`, щоб padding більше не був потрібен
  en: Pass `attention_mask=None` so that padding is no longer needed
- [x] uk: Задати `tokenizer.pad_token`, наприклад наявним спецтокеном
  en: Set `tokenizer.pad_token`, e.g. to an existing special token
- [ ] uk: Вимкнути `return_tensors` і склеїти списки в тензор вручну
  en: Drop `return_tensors` and stack the lists into a tensor by hand

why.uk: Багато decoder-only моделей постачаються без pad-токена, бо під час pretraining padding не використовували. Його призначають явно; якщо це EOS, треба стежити, щоб справжній EOS не маскувався в labels.
why.en: Many decoder-only models ship without a pad token because pretraining used no padding. You assign one explicitly; if it is EOS, make sure the real EOS is not masked in the labels.

#### 15

uk: Чому `DataCollatorWithPadding` зазвичай кращий для навчання, ніж `padding="max_length"` під час `map`?
en: Why is `DataCollatorWithPadding` usually better for training than `padding="max_length"` during `map`?

- [ ] uk: Він прибирає потребу в attention mask
  en: It removes the need for an attention mask
- [ ] uk: Він обрізає довгі приклади до середньої довжини в batch
  en: It truncates long examples to the batch's average length
- [ ] uk: Він додає padding зліва, що обовʼязково для навчання
  en: It pads on the left, which training requires
- [x] uk: Він доповнює batch лише до найдовшого прикладу в ньому
  en: It pads each batch only to its longest example

why.uk: Динамічний padding на рівні batch не витрачає обчислення на pad-токени до глобального максимуму. Attention mask при цьому, як і раніше, потрібна.
why.en: Dynamic per-batch padding does not spend compute on pad tokens up to a global maximum. The attention mask is still needed.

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

#### 5

uk: Fine-tuning з `max_length=8192` падає з OOM навіть при `per_device_train_batch_size=1`. Колега пропонує збільшити `gradient_accumulation_steps`. Ваша оцінка?
en: Fine-tuning with `max_length=8192` hits OOM even with `per_device_train_batch_size=1`. A colleague suggests raising `gradient_accumulation_steps`. Your assessment?

- [ ] uk: Допоможе: накопичення ділить кожну послідовність на частини
  en: It will help: accumulation splits each sequence into chunks
- [ ] uk: Обгорнути forward у `torch.no_grad()`, щоб не зберігати activations
  en: Wrap the forward pass in `torch.no_grad()` so activations are not kept
- [x] uk: Не допоможе; gradient checkpointing зменшить памʼять на activations
  en: It will not help; gradient checkpointing cuts activation memory
- [ ] uk: Знизити learning rate, бо OOM спричиняють завеликі градієнти
  en: Lower the learning rate, since large gradients cause the OOM

why.uk: Накопичення зменшує batch одного кроку, але не памʼять на одну довгу послідовність. Checkpointing перераховує activations у backward, обмінюючи памʼять на додаткові обчислення; `no_grad` просто вимкне навчання.
why.en: Accumulation shrinks the per-step batch, not the memory for one long sequence. Checkpointing recomputes activations in the backward pass, trading memory for extra compute; `no_grad` would simply disable training.

#### 6

uk: Eval-скрипт викликає `model.generate(**inputs, max_new_tokens=256)` без інших параметрів, і два запуски дають різні відповіді. Чому і що робити?
en: An eval script calls `model.generate(**inputs, max_new_tokens=256)` with no other parameters, and two runs give different answers. Why, and what do you do?

- [x] uk: Sampling увімкнено в `generation_config.json`; задати параметри явно
  en: Sampling is on in `generation_config.json`; set parameters explicitly
- [ ] uk: Left padding додає випадковий шум у logits; перейти на right padding
  en: Left padding adds random noise to the logits; switch to right padding
- [ ] uk: KV cache недетермінований за своєю природою; вимкнути `use_cache`
  en: The KV cache is inherently non-deterministic; turn off `use_cache`
- [ ] uk: `generate` завжди робить sampling; натомість передати `temperature=0`
  en: `generate` always samples by default; pass `temperature=0` instead

why.uk: Без явних параметрів `generate` бере значення з `generation_config.json` моделі, де instruct-моделі часто мають `do_sample=True` і свої temperature та `top_p`. Для відтворюваного eval параметри задають явно, наприклад `do_sample=False`.
why.en: Without explicit parameters `generate` takes values from the model's `generation_config.json`, where instruct models often set `do_sample=True` with their own temperature and `top_p`. For a reproducible eval set them explicitly, for example `do_sample=False`.

#### 7

uk: Модель на 70B у bf16 завантажено з `device_map="auto"` на 4 GPU для сервісу з великим трафіком. Throughput низький, а GPU здебільшого простоюють. Чому?
en: A 70B model in bf16 is loaded with `device_map="auto"` on 4 GPUs for a high-traffic service. Throughput is low and the GPUs are mostly idle. Why?

- [ ] uk: `device_map="auto"` копіює всю модель на кожен GPU, і памʼять GPU постійно переповнюється
  en: `device_map="auto"` copies the whole model to every GPU, and GPU memory keeps overflowing
- [ ] uk: bf16 не працює між пристроями, тому ваги конвертуються у fp32 на кожному кроці
  en: bf16 does not work across devices, so weights are converted to fp32 at every step
- [ ] uk: Усі GPU ділять один спільний CUDA stream, тому кожен kernel чекає на попередній
  en: All GPUs share a single CUDA stream, so every kernel waits for the previous one
- [x] uk: Шари розкладено послідовно, тож одночасно працює один GPU; потрібен tensor parallelism
  en: Layers are split sequentially, so one GPU works at a time; tensor parallelism is needed

why.uk: `device_map="auto"` розміщує модель так, щоб вона влізла, але запит проходить GPU по черзі. Для serving беруть рушій з tensor parallelism і continuous batching, як-от vLLM або SGLang.
why.en: `device_map="auto"` places the model so it fits, but a request passes through the GPUs one after another. For serving use an engine with tensor parallelism and continuous batching, such as vLLM or SGLang.

#### 8

uk: Власний collator токенізує `example["text"]`, але в `Trainer` отримує `KeyError` на колонці `text`, хоча в датасеті така колонка є. У чому причина?
en: A custom collator tokenizes `example["text"]`, but inside `Trainer` it gets a `KeyError` on the `text` column, although the dataset has that column. What is the cause?

- [ ] uk: `Trainer` перетворює датасет на streaming і мовчки відкидає рядкові колонки
  en: `Trainer` turns the dataset into streaming and silently discards string columns
- [x] uk: `remove_unused_columns=True` прибирає колонки, яких немає у `forward`
  en: `remove_unused_columns=True` drops columns not in the model's `forward`
- [ ] uk: Arrow зберігає рядки в бінарному вигляді, і collator їх не бачить
  en: Arrow stores strings in binary form, so the collator cannot see them
- [ ] uk: Collator викликається раніше, ніж датасет встигає завантажитися
  en: The collator is called before the dataset has finished loading

why.uk: За замовчуванням `Trainer` лишає тільки колонки, що збігаються з аргументами `forward`, тож сирий текст зникає до collator. Виправлення: `remove_unused_columns=False` або токенізація заздалегідь через `map`.
why.en: By default `Trainer` keeps only the columns that match the `forward` arguments, so the raw text is gone before the collator. The fix is `remove_unused_columns=False` or tokenizing beforehand with `map`.

#### 9

uk: Задачу витіснили на кроці 6000 з 10000. Є лише папка `save_pretrained` з кроку 6000, а не `checkpoint-6000` від `Trainer`. Що втрачається, якщо продовжити з цих ваг?
en: A job is preempted at step 6000 of 10000. You have only a `save_pretrained` folder from step 6000, not the `Trainer` `checkpoint-6000` directory. What is lost if you continue from these weights?

- [x] uk: Стан optimizer і scheduler: моменти Adam і графік LR почнуться знову
  en: Optimizer and scheduler state: Adam moments and the LR schedule restart
- [ ] uk: Нічого: збережені ваги моделі і є повним станом навчання
  en: Nothing: the saved model weights are the full training state
- [ ] uk: Лише tokenizer, який і так завантажиться з Hub повторно
  en: Only the tokenizer, which is downloaded from the Hub again anyway
- [ ] uk: Точність ваг: вони завантажаться назад у fp32, і навчання сповільниться
  en: Weight precision: they load back in fp32 and training slows down noticeably

why.uk: Checkpoint від `Trainer` містить також стан optimizer, scheduler, RNG і номер кроку, тому `resume_from_checkpoint` продовжує те саме навчання. З самих ваг знову буде warmup і порожні моменти Adam, а порядок даних повториться.
why.en: A `Trainer` checkpoint also holds the optimizer, scheduler and RNG state and the step number, so `resume_from_checkpoint` continues the same run. From weights alone you get warmup again, empty Adam moments and a repeated data order.

#### 10

uk: Ви додали в tokenizer 5 нових спецтокенів і запустили навчання без інших змін. Воно падає з `index out of range` в embedding або `device-side assert` на GPU. Причина і виправлення?
en: You added 5 new special tokens to the tokenizer and started training with no other changes. It fails with `index out of range` in the embedding or a `device-side assert` on the GPU. Cause and fix?

- [ ] uk: Спецтокени мусять мати id менші за 100; перестворити їх з меншими id
  en: Special tokens must have ids below 100; re-create them with lower ids
- [ ] uk: Chat template ще не знає нових токенів; спершу додати їх у template
  en: The chat template does not know the new tokens; add them to the template first
- [x] uk: Нові id поза матрицею embeddings; `resize_token_embeddings` і навчати
  en: New ids exceed the embedding matrix; `resize_token_embeddings` and train it
- [ ] uk: bf16 не вміщує нові id токенів; перейти на fp32
  en: bf16 cannot hold the new token ids; switch to fp32

why.uk: Нові токени отримують id після кінця словника, а рядків для них в embeddings ще немає. Після `model.resize_token_embeddings(len(tokenizer))` нові рядки ініціалізовані без навчання, тож embeddings (і LM head) мають тренуватися.
why.en: New tokens get ids past the end of the vocabulary, and the embeddings have no rows for them yet. After `model.resize_token_embeddings(len(tokenizer))` the new rows are untrained, so the embeddings (and the LM head) must be trained.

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

- uk: Зібрати з 300+ діалогів `HuggingFaceH4/ultrachat_200k` (або власних логів підтримки) JSONL у conversational форматі (`messages` з ролями) і валідувати Pydantic-схемою (ролі чергуються, останнє від `assistant`, порожніх текстів немає); тест показує, що 3 навмисно зламані рядки відхиляються.
  en: Build a conversational JSONL (`messages` with roles) from 300+ dialogues of `HuggingFaceH4/ultrachat_200k` (or your own support logs) and validate it with a Pydantic schema (roles alternate, the last message is from `assistant`, no empty texts). A test shows that 3 deliberately broken rows are rejected.
- uk: Відрендерити один діалог з Task 1 через `apply_chat_template(tokenize=False)` для `Qwen/Qwen2.5-0.5B-Instruct` і `HuggingFaceTB/SmolLM2-360M-Instruct` (Llama теж підійде, але потребує запиту доступу на Hub) з `add_generation_prompt` True і False та assert-ом перевірити, що кожна відповідь асистента закінчується end-of-turn токеном.
  en: Render one Task 1 dialogue with `apply_chat_template(tokenize=False)` for `Qwen/Qwen2.5-0.5B-Instruct` and `HuggingFaceTB/SmolLM2-360M-Instruct` (Llama also works but needs a Hub access request) with `add_generation_prompt` True and False, and assert that every assistant reply ends with the end-of-turn token.
- uk: Побудувати labels з loss лише на токенах асистента: вручну через маску -100 і через `assistant_only_loss=True` у TRL `SFTTrainer` (chat template потребує `{% generation %}`; для частини сімейств TRL додає його сам), взяти `assistant_masks` з обробленого `trainer.train_dataset`, вивести токени поруч з обома масками і assert-ом перевірити, що вони збігаються.
  en: Build labels with the loss on assistant tokens only, by hand with a -100 mask and via `assistant_only_loss=True` in TRL `SFTTrainer` (the chat template needs `{% generation %}`; TRL patches it in for some families). Take `assistant_masks` from the processed `trainer.train_dataset`, print the tokens next to both masks, and assert that they match.
- uk: Побудувати розподіл довжин прикладів у токенах, обрати `max_length`, порахувати частку обрізаних прикладів і порівняти кількість padding-токенів на епоху з packing і без нього.
  en: Plot the distribution of example lengths in tokens, choose `max_length`, count the share of truncated examples and compare the number of padding tokens per epoch with and without packing.
- uk: На датасеті з Task 1, розділеному 90/10 на train/eval, знайти точні дублікати (hash нормалізованого тексту) і майже-дублікати (MinHash LSH з `datasketch`, Jaccard ≥ 0.8) та прибрати з train приклади, що мають спільний 13-gram з eval; надрукувати кількість прибраних на кожному кроці.
  en: On the Task 1 dataset split 90/10 into train/eval, find exact duplicates (hash of normalised text) and near duplicates (MinHash LSH with `datasketch`, Jaccard ≥ 0.8), and remove from train the examples that share a 13-gram with eval. Print the number removed at each step.
- uk: Переглянути вручну 100 випадкових прикладів, розмітити типи проблем (хибна відповідь, обрізаний текст, PII, чужий стиль) і додати автоматичні фільтри для трьох найчастіших.
  en: Review 100 random examples by hand, label the problem types (wrong answer, truncated text, PII, off-style) and add automatic filters for the three most frequent ones.

### Project

uk: Pipeline підготовки SFT-датасету з сирих логів підтримки: JSONL з 3000+ пар Bitext customer-support, які скрипт перетворює на логи з `customer_id` (близько 300 синтетичних клієнтів), репліками за ролями, email і телефонами від Faker у частині повідомлень і підкинутими точними та майже-дублікатами: (1) одна команда будує conversational датасет з версією і публікує його в приватний репозиторій на Hub (безкоштовний акаунт HF) з dataset card; (2) звіт показує кількість прикладів до і після кожного фільтра (дедуплікація, довжина, PII, якість); (3) автоматичний тест перевіряє, що test split не перетинається з train ні за клієнтом, ні за 13-gram; (4) скрипт виводить відрендерений приклад з маскою loss, де видно, що рахуються лише токени асистента разом з EOS.
en: A pipeline that prepares an SFT dataset from raw support logs: a JSONL of 3,000+ Bitext customer-support exchanges that a script turns into logs with a `customer_id` (about 300 synthetic customers), speaker turns, Faker emails and phones in some messages and planted exact and near duplicates: (1) one command builds a versioned conversational dataset and publishes it to a private Hub repository (a free HF account) with a dataset card; (2) a report shows the example count before and after every filter (deduplication, length, PII, quality); (3) an automated test checks that the test split overlaps train neither by customer nor by 13-grams; (4) a script prints a rendered example with its loss mask, showing that only assistant tokens plus EOS are counted.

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

#### 7

uk: Є 50 тисяч внутрішніх технічних документів без питань і відповідей, і модель має засвоїти доменну термінологію. Який формат датасету в TRL підходить?
en: You have 50 thousand internal technical documents with no questions or answers, and the model should absorb the domain terminology. Which TRL dataset format fits?

- [x] uk: Language modeling: поле `text`, loss на всіх токенах
  en: Language modeling: a `text` field, loss on all tokens
- [ ] uk: Conversational, де документ стоїть у `user`, а відповідь порожня
  en: Conversational, with the document as `user` and an empty reply
- [ ] uk: Preference з полями `chosen` і `rejected` для кожного документа
  en: Preference, with `chosen` and `rejected` fields per document
- [ ] uk: Prompt-completion, де completion завжди дорівнює `"OK"`
  en: Prompt-completion, where the completion is always `"OK"`

why.uk: Для сирого тексту без діалогів підходить language modeling, тобто continued pretraining на документах. Діалогові й preference-формати потребують відповідей або пар, яких тут немає.
why.en: Raw text without dialogues suits language modeling, i.e. continued pretraining on the documents. Conversational and preference formats need replies or pairs that do not exist here.

#### 8

uk: Ви дотреновуєте instruct-модель Qwen. Колега форматує приклади як звичайний текст `### User: ... ### Assistant: ...`. Чому краще взяти chat template самої моделі?
en: You are fine-tuning a Qwen instruct model. A colleague formats examples as plain text `### User: ... ### Assistant: ...`. Why is the model's own chat template better?

- [ ] uk: Fast tokenizer не вміє токенізувати текст без спецтокенів
  en: A fast tokenizer cannot tokenize text without special tokens
- [ ] uk: Template стискає діалог, тож приклади займають помітно менше токенів
  en: The template compresses the dialogue so that examples use fewer tokens
- [x] uk: Модель уже знає його спецтокени, і serving теж їх використає
  en: The model already knows its special tokens, and serving uses them
- [ ] uk: TRL відмовляється навчати на даних без спецтокенів
  en: TRL refuses to train on data without special tokens

why.uk: Instruct-модель уже знає свій формат ролей і end-of-turn токени, а inference-сервери застосовують саме його. Власний формат змушує перенавчати розмітку і розходиться з serving.
why.en: An instruct model already knows its role format and end-of-turn tokens, and inference servers apply exactly that template. A custom format forces it to relearn the markup and diverges from serving.

#### 9

uk: У логах підтримки кожен клієнт має кілька схожих розмов. Випадкове розбиття по рядках дає чудовий результат на val, а в production модель працює гірше. Що змінити?
en: In support logs each customer has several similar conversations. A random row split gives a great val score, but the model does worse in production. What do you change?

- [ ] uk: Збільшити частку val до 30%, щоб оцінка якості була стабільнішою
  en: Raise the val share to 30% so the quality estimate is more stable
- [ ] uk: Перемішати дані ще раз з іншим seed і заново розбити
  en: Shuffle the data again with another seed and redo the split
- [ ] uk: Стратифікувати розбиття за довжиною відповідей і темою
  en: Stratify the split by reply length and by topic
- [x] uk: Розбити за клієнтом, щоб жоден клієнт не був і в train, і у val
  en: Split by customer so no customer is in both train and val

why.uk: Схожі розмови одного клієнта в train і val дають витік: модель «впізнає» майже ті самі приклади. Group split за клієнтом показує якість на нових клієнтах, як у production.
why.en: Similar conversations of one customer in both train and val leak: the model "recognises" nearly the same examples. A group split by customer measures quality on new customers, as in production.

#### 10

uk: Чому для логів підтримки недостатньо дедуплікації за точним hash тексту?
en: Why is exact-hash deduplication not enough for support logs?

- [ ] uk: Колізії hash видаляють різні приклади, тому hash тут ненадійний
  en: Hash collisions remove distinct examples, so hashes are not reliable here
- [x] uk: Шаблони різняться лише іменами чи числами; їх ловить near-dedup
  en: Templated texts differ only in names or numbers; near-dedup catches them
- [ ] uk: Точна дедуплікація працює з токенами і пропускає різні tokenizer
  en: Exact dedup works on tokens and misses different tokenizers
- [ ] uk: Точна дедуплікація видаляє забагато і губить рідкісні задачі
  en: Exact dedup removes too much and loses rare tasks

why.uk: Автовідповіді та шаблони відрізняються дрібницями, тож їхні hash різні. MinHash/LSH знаходить майже-дублікати за перетином n-gram, інакше модель переучується на шаблонах.
why.en: Auto-replies and templates differ in small details, so their hashes differ. MinHash/LSH finds near duplicates by n-gram overlap; otherwise the model overfits to the templates.

#### 11

uk: Чому PII прибирають з SFT-даних до навчання, а не лише фільтрують відповіді моделі?
en: Why is PII scrubbed from SFT data before training rather than only filtered from the model's outputs?

- [ ] uk: Токенів PII немає у словнику, і вони ламають токенізацію
  en: PII tokens are missing from the vocabulary and break tokenization
- [ ] uk: PII подовжує приклади, і їх обрізає `max_length`
  en: PII makes examples longer, so `max_length` truncates them
- [x] uk: Модель може запамʼятати рідкісні рядки й видати їх іншим
  en: The model can memorise rare strings and reveal them to others
- [ ] uk: Chat templates відхиляють повідомлення з email і телефонами
  en: Chat templates reject messages with emails and phone numbers

why.uk: LLM здатні дослівно відтворювати рідкісні рядки з train, тож PII з даних може потрапити у відповідь іншому користувачу. Фільтр на виході ловить не все, тому дані чистять заздалегідь.
why.en: LLMs can reproduce rare strings from train verbatim, so PII in the data can end up in a reply to another user. An output filter does not catch everything, so the data is cleaned beforehand.

#### 12

uk: Ви згенерували 20 тисяч синтетичних прикладів одним prompt для моделі-вчителя з temperature 0. Який головний ризик?
en: You generated 20 thousand synthetic examples with one teacher prompt at temperature 0. What is the main risk?

- [x] uk: Мала різноманітність: схожі формулювання й теми, вузьке покриття
  en: Low diversity: similar phrasing and topics, narrow coverage
- [ ] uk: Синтетичні приклади неможливо стабільно й однаково токенізувати
  en: Synthetic examples cannot be tokenized in a consistent way
- [ ] uk: Temperature 0 дає більше фактичних помилок, ніж звичайний sampling
  en: Temperature 0 yields more factual errors than regular sampling
- [ ] uk: Відповіді вчителя завжди довші за `max_length`
  en: The teacher's replies always exceed `max_length`

why.uk: Один prompt і детермінована генерація дають майже однакові приклади, і модель засвоює вузький стиль. Різноманітність додають різні seed-теми, персони й інструкції, а дублікати фільтрують.
why.en: One prompt and deterministic generation produce near-identical examples, and the model learns a narrow style. Diversity comes from varied seed topics, personas and instructions, with duplicates filtered out.

#### 13

uk: У датасеті 90% прикладів класифікації тікетів і 10% витягування полів. Після SFT витягування працює слабко. Що зробити насамперед?
en: The dataset is 90% ticket classification and 10% field extraction. After SFT extraction is weak. What do you do first?

- [ ] uk: Навчати довше на всьому датасеті, додавши епох
  en: Train longer on the whole dataset by adding epochs
- [ ] uk: Підняти learning rate, щоб рідкісні приклади впливали сильніше
  en: Raise the learning rate so rare examples have more effect
- [ ] uk: Повністю прибрати приклади класифікації
  en: Remove the classification examples entirely
- [x] uk: Збалансувати задачі й міряти val окремо для кожної
  en: Rebalance the tasks and measure val per task

why.uk: Домінантна задача забирає більшість градієнтних кроків. Більше або upsampled прикладів витягування разом з метриками для кожної задачі показують, чи допомагає баланс, не жертвуючи класифікацією.
why.en: The dominant task takes most gradient steps. More or upsampled extraction examples plus per-task metrics show whether rebalancing helps without sacrificing classification.

#### 14

uk: Train loss і далі падає, а val loss після другої епохи почав рости. Що це означає?
en: Train loss keeps falling, but val loss started rising after the second epoch. What does this mean?

- [ ] uk: Underfitting: модель ще не зійшлася, тож треба додати епох
  en: Underfitting: the model has not converged yet, so add epochs
- [x] uk: Overfitting: взяти checkpoint з мінімальним val loss
  en: Overfitting: take the checkpoint with the lowest val loss
- [ ] uk: Learning rate замалий, і його треба підняти для пізніх епох
  en: The learning rate is too low and should be raised for later epochs
- [ ] uk: Val loss шумний на малому наборі, тож краще дивитися на train loss
  en: Val loss is noisy on a small set, so train loss is the better guide

why.uk: Модель запамʼятовує train і гірше узагальнює, тож варто взяти ранніший checkpoint або навчати менше епох. Для цього й потрібен окремий val: за ним обирають кількість епох і найкращий checkpoint.
why.en: The model memorises train and generalises worse, so take an earlier checkpoint or train fewer epochs. That is what a separate val set is for: it picks the number of epochs and the best checkpoint.

#### 15

uk: Діалог має 3 репліки user і 3 репліки assistant, навчання йде з `assistant_only_loss=True`. Які токени дають внесок у loss?
en: A dialogue has 3 user turns and 3 assistant turns, and training uses `assistant_only_loss=True`. Which tokens contribute to the loss?

- [x] uk: Усі три відповіді асистента, а репліки user отримують -100
  en: All three assistant replies, while the user turns get -100
- [ ] uk: Лише остання відповідь асистента, бо попередні слугують лише контекстом
  en: Only the last assistant reply, since the earlier ones are just context
- [ ] uk: Усі токени, але репліки user мають меншу вагу
  en: All tokens, but the user turns carry a lower weight
- [ ] uk: Лише перша відповідь, бо наступні від неї залежать
  en: Only the first reply, since the later ones depend on it

why.uk: Маска охоплює кожен фрагмент асистента, позначений у template через `{% generation %}`, а user і system отримують -100. Так один діалог дає три навчальні сигнали замість одного.
why.en: The mask covers every assistant span marked in the template with `{% generation %}`, while user and system get -100. One dialogue thus gives three training signals instead of one.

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

#### 5

uk: Ви прибрали з train перетини з eval за 13-gram, але результат на публічному бенчмарку підозріло високий. Яке пояснення і що перевірити?
en: You removed 13-gram overlaps with eval from train, but the score on a public benchmark is suspiciously high. What is the explanation and what do you check?

- [ ] uk: Перейти на коротші 8-gram: вони суворіші й ловлять будь-який парафраз
  en: Switch to shorter 8-grams: they are stricter and catch every paraphrase
- [x] uk: N-gram не ловить парафраз; шукати за embeddings, мати свіжий held-out
  en: N-grams miss paraphrases; search by embeddings, keep a fresh held-out set
- [ ] uk: Дедуплікація прибрала складні приклади, тому бенчмарк став легшим
  en: Deduplication removed hard examples, so the benchmark became much easier
- [ ] uk: Нічого: перевірка за 13-gram повністю гарантує відсутність контамінації
  en: Nothing: a 13-gram check fully guarantees there is no contamination

why.uk: N-gram ловить лише дослівні збіги, а переписані чи перекладені задачі бенчмарку проходять крізь нього. Допомагає пошук за embedding-схожістю і порівняння з новим набором, якого точно не було в даних.
why.en: N-grams catch only verbatim matches, and rewritten or translated benchmark items slip through. Embedding-similarity search and comparison with a new set that was certainly not in the data help.

#### 6

uk: Рідкісна задача займає 2% даних, і ви дублюєте її приклади 20 разів. Який ризик?
en: A rare task is 2% of the data, and you duplicate its examples 20 times. What is the risk?

- [ ] uk: Жодного: trainer сам прибирає дублікати прикладів перед навчанням
  en: None: the trainer removes duplicate examples before training by itself
- [ ] uk: Лише довший час навчання, а на якість моделі це не впливає
  en: Only longer training time; the model's quality is not affected
- [ ] uk: Дублікати ламають chat template і зсувають маску loss
  en: Duplicates break the chat template and shift the loss mask
- [x] uk: Модель запамʼятає ці приклади; краще нові варіації
  en: The model memorises those examples; add new variations instead

why.uk: Двадцять повторів тих самих прикладів рівноцінні двадцяти епохам на них, тож модель вивчає конкретні тексти, а не задачу. Краще додати різноманітні нові приклади, обмежити upsampling і стежити за val для цієї задачі.
why.en: Twenty repeats of the same examples equal twenty epochs on them, so the model learns the specific texts rather than the task. Better to add varied new examples, cap upsampling and watch val for that task.

#### 7

uk: Ви будуєте val і test з логів підтримки за 2 роки, а продукти й правила за цей час змінювалися. Навіщо розбивати за часом?
en: You build val and test sets from 2 years of support logs, and products and policies changed over that time. Why split by time?

- [x] uk: Свіжий період показує дрейф, а випадкове розбиття завищує якість
  en: The latest period shows drift; a random split inflates quality
- [ ] uk: Розбиття за часом гарантує, що дублікатів між наборами не буде
  en: A time split guarantees there are no duplicates between the sets
- [ ] uk: Випадкове розбиття неможливо відтворити навіть з фіксованим seed
  en: A random split cannot be reproduced even with a fixed seed
- [ ] uk: Так val щомісяця має однаковий розмір, і метрики легше порівнювати
  en: This way val has the same size every month, so metrics compare easily

why.uk: Модель працюватиме на майбутніх даних, тож оцінка на останньому періоді чесніша. Випадкове розбиття змішує старі й нові приклади і приховує, як модель справляється зі змінами; дублікати все одно треба шукати окремо.
why.en: The model will run on future data, so evaluating on the latest period is more honest. A random split mixes old and new examples and hides how the model copes with change; duplicates still need a separate check.

#### 8

uk: PII у даних замінили на `[NAME]` і `[EMAIL]`. Після SFT модель пише клієнтам «Вітаю, [NAME]». Чому і як виправити?
en: PII in the data was replaced with `[NAME]` and `[EMAIL]`. After SFT the model writes "Hello [NAME]" to customers. Why, and how do you fix it?

- [ ] uk: Tokenizer неправильно ділить квадратні дужки; змінити tokenizer
  en: The tokenizer splits square brackets wrongly; change the tokenizer
- [ ] uk: Замало епох; навчати довше, щоб модель «забула» ці placeholders
  en: Too few epochs; train for longer so the model "forgets" the placeholders
- [x] uk: Placeholders були в labels; замінити їх на реалістичні значення
  en: Placeholders were in the labels; replace them with realistic values
- [ ] uk: Вимкнути маску loss, щоб модель бачила placeholders і в запитах
  en: Turn off loss masking so the model also sees placeholders in requests

why.uk: Модель відтворює те, що бачить у labels, тож placeholders у цільових відповідях стають частиною стилю. Вигадані реалістичні значення або переписані фрази без імен прибирають це, а eval має це перевіряти.
why.en: The model reproduces what it sees in the labels, so placeholders in target replies become part of the style. Realistic fake values or rewritten phrases without names remove this, and the eval should check for it.

#### 9

uk: Команда хоче через SFT навчити модель 5000 нових фактів про внутрішні продукти у вигляді пар питання-відповідь. Чого варто очікувати?
en: A team wants SFT to teach the model 5000 new facts about internal products as question-answer pairs. What should they expect?

- [ ] uk: Факти надійно засвояться вже за одну епоху, а галюцинацій стане менше
  en: The facts are reliably learned within one epoch and hallucinations decrease
- [x] uk: Нові факти засвоюються повільно і вчать впевнено відповідати навмання
  en: New facts are learned slowly and teach confident answers without knowledge
- [ ] uk: Модель засвоїть факти лише тоді, коли їх подано у форматі preference
  en: The model learns facts only when they come in a preference format
- [ ] uk: Факти засвояться, але тільки якщо вимкнути маску loss на питаннях
  en: The facts are learned, but only if loss masking on questions is off

why.uk: Дослідження показують, що невідомі моделі факти SFT вчить повільно, а навчання на них підвищує схильність до галюцинацій. Знання, що змінюються, краще подавати через RAG, а SFT лишити для поведінки й формату.
why.en: Research shows SFT learns facts unknown to the model slowly, and training on them raises the tendency to hallucinate. Changing knowledge is better served via RAG, leaving SFT for behaviour and format.

#### 10

uk: Модель навчали без system prompt, а в production вона отримує system prompt на 2000 токенів з правилами, і якість падає. Що виправити в даних?
en: The model was trained without a system prompt, but in production it receives a 2000-token system prompt with rules, and quality drops. What do you fix in the data?

- [ ] uk: Перенести правила в кінець повідомлення user лише на inference
  en: Move the rules to the end of the user message at inference only
- [ ] uk: Збільшити `max_length` на inference, щоб довгий system prompt уміщався
  en: Raise `max_length` at inference so the long system prompt fits
- [ ] uk: Додати епох, щоб модель навчилася ігнорувати system prompt
  en: Add more epochs so the model learns to ignore the system prompt
- [x] uk: Додати в приклади production system prompt і його варіації
  en: Add the production system prompt and its variants to the examples

why.uk: Модель найкраще працює на входах, схожих на навчальні. Якщо приклади містять той самий system prompt (з варіаціями), train і serving збігаються, і модель вчиться виконувати ці правила.
why.en: A model works best on inputs that look like its training data. When examples contain the same system prompt (with variants), training and serving match, and the model learns to follow those rules.

## Skill: peft-lora

uk: PEFT: LoRA і QLoRA
en: PEFT: LoRA and QLoRA
requires: hf-transformers, gpu-fundamentals, fine-tuning-data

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
- uk: Провести SFT `Qwen/Qwen2.5-0.5B-Instruct` через `SFTTrainer` з `peft_config` (r 16) на датасеті з навички «Дані для fine-tuning» на безкоштовному Colab T4 (або MPS), логувати train і val loss у trackio або W&B і надрукувати розмір файлів адаптера та базової моделі в MB.
  en: Run SFT of `Qwen/Qwen2.5-0.5B-Instruct` with `SFTTrainer` and a `peft_config` (r 16) on the dataset from the "Fine-tuning data" skill on a free Colab T4 (or MPS). Log train and val loss to trackio or W&B, and print the adapter and base model file sizes in MB.
- uk: Орендувати GPU 24 GB (RunPod/Vast RTX 4090 або A5000, ≈$0.3-0.7/год), запустити 50 кроків QLoRA для `Qwen/Qwen2.5-7B-Instruct` (`BitsAndBytesConfig` з `nf4`, double quantization, compute dtype bf16, gradient checkpointing) і записати в таблицю пікову памʼять (`torch.cuda.max_memory_allocated`) і час кроку поруч з LoRA на bf16 базі (або OOM).
  en: Rent a 24 GB GPU (RunPod/Vast RTX 4090 or A5000, ~$0.3-0.7/h) and run 50 QLoRA steps for `Qwen/Qwen2.5-7B-Instruct` (`BitsAndBytesConfig` with `nf4`, double quantization, bf16 compute dtype, gradient checkpointing). Record peak memory (`torch.cuda.max_memory_allocated`) and step time in a table next to LoRA on a bf16 base (or the OOM).
- uk: На налаштуваннях з Task 2 перебрати learning rate 2e-5, 2e-4, 1e-3 і rank 8, 64 (6 запусків по 200 кроків) і заповнити таблицю `lr, r, val_loss, metric`, де metric — exact match (або ROUGE-L) на 100 held-out прикладах.
  en: Using the Task 2 setup, sweep learning rate 2e-5, 2e-4, 1e-3 and rank 8, 64 (6 runs of 200 steps) and fill a table `lr, r, val_loss, metric`, where metric is exact match (or ROUGE-L) on 100 held-out examples.
- uk: Злити адаптер з Task 2 з bf16 копією базової моделі через `merge_and_unload()` і перевірити на 20 prompts, що max abs різниця logits злитої і незлитої моделі < 1e-2 (надрукувати її).
  en: Merge the Task 2 adapter into a bf16 copy of the base model with `merge_and_unload()` and check on 20 prompts that the max abs logit difference between merged and unmerged models is below 1e-2 (print it).
- uk: Порахувати метрику Task 4 на 100 held-out прикладах для базової моделі з 3-shot prompt і для дотренованої, а через lm-evaluation-harness (`ifeval` або `mmlu` з `--limit 200`) виміряти обидві моделі; записати таблицю `model, task_metric, benchmark_score`.
  en: Compute the Task 4 metric on 100 held-out examples for the base model with a 3-shot prompt and for the tuned model, and run both through lm-evaluation-harness (`ifeval` or `mmlu` with `--limit 200`). Record a table `model, task_metric, benchmark_score`.
- uk: На тому ж орендованому GPU з Task 3 повторити 50 кроків QLoRA через Unsloth (`FastLanguageModel`) з тими самими даними й гіперпараметрами і додати рядок у таблицю Task 3: пікова памʼять, час кроку, val loss.
  en: On the same rented GPU as Task 3, repeat the 50 QLoRA steps with Unsloth (`FastLanguageModel`) on the same data and hyperparameters, and add a row to the Task 3 table: peak memory, step time, val loss.

### Project

uk: Дотренована через QLoRA модель `Qwen/Qwen2.5-7B-Instruct` (як у Task 3) для вузької задачі: перетворити тікет Bitext customer-support на JSON `{category, intent, order_number, …}`, де плейсхолдери `{{…}}` тікета заповнено значеннями Faker, що стають еталонними полями (дані зібрано pipeline-ом з fine-tuning-data, 2000+ прикладів для train і 200+ held-out): (1) скрипт навчання з конфігом проходить одним запуском на орендованому GPU 24 GB, повторний запуск з тим самим seed дає фінальний val loss у межах 2% від першого, а run з гіперпараметрами і кривими loss збережено в experiment tracker; (2) таблиця звіту (система, exact match, field F1) порівнює базову модель з prompt, дотреновану модель і API-модель на 200+ held-out прикладах; (3) таблиця (task, base, tuned, delta) показує зміну на `ifeval` або `mmlu` з lm-evaluation-harness (`--limit 200`); (4) адаптер опубліковано на Hub окремо від бази, і vLLM запускає його як LoRA або у злитому вигляді. (Орендований GPU 24 GB, ~$2–4; Платний API, ~$1–2.)
en: A model tuned with QLoRA from `Qwen/Qwen2.5-7B-Instruct` (as in Task 3) for a narrow task: turning a Bitext customer-support ticket into JSON `{category, intent, order_number, …}`, where the ticket's `{{…}}` placeholders are filled with Faker values that become the gold fields (data built with the fine-tuning-data pipeline, 2,000+ train and 200+ held-out examples): (1) the training script with its config runs in one go on a rented 24 GB GPU, a rerun with the same seed gives a final val loss within 2% of the first, and the run with hyperparameters and loss curves is stored in an experiment tracker; (2) a report table (system, exact match, field F1) compares the prompted base model, the tuned model and an API model on the 200+ held-out examples; (3) a table (task, base, tuned, delta) shows the change on `ifeval` or `mmlu` from lm-evaluation-harness (`--limit 200`); (4) the adapter is published to the Hub separately from the base and is served by vLLM as a LoRA or merged. (Rented GPU 24 GB, ~$2–4; Paid API, ~$1–2.)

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

#### 7

uk: Ви щойно обгорнули модель у `LoraConfig` з налаштуваннями за замовчуванням і ще не зробили жодного кроку навчання. Чим її відповіді відрізняються від відповідей базової моделі?
en: You have just wrapped a model in a `LoraConfig` with default settings and have not run a single training step. How do its replies differ from the base model's?

- [ ] uk: Вони трохи зашумлені, бо обидві матриці адаптера ініціалізовано випадково
  en: They are slightly noisy, because both adapter matrices start out random
- [x] uk: Нічим не відрізняються, бо матриця `B` ініціалізована нулями
  en: They do not differ at all, because the `B` matrix starts at zero
- [ ] uk: Вони помітно гірші, доки адаптер не пройде хоча б одну епоху
  en: They are noticeably worse until the adapter has seen at least one epoch
- [ ] uk: Вони коротші, бо адаптер обрізає вихід до rank `r` токенів
  en: They are shorter, because the adapter cuts the output to rank `r` tokens

why.uk: За замовчуванням `A` ініціалізують випадково, а `B` — нулями, тож `BA = 0`, і на старті модель точно збігається з базовою. Навчання починається з базової поведінки, а не з випадкового зсуву.
why.en: By default `A` is initialised randomly and `B` with zeros, so `BA = 0` and at the start the model matches the base exactly. Training begins from the base behaviour rather than from a random shift.

#### 8

uk: Лінійний шар має вагу розміром 4096 × 4096. Скільки trainable параметрів додасть до нього LoRA з `r=16`?
en: A linear layer has a 4096 × 4096 weight. How many trainable parameters does LoRA with `r=16` add to it?

- [ ] `16 × 4096 = 65 536`
- [ ] `4096 × 4096 / 16 = 1 048 576`
- [ ] `16 × 16 × 4096 = 1 048 576`
- [x] `16 × (4096 + 4096) = 131 072`

why.uk: `A` має розмір r × k, а `B` — d × r, тож разом `r × (d + k)`. Це близько 0.8% від 16.8 млн параметрів самої ваги.
why.en: `A` is r × k and `B` is d × r, so together they hold `r × (d + k)`. That is about 0.8% of the 16.8 million parameters in the weight itself.

#### 9

uk: Ви замінюєте `target_modules=["q_proj", "v_proj"]` на `target_modules="all-linear"`. Що зміниться?
en: You replace `target_modules=["q_proj", "v_proj"]` with `target_modules="all-linear"`. What changes?

- [x] uk: Адаптери будуть і в attention, і в MLP: більше параметрів і якість ближча до full fine-tuning
  en: Adapters cover attention and the MLP: more parameters and quality closer to full fine-tuning
- [ ] uk: Адаптери отримають усі шари, включно з embeddings і `lm_head`, тож модель фактично навчається повністю
  en: Adapters go on every layer, embeddings and `lm_head` included, so the model is in effect fully trained
- [ ] uk: Кількість trainable параметрів не зміниться, бо PEFT ділить той самий rank між усіма шарами моделі
  en: The trainable parameter count stays the same, because PEFT splits the same rank across all model layers
- [ ] uk: Адаптери перейдуть з attention у MLP, бо одночасно в обох місцях PEFT їх не підтримує
  en: Adapters move from attention to the MLP, because PEFT does not support them in both places at once

why.uk: `"all-linear"` обгортає всі лінійні проєкції блоків transformer, крім вихідного `lm_head`. Rank задається на кожен шар, тож параметрів більше, а адаптери в MLP помітно допомагають якості.
why.en: `"all-linear"` wraps every linear projection in the transformer blocks except the output `lm_head`. The rank applies per layer, so there are more parameters, and adapters in the MLP noticeably help quality.

#### 10

uk: Для full fine-tuning моделі ви звикли до learning rate близько 1e-5. Який learning rate типово беруть для LoRA на тій самій моделі?
en: For full fine-tuning of a model you are used to a learning rate of about 1e-5. What learning rate is typical for LoRA on the same model?

- [ ] uk: Приблизно в 10 разів менший, бо адаптер має мало параметрів і легко розходиться
  en: About 10 times lower, since the adapter has few parameters and diverges easily
- [ ] uk: Такий самий, бо learning rate залежить лише від розміру базової моделі
  en: The same, since the learning rate depends only on the base model's size
- [x] uk: Приблизно на порядок більший, наприклад 1e-4–2e-4
  en: About an order of magnitude higher, for example 1e-4 to 2e-4
- [ ] uk: Будь-який, бо `lora_alpha` автоматично нормалізує крок оновлення
  en: Any value, since `lora_alpha` normalises the update step automatically

why.uk: Оновлення LoRA стартує з нуля і масштабується через `lora_alpha / r`, тож для помітного зсуву потрібен більший крок. На практиці оптимальний lr для LoRA приблизно в 10 разів вищий, ніж для full fine-tuning.
why.en: The LoRA update starts at zero and is scaled by `lora_alpha / r`, so a larger step is needed for a noticeable shift. In practice the optimal LoRA lr is roughly 10 times higher than for full fine-tuning.

#### 11

uk: Що повертає `merge_and_unload()` у PEFT?
en: What does `merge_and_unload()` return in PEFT?

- [ ] uk: Лише адаптер без бази, готовий до окремої публікації на Hub
  en: Only the adapter without the base, ready to publish on the Hub
- [ ] uk: `PeftModel`, у якому адаптер можна вимкнути через `disable_adapter()`
  en: A `PeftModel` whose adapter can be turned off with `disable_adapter()`
- [ ] uk: Базову модель з адаптером, квантизованим у 4-bit для inference
  en: The base model with the adapter quantized to 4-bit for inference
- [x] uk: Звичайну модель, у вагах якої вже додано масштабоване `BA`
  en: A plain model whose weights already include the scaled `BA`

why.uk: Злиття додає `(lora_alpha / r) · BA` до кожної обгорнутої ваги і прибирає шари LoRA. Отримуємо звичайну модель без додаткових обчислень на inference, але адаптер уже не вимкнути й не замінити.
why.en: Merging adds `(lora_alpha / r) · BA` to each wrapped weight and removes the LoRA layers. You get a plain model with no extra inference compute, but the adapter can no longer be turned off or swapped.

#### 12

uk: Навіщо в QLoRA paged optimizers?
en: What are paged optimizers for in QLoRA?

- [ ] uk: Вони зберігають стани оптимізатора у 4-bit NF4 разом з вагами бази
  en: They store optimizer states in 4-bit NF4 together with the base weights
- [x] uk: Вони переносять стани оптимізатора в RAM на піках памʼяті, щоб уникнути OOM
  en: They move optimizer states to CPU RAM during memory spikes to avoid OOM
- [ ] uk: Вони ділять batch на сторінки, щоб працювати як gradient accumulation
  en: They split the batch into pages so that it acts like gradient accumulation
- [ ] uk: Вони оновлюють лише частину адаптерів на кожному кроці по черзі
  en: They update only some of the adapters at each step, taking turns

why.uk: Paged optimizers використовують unified memory NVIDIA: коли GPU не вистачає памʼяті, наприклад на довгому прикладі з gradient checkpointing, сторінки станів оптимізатора тимчасово йдуть у CPU RAM. Так рідкісні піки не обривають навчання.
why.en: Paged optimizers use NVIDIA unified memory: when the GPU runs short, for example on a long example with gradient checkpointing, pages of optimizer state temporarily move to CPU RAM. That way rare spikes do not crash training.

#### 13

uk: Що квантизує double quantization у QLoRA?
en: What does double quantization quantize in QLoRA?

- [ ] uk: Ваги бази вдруге, з 4-bit до 2-bit, після першої квантизації
  en: The base weights a second time, from 4-bit down to 2-bit
- [ ] uk: Матриці адаптера `A` і `B` поверх уже квантизованої бази
  en: The adapter matrices `A` and `B` on top of the quantized base
- [x] uk: Константи масштабу блоків, отримані під час першої квантизації
  en: The per-block scale constants produced by the first quantization
- [ ] uk: Градієнти і стани оптимізатора, щоб вони займали менше памʼяті
  en: The gradients and optimizer states, so that they take less memory

why.uk: NF4 квантизує ваги блоками, і кожен блок має свою константу масштабу. Double quantization стискає ці константи вдруге, заощаджуючи ще частку біта на параметр без помітної втрати якості.
why.en: NF4 quantizes weights in blocks, and every block has its own scale constant. Double quantization compresses those constants a second time, saving a further fraction of a bit per parameter with no noticeable quality loss.

#### 14

uk: Чому QLoRA використовує формат NF4, а не звичайний рівномірний int4?
en: Why does QLoRA use the NF4 format rather than plain uniform int4?

- [x] uk: Рівні NF4 — квантилі нормального розподілу, близького до розподілу ваг
  en: NF4 levels are normal-distribution quantiles, matching how weights are spread
- [ ] uk: NF4 має 16 біт на значення, тому зберігає точність bf16 при меншому розмірі
  en: NF4 has 16 bits per value, so it keeps bf16 precision at a smaller size
- [ ] uk: Tensor cores мають апаратні інструкції для NF4, а для звичайного int4 таких немає
  en: Tensor cores have hardware instructions for NF4, while plain int4 has none
- [ ] uk: NF4 не потребує константи масштабу, тож блоки займають менше памʼяті
  en: NF4 needs no scale constant, so blocks take less memory

why.uk: Для нормально розподілених ваг рівні в квантилях дають у кожен з 16 кошиків приблизно однакову кількість значень, тож помилка менша, ніж у рівномірної сітки. Для обчислень NF4 все одно розпаковують у bf16.
why.en: For normally distributed weights, quantile levels put roughly the same number of values into each of the 16 bins, so the error is smaller than with a uniform grid. For compute NF4 is still dequantized to bf16.

#### 15

uk: Ви додали в tokenizer нові спеціальні токени для chat-формату і навчаєте LoRA лише на `"all-linear"`. Що буде з цими токенами?
en: You added new special tokens for a chat format to the tokenizer and train LoRA on `"all-linear"` only. What happens to those tokens?

- [ ] uk: Адаптери на лінійних шарах самі навчать їхні embeddings, бо градієнт проходить через усю модель
  en: The adapters on linear layers train their embeddings too, since the gradient flows through the whole model
- [ ] uk: PEFT автоматично додає embeddings у `target_modules`, щойно бачить новий розмір словника
  en: PEFT adds the embeddings to `target_modules` automatically once it sees a new vocabulary size
- [ ] uk: Нові токени отримують embeddings схожих наявних токенів і далі працюють як вони
  en: New tokens get the embeddings of similar existing tokens and then behave like them
- [x] uk: Їхні embeddings лишаться ненавченими; треба додати `embed_tokens` і `lm_head` у `modules_to_save`
  en: Their embeddings stay untrained; add `embed_tokens` and `lm_head` to `modules_to_save`

why.uk: Embeddings і `lm_head` заморожені, а `"all-linear"` їх не обгортає, тож рядки нових токенів лишаються такими, як їх ініціалізували. `modules_to_save` навчає повні копії цих модулів і зберігає їх разом з адаптером.
why.en: The embeddings and `lm_head` are frozen and `"all-linear"` does not wrap them, so the new tokens' rows stay as initialised. `modules_to_save` trains full copies of those modules and saves them with the adapter.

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

#### 5

uk: Ви підняли rank з 8 до 128, лишивши `lora_alpha=16`, і навчання стало помітно повільнішим за тієї самої кількості кроків. Що найімовірніше сталося?
en: You raised the rank from 8 to 128 while keeping `lora_alpha=16`, and training became noticeably slower over the same number of steps. What most likely happened?

- [ ] uk: Великий rank перевищив ємність GPU, і PEFT непомітно вимкнув частину адаптерів
  en: The large rank exceeded GPU capacity, and PEFT quietly disabled some adapters
- [x] uk: Множник `lora_alpha / r` впав з 2 до 0.125; підняти alpha або взяти rsLoRA
  en: The `lora_alpha / r` factor fell from 2 to 0.125; raise alpha or use rsLoRA
- [ ] uk: Великий rank завжди перенавчається, тож треба повернутися до rank 8
  en: A large rank always overfits, so you must go back to rank 8
- [ ] uk: Матриця `B` з rank 128 ініціалізується шумом, що заважає навчанню
  en: The `B` matrix with rank 128 starts as noise, which hinders training

why.uk: З фіксованим alpha множник падає як `1/r`, і ефективний крок оновлення зменшується в 16 разів. rsLoRA (`use_rslora=True`) масштабує на `lora_alpha / sqrt(r)`, що стабільніше на великих rank.
why.en: With a fixed alpha the factor falls as `1/r`, and the effective update step shrinks 16-fold. rsLoRA (`use_rslora=True`) scales by `lora_alpha / sqrt(r)`, which is more stable at high ranks.

#### 6

uk: SaaS має 40 клієнтів, і в кожного свій LoRA-адаптер на ту саму базу 8B. Трафік на клієнта малий і нерівномірний. Як обслуговувати?
en: A SaaS has 40 customers, each with its own LoRA adapter on the same 8B base. Traffic per customer is low and uneven. How do you serve them?

- [ ] uk: Злити кожен адаптер з базою і підняти 40 окремих інстансів моделі
  en: Merge each adapter into the base and run 40 separate model instances
- [ ] uk: Злити всі 40 адаптерів в одну модель, щоб вона вміла все одразу
  en: Merge all 40 adapters into one model so it can do everything at once
- [x] uk: Одна база з multi-LoRA serving, адаптер обирається на кожен запит
  en: One base with multi-LoRA serving, the adapter chosen per request
- [ ] uk: Перемикати адаптер на єдиному інстансі через рестарт при зміні клієнта
  en: Switch the adapter on a single instance by restarting when the customer changes

why.uk: Multi-LoRA (наприклад, vLLM з `--enable-lora`) тримає одну копію бази і батчить запити з різними адаптерами, платячи невеликими додатковими обчисленнями на незлитих адаптерах. 40 злитих копій марнують GPU, а злиття всіх адаптерів в одну модель змішує їхні оновлення.
why.en: Multi-LoRA (for example, vLLM with `--enable-lora`) keeps one copy of the base and batches requests for different adapters, paying a little extra compute for the unmerged adapters. Forty merged copies waste GPUs, and merging every adapter into one model mixes their updates.

#### 7

uk: Колега рахує, що LoRA на bf16 базі 8B зменшить памʼять навчання приблизно в стільки ж разів, у скільки менше trainable параметрів, і на контексті 16k. Чому на довгому контексті виграш значно менший?
en: A colleague reckons that LoRA on a bf16 8B base cuts training memory by about the same factor as the trainable parameter count, even at a 16k context. Why is the saving much smaller at long context?

- [ ] uk: Стани AdamW адаптерів ростуть з довжиною контексту і зʼїдають виграш
  en: The adapters' AdamW states grow with context length and eat the saving
- [ ] uk: Ваги бази на довгих прикладах розгортаються у fp32 і займають удвічі більше
  en: On long examples the base weights unpack to fp32 and take twice the space
- [ ] uk: Градієнти бази все одно рахуються і зберігаються, хоча ваги заморожені
  en: Base gradients are still computed and stored even though the weights are frozen
- [x] uk: Активації для backward зберігаються для всієї моделі й ростуть з довжиною
  en: Activations for backward are kept for the whole model and grow with length

why.uk: LoRA прибирає градієнти і стани оптимізатора бази, але ваги бази лишаються в памʼяті, а активації для backward однаково зберігаються в кожному шарі й ростуть з довжиною послідовності. На довгому контексті саме вони домінують, тож LoRA тут допомагає мало.
why.en: LoRA removes the base's gradients and optimizer states, but the base weights stay in memory and activations for backward are still stored in every layer and grow with sequence length. At long context they dominate, so LoRA helps little there.

#### 8

uk: Модель 8B вміщається на ваш GPU і в bf16 з LoRA, і в QLoRA. QLoRA-крок помітно повільніший. Чому і що обрати?
en: An 8B model fits on your GPU both in bf16 with LoRA and with QLoRA. The QLoRA step is noticeably slower. Why, and which do you pick?

- [x] uk: QLoRA розпаковує 4-bit ваги на кожному проході; якщо bf16 вміщається, LoRA швидша і без помилки квантизації
  en: QLoRA dequantizes 4-bit weights on every pass; if bf16 fits, LoRA is faster and has no quantization error
- [ ] uk: QLoRA навчає адаптери у 4-bit, тож потребує більше кроків; обрати QLoRA з більшим learning rate для компенсації
  en: QLoRA trains adapters in 4-bit, so it needs more steps; pick QLoRA with a higher learning rate to compensate
- [ ] uk: QLoRA вимикає FlashAttention для квантизованих шарів; обрати QLoRA, бо якість у неї завжди така сама або вища
  en: QLoRA turns off FlashAttention for quantized layers; pick QLoRA, as its quality is always the same or higher
- [ ] uk: QLoRA повільніша лише на першому кроці через компіляцію kernels; різниця зникне, тож обрати QLoRA
  en: QLoRA is slower only on the first step due to kernel compilation; the gap disappears, so pick QLoRA

why.uk: QLoRA міняє швидкість на памʼять: ваги зберігаються в NF4, але кожне множення вимагає їхньої розпаковки в bf16. Якщо памʼяті досить для bf16 бази, LoRA дає швидший крок і точніші ваги бази.
why.en: QLoRA trades speed for memory: weights are stored in NF4, but every matmul requires dequantizing them to bf16. If there is enough memory for a bf16 base, LoRA gives a faster step and more precise base weights.

#### 9

uk: Що змінює `use_dora=True` у `LoraConfig` і чим за це платять?
en: What does `use_dora=True` in `LoraConfig` change, and what is the cost?

- [ ] uk: Адаптер навчається лише на частині шарів, обраних за нормою градієнта; якість нижча
  en: The adapter trains only on layers picked by gradient size; quality is lower
- [ ] uk: Rank добирається автоматично для кожного шару окремо; файл адаптера більший
  en: The rank is chosen automatically for each layer; the adapter file is larger
- [x] uk: Вага ділиться на magnitude і direction, LoRA змінює direction; навчання повільніше
  en: Weights split into magnitude and direction, LoRA tunes direction; training is slower
- [ ] uk: База квантизується до 2-bit замість 4-bit; помилка квантизації стає більшою
  en: The base is quantized to 2-bit instead of 4-bit; quantization error is higher

why.uk: DoRA розкладає вагу на вектор magnitude, який навчається окремо, і direction, до якого застосовують LoRA. Додаткові обчислення сповільнюють навчання і незлитий inference, а після злиття накладних витрат немає.
why.en: DoRA decomposes the weight into a magnitude vector, trained separately, and a direction to which LoRA is applied. The extra compute slows training and unmerged inference, while after merging there is no overhead.

#### 10

uk: Ви плануєте GRPO-навчання моделі з LoRA і обираєте rank. Що кажуть результати «LoRA Without Regret» про RL?
en: You plan GRPO training of a model with LoRA and are choosing the rank. What do the "LoRA Without Regret" results say about RL?

- [ ] uk: RL потребує rank не менше 256, бо policy gradient дуже шумний
  en: RL needs a rank of at least 256, because policy gradients are very noisy
- [ ] uk: LoRA для RL непридатна, і треба лише full fine-tuning
  en: LoRA is unsuitable for RL, and only full fine-tuning works
- [ ] uk: Rank для RL має дорівнювати rank, з яким робили SFT
  en: The RL rank must equal the rank used for SFT
- [x] uk: Навіть дуже малий rank зрівнюється з full fine-tuning
  en: Even a very small rank matches full fine-tuning

why.uk: Епізод RL дає лише кілька бітів інформації через скалярний reward, тож ємності навіть дуже малого rank вистачає. На SFT з великими обсягами нових знань low-rank адаптер, навпаки, упирається в ємність.
why.en: An RL episode carries only a few bits of information through a scalar reward, so even a very small rank has enough capacity. On SFT with large amounts of new knowledge, by contrast, a low-rank adapter runs out of capacity.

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

- uk: Завантажити `trl-lib/ultrafeedback_binarized` і надрукувати структуру одного прикладу (implicit prompt: `chosen`/`rejected` — повні списки повідомлень, prompt — перше повідомлення `user`). Написати Pydantic-схеми для цього формату і для explicit `prompt`/`chosen`/`rejected`, перетворити 1000 рядків в explicit формат і валідувати їх (0 помилок), а тестом показати, що рядок з однаковими `chosen` і `rejected` або без ролі `assistant` відхиляється; explicit-схему використати в Task 2.
  en: Load `trl-lib/ultrafeedback_binarized` and print one example's structure (implicit prompt: `chosen`/`rejected` are full message lists, the prompt is the first `user` message). Write Pydantic schemas for this format and for explicit `prompt`/`chosen`/`rejected`, convert 1000 rows to the explicit format and validate them (0 errors), and show with a test that a row with identical `chosen` and `rejected`, or with no `assistant` role, is rejected. Use the explicit schema in Task 2.
- uk: Згенерувати по 4 відповіді SFT-моделі з навички PEFT (Task 2) на 300 prompts з held-out частини датасету «Дані для fine-tuning» (Colab T4), оцінити їх judge з навички llm-as-judge (бали 1-10), скласти пари «найкраща / найгірша», відкинути нічиї і зберегти JSONL, валідний за схемою Task 1; надрукувати кількість пар і відкинутих. (Виклики judge на платному API, ~$1.)
  en: Generate 4 replies from the SFT model from the PEFT skill (Task 2) for each of 300 prompts from the held-out part of the "Fine-tuning data" dataset (Colab T4). Score them with the judge from the llm-as-judge skill (1-10), build "best / worst" pairs, drop ties, and save a JSONL that passes the Task 1 schema. Print the number of pairs and of dropped ties. (Judge calls on a paid API, ~$1.)
- uk: Навчити DPO з LoRA поверх SFT-моделі через `DPOTrainer` на парах з Task 2 з `beta` 0.05, 0.1 і 0.5 (по 1 епосі на Colab T4) і заповнити таблицю `beta, rewards/margins, rewards/accuracies, judge_score`, де judge_score — середній бал judge на 50 held-out prompts.
  en: Train DPO with LoRA on top of the SFT model via `DPOTrainer` on the Task 2 pairs with `beta` 0.05, 0.1 and 0.5 (1 epoch each on a Colab T4) and fill a table `beta, rewards/margins, rewards/accuracies, judge_score`, where judge_score is the mean judge score on 50 held-out prompts.
- uk: На 100 held-out prompts порахувати середню довжину відповідей (у токенах) SFT і найкращої DPO-моделі з Task 3, pairwise win rate DPO проти SFT через judge з перестановкою позицій, і окремо win rate лише на парах, де довжини відрізняються не більше ніж на 10%. (Платний API, < $0.5.)
  en: On 100 held-out prompts, compute the average reply length (in tokens) of SFT and of the best DPO model from Task 3, the pairwise win rate of DPO against SFT with a position-swapped judge, and separately the win rate only on pairs whose lengths differ by at most 10%. (Paid API, < $0.5.)
- uk: Перетворити оцінки judge з Task 2 у thumbs up (бал ≥ 7) / down (≤ 4) у непарному форматі `prompt`/`completion`/`label`, навчити KTO через `KTOTrainer` з тими ж LoRA-налаштуваннями і додати рядок KTO в таблицю Task 4 (win rate проти SFT і середня довжина).
  en: Turn the Task 2 judge scores into thumbs up (score ≥ 7) / down (≤ 4) in the unpaired `prompt`/`completion`/`label` format, train KTO with `KTOTrainer` using the same LoRA settings, and add a KTO row to the Task 4 table (win rate against SFT and average length).
- uk: Навчити `Qwen/Qwen2.5-0.5B-Instruct` через `GRPOTrainer` (200 кроків, Colab T4) на 200 синтетичних прикладах «текст → JSON з полями name, date, amount» з reward-функцією (+1 за валідний JSON, +1 за кожне правильне поле) і зберегти PNG-графіки середнього reward і частки валідного JSON по кроках.
  en: Train `Qwen/Qwen2.5-0.5B-Instruct` with `GRPOTrainer` (200 steps, Colab T4) on 200 synthetic "text → JSON with name, date, amount" examples, using a reward function (+1 for valid JSON, +1 per correct field). Save PNG plots of the mean reward and the share of valid JSON over the steps.

### Project

uk: Покращення SFT-моделі `Qwen/Qwen2.5-0.5B-Instruct` + LoRA з навички peft-lora (Task 2) через DPO: (1) pipeline генерує по 4 відповіді SFT-моделі на 300+ held-out prompts датасету з навички «Дані для fine-tuning», оцінює їх суддею з навички llm-as-judge, будує on-policy пари і зберігає їх як версіонований датасет (content hash і manifest); (2) DPO-адаптер навчається одним скриптом на Colab T4, а run з `beta`, `rewards/margins`, `rewards/accuracies` і кривими loss збережено в experiment tracker (trackio або W&B); (3) звіт містить pairwise win rate проти SFT зі зміною позицій на 100 held-out prompts з 95% bootstrap confidence interval, зміну середньої довжини відповідей у токенах і win rate лише на парах, чиї довжини відрізняються не більше ніж на 10%; (4) регресійний набір зі 100 prompts (50 безпечних, де відмова помилкова, і 50 з проханням відповісти JSON) перевіряє, що частка відмов не зросла, а частка валідного JSON не впала більше ніж на 2 п.п. (Платний API для судді, ~$1 з Haiku 5.5, ~$10 з Opus 5.5; Colab T4 безкоштовний.)
en: Improving the SFT model `Qwen/Qwen2.5-0.5B-Instruct` + LoRA from the peft-lora skill (Task 2) with DPO: (1) a pipeline samples 4 SFT replies for each of 300+ held-out prompts of the "Fine-tuning data" skill's dataset, scores them with the judge from the llm-as-judge skill, builds on-policy pairs and stores them as a versioned dataset (content hash and manifest); (2) the DPO adapter trains with one script on a Colab T4, and the run with `beta`, `rewards/margins`, `rewards/accuracies` and loss curves is stored in an experiment tracker (trackio or W&B); (3) a report gives the position-swapped pairwise win rate against SFT on 100 held-out prompts with a 95% bootstrap confidence interval, the change in average reply length in tokens, and the win rate only on pairs whose lengths differ by at most 10%; (4) a regression set of 100 prompts (50 harmless ones where a refusal is wrong and 50 that ask for a JSON answer) checks that the refusal rate did not rise and the share of valid JSON did not drop by more than 2 pp. (Paid API for the judge, ~$1 with Haiku 5.5, ~$10 with Opus 5.5; Colab T4 is free.)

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

#### 7

uk: У якому порядку йдуть етапи класичного RLHF, як в InstructGPT?
en: In what order do the stages of classic RLHF go, as in InstructGPT?

- [ ] uk: Reward model → PPO → SFT на найкращих відповідях після RL
  en: Reward model → PPO → SFT on the best replies after RL
- [x] uk: SFT → reward model на порівняннях → PPO з KL-штрафом
  en: SFT → reward model on comparisons → PPO with a KL penalty
- [ ] uk: PPO з людськими оцінками → SFT → reward model для eval
  en: PPO with human ratings → SFT → reward model for eval
- [ ] uk: SFT → DPO на парах → reward model для фільтрації даних
  en: SFT → DPO on pairs → reward model for filtering data

why.uk: Спершу SFT на демонстраціях, потім reward model навчається на людських порівняннях відповідей, а далі PPO оптимізує policy за цим reward з KL-штрафом до SFT-моделі.
why.en: First SFT on demonstrations, then a reward model is trained on human comparisons of replies, and then PPO optimises the policy against that reward with a KL penalty towards the SFT model.

#### 8

uk: Чого вчиться reward model на парах `chosen` / `rejected`?
en: What does a reward model learn from `chosen` / `rejected` pairs?

- [ ] uk: Генерувати `chosen` відповідь для заданого prompt
  en: To generate the `chosen` reply for a given prompt
- [ ] uk: Класифікувати prompt за темами для подальшого routing
  en: To classify prompts by topic for later routing to models
- [ ] uk: Передбачати довжину кращої відповіді в токенах
  en: To predict the length of the better reply in tokens
- [x] uk: Давати `chosen` вищу скалярну оцінку, ніж `rejected`
  en: To give `chosen` a higher scalar score than `rejected`

why.uk: Reward model видає одне число на пару «prompt + відповідь» і навчається за моделлю Bradley-Terry: loss `-log sigmoid(r_chosen - r_rejected)`. Важить лише різниця оцінок, а не їхній абсолютний рівень.
why.en: A reward model outputs one number per "prompt + reply" and is trained under the Bradley-Terry model: loss `-log sigmoid(r_chosen - r_rejected)`. Only the score difference matters, not the absolute level.

#### 9

uk: Навіщо в RLHF з PPO KL-штраф до reference model?
en: Why does RLHF with PPO add a KL penalty towards the reference model?

- [x] uk: Щоб policy трималася біля SFT-моделі й не експлуатувала reward model
  en: To keep the policy near the SFT model so it cannot exploit the reward model
- [ ] uk: Щоб reward model оновлювалася разом з policy під час кожного кроку RL
  en: To update the reward model together with the policy at every RL step
- [ ] uk: Щоб пришвидшити генерацію, повторно використовуючи KV cache reference model
  en: To speed up generation by reusing the reference model's KV cache
- [ ] uk: Щоб модель видавала довші відповіді, які люди оцінюють вище
  en: To make the model produce the longer replies that people tend to rate higher

why.uk: Reward model точна лише поблизу розподілу, на якому її навчали. KL-штраф не дає policy піти туди, де reward завищений, а мова деградує.
why.en: A reward model is accurate only near the distribution it was trained on. The KL penalty keeps the policy from drifting to where the reward is inflated and the language degrades.

#### 10

uk: Чим DPO на парах відрізняється від простого SFT лише на `chosen` відповідях?
en: How does DPO on pairs differ from plain SFT on the `chosen` replies only?

- [ ] uk: Нічим суттєвим: це той самий SFT на `chosen` з меншим learning rate
  en: Nothing essential: it is the same SFT on `chosen` with a lower learning rate
- [ ] uk: DPO вчиться лише на `rejected`, а `chosen` слугує тільки контекстом
  en: DPO learns only from `rejected`, while `chosen` serves just as context
- [x] uk: DPO ще й знижує `rejected` відносно `chosen`
  en: DPO also pushes `rejected` down relative to `chosen`
- [ ] uk: SFT на `chosen` потребує reward model, а DPO обходиться без неї
  en: SFT on `chosen` needs a reward model, while DPO does without one

why.uk: SFT лише підвищує ймовірність `chosen` і нічого не каже про погані відповіді. DPO оптимізує різницю log-ratio між `chosen` і `rejected`, тож модель отримує і сигнал «що робити», і сигнал «чого уникати».
why.en: SFT only raises the probability of `chosen` and says nothing about bad replies. DPO optimises the gap in log-ratios between `chosen` and `rejected`, so the model gets both a "do this" and an "avoid this" signal.

#### 11

uk: Як GRPO оцінює advantage відповіді без окремої value model?
en: How does GRPO estimate a reply's advantage without a separate value model?

- [ ] uk: Бере reward відповіді без змін, бо всі reward уже нормалізовані
  en: It uses the reply's reward as is, since all rewards are already normalised
- [x] uk: Порівнює reward відповіді із середнім по групі відповідей на той самий prompt
  en: It compares the reply's reward with the mean over the group of replies to that prompt
- [ ] uk: Порівнює reward з reward, який отримала відповідь reference model на той самий prompt
  en: It compares the reward with the reward of the reference model's reply to that prompt
- [ ] uk: Навчає reward model передбачати advantage на кожному токені відповіді
  en: It trains the reward model to predict the advantage at every token of the reply

why.uk: GRPO семплює групу відповідей на один prompt і рахує advantage як reward мінус середнє групи, зазвичай поділене на стандартне відхилення. Група замінює критика, що економить памʼять і обчислення.
why.en: GRPO samples a group of replies to one prompt and computes the advantage as the reward minus the group mean, usually divided by the standard deviation. The group replaces the critic, which saves memory and compute.

#### 12

uk: Що показує метрика `rewards/accuracies` у `DPOTrainer`?
en: What does the `rewards/accuracies` metric in `DPOTrainer` show?

- [ ] uk: Частку відповідей моделі, які judge визнав правильними
  en: The share of the model's replies that a judge rated correct
- [ ] uk: Точність reward model на окремому валідаційному наборі
  en: The accuracy of a reward model on a separate validation set
- [ ] uk: Частку токенів `chosen`, які модель передбачила точно
  en: The share of `chosen` tokens that the model predicted exactly right
- [x] uk: Частку пар, де implicit reward `chosen` вищий за `rejected`
  en: The share of pairs where `chosen` gets a higher implicit reward

why.uk: DPO рахує implicit reward кожної відповіді через log-ratio до reference, а `rewards/accuracies` — частка пар у batch, де `chosen` випереджає `rejected`. Це внутрішній сигнал навчання, а не оцінка якості відповідей.
why.en: DPO computes each reply's implicit reward from the log-ratio to the reference, and `rewards/accuracies` is the share of pairs in a batch where `chosen` beats `rejected`. It is an internal training signal, not a measure of reply quality.

#### 13

uk: Після DPO pairwise win rate нової моделі проти SFT-моделі, з нічиїми як половина перемоги, дорівнює 50%. Що це означає?
en: After DPO the pairwise win rate of the new model against the SFT model, with ties counted as half a win, is 50%. What does this mean?

- [x] uk: Judge у середньому не бачить різниці між моделями
  en: On average the judge sees no difference between the models
- [ ] uk: Нова модель правильно відповідає на половину prompts
  en: The new model answers half of the prompts correctly
- [ ] uk: DPO покращив половину відповідей і жодної не погіршив
  en: DPO improved half of the replies and made none worse
- [ ] uk: Нова модель удвічі краща за SFT за метрикою judge
  en: The new model is twice as good as SFT by the judge's metric

why.uk: Win rate — частка порівнянь, у яких judge обрав нову модель. 50% — рівень «без різниці», тож покращення видно лише тоді, коли win rate стабільно вище 50% з урахуванням довірчого інтервалу.
why.en: The win rate is the share of comparisons in which the judge picked the new model. 50% is the "no difference" level, so an improvement shows only when the win rate is reliably above 50% given its confidence interval.

#### 14

uk: Чим ORPO відрізняється від DPO?
en: How does ORPO differ from DPO?

- [ ] uk: Потребує окремо навченої reward model замість пар переваг
  en: It needs a separately trained reward model instead of preference pairs
- [ ] uk: Працює лише з непарними оцінками «добре / погано»
  en: It works only with unpaired "good / bad" labels
- [x] uk: Поєднує SFT loss і штраф на odds ratio без reference model
  en: It merges an SFT loss with an odds-ratio term and needs no reference
- [ ] uk: Генерує відповіді під час навчання і рахує reward тестами
  en: It generates replies during training and scores them with tests

why.uk: ORPO додає до NLL на `chosen` доданок, що збільшує odds `chosen` відносно `rejected`. Тож SFT і навчання на перевагах йдуть в одному етапі, і reference model не потрібна.
why.en: ORPO adds to the NLL on `chosen` a term that raises the odds of `chosen` relative to `rejected`. So SFT and preference training happen in one stage, and no reference model is needed.

#### 15

uk: Що змінює SimPO порівняно з DPO?
en: What does SimPO change compared with DPO?

- [ ] uk: Замінює пари на групи з восьми відповідей і рахує advantage в групі
  en: It replaces pairs with groups of eight replies and computes a group advantage
- [x] uk: Бере середню log-ймовірність відповіді як reward, без reference model
  en: It uses the reply's average log-probability as the reward, with no reference
- [ ] uk: Додає value model, щоб оцінювати кожен токен відповіді окремо
  en: It adds a value model to score each token of the reply separately
- [ ] uk: Навчає reference model паралельно з policy замість її заморожування
  en: It trains the reference model alongside the policy instead of freezing it

why.uk: SimPO нормалізує log-ймовірність відповіді на її довжину і додає цільовий margin між `chosen` і `rejected`. Reference model не потрібна, а нормалізація зменшує вигоду від довгих відповідей.
why.en: SimPO normalises a reply's log-probability by its length and adds a target margin between `chosen` and `rejected`. No reference model is needed, and the normalisation reduces the payoff from long replies.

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

#### 5

uk: У GRPO на складних задачах більшість груп мають однаковий reward 0 для всіх відповідей, і середній reward майже не росте. Чому і що робити?
en: In GRPO on hard tasks most groups have the same reward of 0 for every reply, and the mean reward barely grows. Why, and what do you do?

- [ ] uk: Замалий KL-штраф; підняти `beta`, щоб policy трималася ближче до reference model
  en: The KL penalty is too small; raise `beta` to keep the policy closer to the reference model
- [ ] uk: Reward 0 означає помилку в reward-функції; замінити її на judge
  en: A reward of 0 means the reward function is broken; replace it with a judge
- [x] uk: Однаковий reward у групі дає нульовий advantage; відібрати задачі під рівень моделі
  en: Equal rewards in a group give zero advantage; pick tasks that suit the model's level
- [ ] uk: Модель перенавчилася на легких задачах; зменшити кількість відповідей у групі
  en: The model overfitted on easy tasks; reduce the number of replies per group

why.uk: Advantage у GRPO рахується відносно середнього групи, тож коли всі відповіді однаково погані (або однаково добрі), градієнта немає. Допомагає відбір prompts з частковою успішністю, більша група або часткові reward.
why.en: GRPO computes advantage relative to the group mean, so when every reply is equally bad (or equally good) there is no gradient. Selecting prompts with partial success, a larger group or partial rewards helps.

#### 6

uk: GRPO-reward дає 1 за валідний JSON і 0 інакше. Через 200 кроків майже 100% відповідей валідні, але більшість — `{}` або обʼєкти з порожніми полями. Що сталося і як виправити?
en: A GRPO reward gives 1 for valid JSON and 0 otherwise. After 200 steps almost 100% of replies are valid, but most are `{}` or objects with empty fields. What happened, and how do you fix it?

- [x] uk: Reward hacking неповної reward-функції; додати reward за правильність полів
  en: Reward hacking of an incomplete reward function; add a reward for correct fields
- [ ] uk: Замала група відповідей; збільшити її, і модель сама почне заповнювати поля
  en: The group is too small; enlarge it and the model will start filling fields itself
- [ ] uk: Модель забула формат завдання; повернутися до SFT і прибрати GRPO
  en: The model forgot the task format; go back to SFT and drop GRPO
- [ ] uk: Learning rate завеликий; зменшити його і повторити з тією самою функцією
  en: The learning rate is too high; lower it and rerun with the same function

why.uk: Модель знайшла найдешевший спосіб отримати максимальний reward, який нічого не каже про корисність. Reward має перевіряти те, що справді важливо: наявність і правильність полів, а не лише синтаксис.
why.en: The model found the cheapest way to get the maximum reward, which says nothing about usefulness. The reward must check what actually matters, the presence and correctness of fields, not just syntax.

#### 7

uk: Чому RLHF з PPO і reward model вимагає значно більше GPU-ресурсів, ніж DPO на тих самих даних?
en: Why does RLHF with PPO and a reward model need far more GPU resources than DPO on the same data?

- [ ] uk: PPO працює лише з full fine-tuning, а DPO — лише з LoRA-адаптерами
  en: PPO works only with full fine-tuning, while DPO works only with LoRA adapters
- [ ] uk: PPO потребує набагато більше людських пар переваг, ніж DPO на тих самих задачах
  en: PPO needs far more human preference pairs than DPO does for the same task
- [ ] uk: PPO рахує loss і градієнти у fp32, а DPO — у bf16
  en: PPO computes the loss and gradients in fp32, while DPO uses bf16
- [x] uk: PPO тримає policy, reference, reward і value models і генерує в циклі
  en: PPO holds policy, reference, reward and value models and generates in the loop

why.uk: У PPO в памʼяті чотири моделі, а кожен крок потребує генерації відповідей policy. DPO навчається офлайн на готових парах і потребує лише policy та reference, яку з LoRA можна отримати вимкненням адаптера.
why.en: PPO keeps four models in memory, and every step needs the policy to generate replies. DPO trains offline on ready pairs and needs only the policy and the reference, which with LoRA comes from disabling the adapter.

#### 8

uk: Під час PPO reward від reward model росте весь час, а win rate на held-out prompts за незалежним judge спершу зростав, а після кроку 1500 почав падати. Що робити?
en: During PPO the reward-model reward rises the whole time, while the win rate on held-out prompts by an independent judge first grew and then started falling after step 1500. What do you do?

- [ ] uk: Навчати далі, бо reward model точніша за judge і зростання reward важливіше
  en: Keep training, because the reward model is more accurate than the judge and reward growth matters more
- [x] uk: Це overoptimization: зупинитися біля піку, посилити KL і оновити reward model
  en: This is overoptimization: stop near the peak, raise the KL, refresh the reward model
- [ ] uk: Зменшити KL-штраф, щоб policy швидше дійшла до максимуму reward
  en: Lower the KL penalty so the policy reaches the reward maximum faster
- [ ] uk: Прибрати held-out eval, бо він суперечить метриці навчання
  en: Drop the held-out eval, since it contradicts the training metric

why.uk: Proxy reward росте монотонно, а справжня якість після певного зсуву від reference падає. Рятують early stopping за незалежним eval, сильніший KL-штраф і перенавчання reward model на відповідях нової policy.
why.en: The proxy reward rises monotonically, while true quality falls after a certain drift from the reference. Early stopping on an independent eval, a stronger KL penalty and retraining the reward model on the new policy's replies help.

#### 9

uk: Двоє анотаторів незалежно розмітили ті самі 2000 пар і погодилися лише у 60%. Розбіжності переважно на парах майже рівної якості. Як готувати дані для DPO?
en: Two annotators independently labelled the same 2000 pairs and agreed on only 60%. Disagreements are mostly on pairs of nearly equal quality. How do you prepare the data for DPO?

- [ ] uk: Взяти всі пари з міткою першого анотатора, бо так даних буде найбільше
  en: Take all pairs with the first annotator's label, since that gives the most data
- [ ] uk: Для спірних пар брати довшу відповідь як `chosen`, щоб мітка була детермінована
  en: For disputed pairs take the longer reply as `chosen` so the label is deterministic
- [ ] uk: Дублювати спірні пари в обох напрямках, щоб модель бачила обидві думки
  en: Duplicate disputed pairs in both directions so the model sees both opinions
- [x] uk: Відкинути спірні й майже рівні пари, лишивши ті, де перевага очевидна
  en: Drop disputed and near-tied pairs, keeping those with a clear preference

why.uk: Шумні мітки на майже рівних парах дають суперечливий градієнт і вчать випадковим ознакам. Менший набір з чіткою перевагою зазвичай дає кращий DPO, а правило «довша = краща» прямо вчить length bias.
why.en: Noisy labels on near-tied pairs give conflicting gradients and teach spurious features. A smaller set with clear preferences usually gives better DPO, while a "longer = better" rule directly teaches length bias.

#### 10

uk: Після першого раунду DPO на on-policy парах win rate проти SFT зріс, але другий прохід на тих самих парах майже нічого не дав. Що логічно зробити далі?
en: After a first round of DPO on on-policy pairs the win rate against SFT rose, but a second pass on the same pairs gave almost nothing. What is the logical next step?

- [ ] uk: Зменшити `beta` до 0.001, щоб модель сильніше підлаштувалася під ті самі пари
  en: Lower `beta` to 0.001 so the model fits the same pairs more strongly
- [x] uk: Згенерувати нові пари з оновленої моделі, розмітити їх і провести ще раунд
  en: Generate new pairs from the updated model, label them and run another round
- [ ] uk: Поміняти reference на початкову base-модель без SFT і повторити навчання
  en: Swap the reference for the original base model without SFT and retrain
- [ ] uk: Перейти на KTO на тих самих парах, розбивши їх на окремі оцінки
  en: Switch to KTO on the same pairs, splitting them into separate labels

why.uk: Після раунду DPO старі пари стають off-policy для нової моделі і несуть мало нового сигналу. Iterative DPO повторює цикл «генерація → розмітка → DPO», щоразу цілячись у поточні помилки моделі.
why.en: After a DPO round the old pairs become off-policy for the new model and carry little new signal. Iterative DPO repeats the "generate → label → DPO" loop, each time targeting the model's current mistakes.
