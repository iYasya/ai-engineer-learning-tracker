# Inference / Model Serving Engineer

uk: Inference / Model Serving Engineer
en: Inference / Model Serving Engineer
order: 7

## Summary

uk: Розгортає open-weight LLM на власних GPU: обирає залізо, налаштовує inference-сервери (vLLM, SGLang) з OpenAI-compatible API, квантизує моделі та оптимізує throughput і latency. Відповідає за вартість токена, дотримання latency SLO і стабільність inference-кластера в production.
en: Deploys open-weight LLMs on its own GPUs: picks the hardware, configures inference servers (vLLM, SGLang) with an OpenAI-compatible API, quantizes models and optimises throughput and latency. Owns the cost per token, the latency SLOs and the stability of the inference fleet in production.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| async-python | 2 | 3 |
| testing | 2 | 3 |
| backend-api | 2 | 3 |
| docker-ci | 3 | 4 |
| ml-basics | 2 | 3 |
| llm-basics | 3 | 4 |
| pytorch | 2 | 3 |
| llm-apis | 2 | 2 |
| llm-cost-latency | 2 | 3 |
| eval-design | 1 | 2 |
| hf-transformers | 1 | 2 |
| peft-lora | 0 | 2 |
| kubernetes | 2 | 3 |
| llm-observability | 1 | 3 |
| gpu-fundamentals | 3 | 4 |
| model-serving | 3 | 4 |
| quantization | 3 | 4 |
| inference-optimization | 3 | 4 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: gpu-fundamentals

uk: Основи GPU для inference
en: GPU fundamentals for inference
requires: ml-basics, pytorch

### Description

uk: Як влаштований GPU з погляду inference: HBM і on-chip памʼять, пікові FLOPs проти memory bandwidth, arithmetic intensity і roofline-модель. Типи даних (fp32, bf16, fp16, fp8) і байти на параметр, розрахунок VRAM під ваги, KV cache та накладні витрати, базові поняття CUDA (kernels, драйвер і CUDA runtime), `nvidia-smi` та звʼязок між GPU (NVLink, PCIe).
en: How a GPU looks from the inference point of view: HBM and on-chip memory, peak FLOPs versus memory bandwidth, arithmetic intensity and the roofline model. Data types (fp32, bf16, fp16, fp8) and bytes per parameter, sizing VRAM for weights, KV cache and overhead, CUDA basics (kernels, the driver and the CUDA runtime), `nvidia-smi` and GPU interconnects (NVLink, PCIe).

### Sources

- [NVIDIA: GPU Performance Background User's Guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/index.html)
- [NVIDIA: CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/index.html)
- [PyTorch: CUDA semantics](https://docs.pytorch.org/docs/stable/notes/cuda.html)
- [PyTorch: Understanding CUDA memory usage](https://docs.pytorch.org/docs/stable/torch_cuda_memory.html)
- [Horace He: Making Deep Learning Go Brrrr From First Principles](https://horace.io/brrr_intro.html)
- [How to Scale Your Model: All About Rooflines](https://jax-ml.github.io/scaling-book/roofline/)

### Tasks

- uk: Зібрати паспорт доступного GPU (локального або хмарного) через `nvidia-smi` і `torch.cuda.get_device_properties`: обсяг VRAM, compute capability, кількість SM, а з datasheet — пікові bf16 TFLOPS і memory bandwidth.
  en: Build a spec sheet of an available GPU (local or cloud) with `nvidia-smi` and `torch.cuda.get_device_properties`: VRAM, compute capability, SM count, and from the datasheet the peak bf16 TFLOPS and memory bandwidth.
- uk: Порахувати памʼять під ваги моделі на 7-8B параметрів у fp32, bf16, int8 та int4, а потім завантажити її в bf16 і порівняти розрахунок із `torch.cuda.memory_allocated()`.
  en: Compute the weight memory of a 7-8B model in fp32, bf16, int8 and int4, then load it in bf16 and compare the estimate with `torch.cuda.memory_allocated()`.
- uk: Виміряти час множення bf16-матриць розміром від 256 до 8192 через `torch.cuda.Event`, порахувати досягнуті TFLOPS і побудувати графік відносно пікових.
  en: Time bf16 matrix multiplications from 256 to 8192 in size with `torch.cuda.Event`, compute the achieved TFLOPS and plot them against the peak.
- uk: Виміряти фактичну memory bandwidth на поелементному додаванні великих тензорів, порахувати arithmetic intensity цієї операції та matmul і розмістити обидві на roofline-графіку свого GPU.
  en: Measure the real memory bandwidth with an elementwise add of large tensors, compute the arithmetic intensity of that op and of a matmul, and place both on a roofline plot of your GPU.
- uk: За `config.json` моделі (кількість шарів, `num_key_value_heads`, `head_dim`, dtype) порахувати розмір KV cache на один токен і скільки послідовностей по 8k токенів вміститься на GPU 24 GB і 80 GB після ваг.
  en: From a model's `config.json` (layer count, `num_key_value_heads`, `head_dim`, dtype) compute the KV cache size per token and how many 8k-token sequences fit on a 24 GB and an 80 GB GPU after the weights.
- uk: Записати memory snapshot через `torch.cuda.memory._record_memory_history` під час генерації і за ним пояснити, з чого складається пікове використання памʼяті.
  en: Record a memory snapshot with `torch.cuda.memory._record_memory_history` during generation and use it to explain what the peak memory usage consists of.

### Project

uk: CLI-калькулятор «чи влізе модель на GPU»: (1) за `config.json` моделі, параметрами GPU, dtype, довжиною контексту та кількістю одночасних запитів виводить памʼять під ваги, KV cache і запас та мінімальний ступінь tensor parallelism; (2) оцінює верхню межу швидкості decode для одного запиту з memory bandwidth; (3) прогноз памʼяті порівняно з виміряним `torch.cuda.max_memory_allocated()` для двох моделей, розбіжність пояснена в README; (4) unit-тести покривають моделі з MHA і з GQA.
en: A "will the model fit on the GPU" CLI calculator: (1) from a model's `config.json`, GPU specs, dtype, context length and concurrency it outputs the memory for weights, KV cache and headroom and the minimum tensor-parallel degree; (2) it estimates the upper bound of single-request decode speed from memory bandwidth; (3) the memory forecast is compared with the measured `torch.cuda.max_memory_allocated()` for two models, with the gap explained in the README; (4) unit tests cover models with MHA and with GQA.

### Quiz: basic

#### 1

uk: Скільки памʼяті приблизно займуть лише ваги моделі на 7B параметрів у bf16?
en: Roughly how much memory do the weights alone of a 7B-parameter model take in bf16?

- [ ] 7 GB
- [x] 14 GB
- [ ] 28 GB
- [ ] 3.5 GB

why.uk: bf16 — це 2 байти на параметр, тож 7B параметрів займають близько 14 GB. 28 GB було б у fp32, 3.5 GB — в int4. KV cache і активації потребують памʼяті понад це.
why.en: bf16 is 2 bytes per parameter, so 7B parameters take about 14 GB. 28 GB would be fp32 and 3.5 GB int4. The KV cache and activations need memory on top of that.

#### 2

uk: Чому decode для одного запиту зазвичай обмежений memory bandwidth, а не FLOPs?
en: Why is single-request decode usually limited by memory bandwidth rather than FLOPs?

- [ ] uk: GPU виконує decode на CUDA cores, а не на tensor cores
  en: The GPU runs decode on CUDA cores instead of tensor cores
- [ ] uk: Кожен новий токен потребує повторного prefill усього prompt
  en: Every new token requires a fresh prefill of the whole prompt
- [ ] uk: Під час decode ваги лежать у RAM хоста і щокроку йдуть через PCIe
  en: Decode keeps the weights in host RAM and streams them over PCIe
- [x] uk: Для кожного токена читаються всі ваги, а обчислень на байт дуже мало
  en: Every token reads all the weights, with very little compute per byte

why.uk: На кроці decode з batch 1 модель читає з HBM усі ваги, а виконує лише близько 2 FLOPs на параметр. Arithmetic intensity низька, тож швидкість визначає bandwidth. KV cache якраз і прибирає потребу в повторному prefill.
why.en: A batch-1 decode step reads every weight from HBM yet does only about 2 FLOPs per parameter. Arithmetic intensity is low, so bandwidth sets the speed. The KV cache is exactly what removes the need to re-run prefill.

#### 3

uk: Що таке arithmetic intensity операції?
en: What is the arithmetic intensity of an operation?

- [ ] uk: Частка часу, коли tensor cores зайняті роботою
  en: The share of time the tensor cores are busy
- [x] uk: FLOPs на байт трафіку памʼяті
  en: FLOPs per byte of memory traffic
- [ ] uk: Кількість FLOPs, яку GPU виконує за секунду
  en: The number of FLOPs the GPU performs per second
- [ ] uk: Відношення пікових FLOPs GPU до його ціни за годину
  en: The ratio of a GPU's peak FLOPs to its hourly price

why.uk: Arithmetic intensity — це FLOPs на байт трафіку памʼяті. Якщо вона нижча за відношення пікових FLOPs до bandwidth для цього GPU, операція memory-bound, якщо вища — compute-bound. Це і є суть roofline-моделі.
why.en: Arithmetic intensity is FLOPs per byte of memory traffic. Below the GPU's ratio of peak FLOPs to bandwidth an op is memory-bound; above it, compute-bound. That is the core of the roofline model.

#### 4

uk: `nvidia-smi` показує GPU-Util 100%. Що це насправді означає?
en: `nvidia-smi` shows GPU-Util at 100%. What does that actually mean?

- [ ] uk: Усі SM увесь інтервал рахують на своїй піковій потужності
  en: All SMs are computing at peak throughput for the whole period
- [ ] uk: Уся VRAM зайнята і нові запити не вмістяться
  en: All VRAM is taken and new requests will not fit
- [x] uk: Увесь інтервал вимірювання на GPU працював хоча б один kernel
  en: At least one kernel ran on the GPU for the whole sample period
- [ ] uk: GPU досяг ліміту енергоспоживання і знижує частоти
  en: The GPU hit its power limit and is lowering clocks

why.uk: GPU-Util — це частка часу, коли виконувався хоча б один kernel, а не частка задіяних SM чи FLOPs. Один маленький kernel може дати 100% при мізерному реальному навантаженні, тому для inference дивляться на tokens/s і досягнуті FLOPs чи bandwidth.
why.en: GPU-Util is the share of time at least one kernel was running, not the share of SMs or FLOPs in use. One small kernel can show 100% with tiny real load, so for inference you look at tokens/s and achieved FLOPs or bandwidth.

#### 5

uk: Модель перейшла з MHA з 32 heads на GQA з 8 KV heads при тому самому `head_dim`. Що стається з KV cache на токен?
en: A model moves from MHA with 32 heads to GQA with 8 KV heads at the same `head_dim`. What happens to the KV cache per token?

- [x] uk: Зменшується в 4 рази
  en: It shrinks 4 times
- [ ] uk: Залишається таким самим
  en: It stays the same
- [ ] uk: Зменшується в 32 рази
  en: It shrinks 32 times
- [ ] uk: Зростає через групування heads
  en: It grows because of head grouping

why.uk: KV cache на токен дорівнює 2 (K і V) × шари × KV heads × `head_dim` × байти на елемент. Query heads на нього не впливають, тож 8 KV heads замість 32 дають у 4 рази менше памʼяті.
why.en: The KV cache per token is 2 (K and V) × layers × KV heads × `head_dim` × bytes per element. Query heads do not count, so 8 KV heads instead of 32 give 4 times less memory.

#### 6

uk: Чим bf16 відрізняється від fp16?
en: How does bf16 differ from fp16?

- [ ] uk: bf16 займає 1 байт, а fp16 — 2 байти
  en: bf16 takes 1 byte while fp16 takes 2 bytes
- [ ] uk: bf16 точніший, бо має більше біт mantissa
  en: bf16 is more precise, with more mantissa bits
- [ ] uk: bf16 — цілочисельний формат для quantization
  en: bf16 is an integer format for quantization
- [x] uk: bf16 має діапазон fp32, але менше біт mantissa
  en: bf16 has the fp32 range but fewer mantissa bits

why.uk: Обидва формати займають 2 байти. bf16 має 8 біт exponent, як fp32, тому рідко переповнюється, але має лише 7 біт mantissa проти 10 у fp16. Через це більшість сучасних LLM навчають і запускають у bf16.
why.en: Both formats take 2 bytes. bf16 has 8 exponent bits like fp32, so it rarely overflows, but only 7 mantissa bits versus 10 in fp16. That is why most modern LLMs are trained and served in bf16.

### Quiz: advanced

#### 1

uk: Модель на 70B параметрів у bf16 розгорнули на 2 GPU по 80 GB з tensor parallelism. Ваги влазять. Яка головна проблема?
en: A 70B model in bf16 is deployed on 2 GPUs of 80 GB with tensor parallelism. The weights fit. What is the main problem?

- [ ] uk: Tensor parallelism не працює для моделей понад 30B
  en: Tensor parallelism does not work for models above 30B
- [x] uk: Під KV cache майже не лишається памʼяті
  en: Almost no memory is left for the KV cache
- [ ] uk: Два GPU в bf16 дадуть гіршу якість, ніж один у fp32
  en: Two GPUs in bf16 give worse quality than one in fp32
- [ ] uk: Модель працюватиме вдвічі повільніше, ніж на одному GPU
  en: The model will run twice as slow as on a single GPU

why.uk: Ваги займають близько 140 GB із 160 GB, а ще потрібні активації, CUDA graphs і накладні витрати. На KV cache лишаються одиниці гігабайтів, тому concurrency і довжина контексту дуже малі. Рішення — більше GPU, quantization або менша модель.
why.en: The weights take about 140 GB of 160 GB, and activations, CUDA graphs and overhead need room too. Only a few gigabytes remain for the KV cache, so concurrency and context length are tiny. The fixes are more GPUs, quantization or a smaller model.

#### 2

uk: Модель на 8B вільно вміщається на одному GPU 48 GB. У вас 4 такі GPU, зʼєднані лише через PCIe. Як отримати максимальний сумарний throughput?
en: An 8B model comfortably fits on one 48 GB GPU. You have 4 such GPUs connected only by PCIe. How do you get the highest total throughput?

- [ ] uk: Tensor parallelism на 4 GPU, щоб кожен шар рахувався вчетверо швидше
  en: Tensor parallelism over 4 GPUs so every layer runs four times faster
- [ ] uk: Pipeline parallelism на 4 GPU, щоб розділити шари між картами
  en: Pipeline parallelism over 4 GPUs to split the layers across cards
- [ ] uk: Один GPU для prefill і три для decode в одному інстансі
  en: One GPU for prefill and three for decode in a single instance
- [x] uk: Чотири незалежні репліки за load balancer
  en: Four independent replicas behind a load balancer

why.uk: Tensor parallelism робить all-reduce на кожному шарі, і через PCIe комунікація зʼїдає виграш. Якщо модель влазить на один GPU, незалежні репліки дають майже лінійний ріст throughput без міжкарткового трафіку. TP виправданий, коли модель не влазить або потрібна менша latency на швидкому NVLink.
why.en: Tensor parallelism runs an all-reduce in every layer, and over PCIe the communication eats the gain. When the model fits on one GPU, independent replicas scale throughput almost linearly with no cross-GPU traffic. TP pays off when the model does not fit or when lower latency is needed over fast NVLink.

#### 3

uk: Збільшення batch з 1 до 32 одночасних запитів дало майже в 20 разів більше tokens/s, а latency на токен майже не зросла. Чому?
en: Going from 1 to 32 concurrent requests gave almost 20 times more tokens/s, while per-token latency barely grew. Why?

- [x] uk: Ваги читаються один раз на крок для всього batch
  en: Weights are read once per step for the whole batch
- [ ] uk: Inference-сервер кешує відповіді на однакові запити всередині batch
  en: The inference server caches replies to identical requests inside the batch
- [ ] uk: При більшому batch GPU автоматично підвищує тактову частоту
  en: With a larger batch the GPU automatically raises its clock speed
- [ ] uk: Запити в batch обробляються на різних SM повністю незалежно
  en: Requests in a batch run fully independently on different SMs

why.uk: На кроці decode найдорожче — прочитати ваги, і для batch це робиться один раз. Більший batch підвищує arithmetic intensity, тому throughput росте майже лінійно, доки крок не стане compute-bound або не забракне памʼяті під KV cache, після чого росте і latency.
why.en: The costly part of a decode step is reading the weights, and a batch does that once. A larger batch raises arithmetic intensity, so throughput grows almost linearly until the step becomes compute-bound or KV cache memory runs out, after which latency grows too.

#### 4

uk: Внутрішній асистент на моделі 3B отримує кілька запитів на хвилину. Команда хоче взяти H100, «бо він найшвидший». Що варто врахувати?
en: An internal assistant on a 3B model gets a few requests per minute. The team wants an H100 "because it is the fastest". What should you consider?

- [ ] uk: Малі моделі не запускаються на дешевших GPU через брак tensor cores
  en: Small models do not run on cheaper GPUs because they lack tensor cores
- [ ] uk: H100, найімовірніше, дешевший за токен, бо швидше закінчує кожен запит
  en: An H100 is most likely cheaper per token, since it finishes each request sooner
- [x] uk: Менший GPU, найімовірніше, дешевший за токен при такому трафіку
  en: A smaller GPU is most likely cheaper per token at this traffic
- [ ] uk: Для малої моделі краще кілька H100 з tensor parallelism
  en: For a small model several H100s with tensor parallelism are better

why.uk: Вартість токена — це ціна GPU-години, поділена на реально згенеровані токени. При низькому трафіку дорогий GPU майже весь час простоює, а модель 3B вміщається й на картці на 24 GB. Порівнюють ціну й latency на своєму навантаженні, а не пікові характеристики.
why.en: Cost per token is the GPU-hour price divided by the tokens actually generated. At low traffic an expensive GPU sits idle almost all the time, while a 3B model fits on a 24 GB card. Compare price and latency on your own load, not peak specs.

## Skill: model-serving

uk: Serving LLM
en: LLM serving
requires: gpu-fundamentals, docker-ci

### Description

uk: Запуск open-weight моделей в inference-серверах vLLM і SGLang (TGI зараз у maintenance mode) з OpenAI-compatible API: chat templates, streaming, continuous batching. Ключові параметри сервера (`--max-model-len`, `--gpu-memory-utilization`, `--tensor-parallel-size`), стратегії parallelism (tensor, pipeline, data, expert) і коли яку обирати, serving Mixture-of-Experts моделей (активні проти загальних параметрів), GPU-контейнери, кеш ваг і холодний старт, health checks, Prometheus-метрики, autoscaling та serving кількох LoRA-адаптерів.
en: Running open-weight models in the vLLM and SGLang inference servers (TGI is now in maintenance mode) behind an OpenAI-compatible API: chat templates, streaming, continuous batching. Key server settings (`--max-model-len`, `--gpu-memory-utilization`, `--tensor-parallel-size`), parallelism strategies (tensor, pipeline, data and expert parallelism and when to use each), serving Mixture-of-Experts models (active versus total parameters), GPU containers, weight caching and cold starts, health checks, Prometheus metrics, autoscaling and serving several LoRA adapters.

### Sources

- [vLLM: Online serving (OpenAI-compatible server)](https://docs.vllm.ai/en/latest/serving/online_serving/)
- [vLLM: Using Docker](https://docs.vllm.ai/en/latest/deployment/docker/)
- [vLLM: Production metrics](https://docs.vllm.ai/en/latest/usage/metrics/)
- [SGLang documentation](https://docs.sglang.io/)
- [NVIDIA Container Toolkit: Installation guide](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)
- [Anyscale: How continuous batching enables 23x throughput in LLM inference](https://www.anyscale.com/blog/continuous-batching-llm-inference)

### Tasks

- uk: Запустити малу instruct-модель через `vllm serve` у Docker з `--gpus all` і викликати її офіційним клієнтом `openai` зі зміненим `base_url` у streaming і звичайному режимі.
  en: Run a small instruct model with `vllm serve` in Docker with `--gpus all` and call it with the official `openai` client and a changed `base_url`, both streaming and non-streaming.
- uk: Запустити сервер з різними `--max-model-len` і `--gpu-memory-utilization`, знайти в логах старту розмір KV cache та максимальну concurrency і пояснити, як вони змінюються.
  en: Start the server with different `--max-model-len` and `--gpu-memory-utilization` values, find the KV cache size and maximum concurrency in the startup logs and explain how they change.
- uk: Надіслати одну розмову через `/v1/chat/completions` і через `/v1/completions` з prompt, зібраним `tokenizer.apply_chat_template`, переконатися, що `usage.prompt_tokens` збігаються, і показати, що ламається з неправильним template.
  en: Send one conversation through `/v1/chat/completions` and through `/v1/completions` with a prompt built by `tokenizer.apply_chat_template`, confirm that `usage.prompt_tokens` match, and show what breaks with a wrong template.
- uk: Додати в docker compose volume для кешу ваг і healthcheck на `/health`, виміряти холодний старт із завантаженням ваг і теплий старт з кешу.
  en: Add a weight-cache volume and a healthcheck on `/health` to docker compose, then measure a cold start that downloads the weights and a warm start from the cache.
- uk: Під навантаженням зібрати з `/metrics` значення `vllm:num_requests_running`, `vllm:num_requests_waiting` і `vllm:kv_cache_usage_perc` та побудувати їхні графіки в Grafana.
  en: Under load, scrape `vllm:num_requests_running`, `vllm:num_requests_waiting` and `vllm:kv_cache_usage_perc` from `/metrics` and chart them in Grafana.
- uk: Запустити ту саму модель у SGLang і переключити на неї клієнтський код, змінивши лише конфіг, а потім порівняти відповіді та tokens/s на однакових запитах.
  en: Run the same model in SGLang and switch the client code to it by changing config only, then compare answers and tokens/s on identical requests.
- uk: Для open-weight MoE-моделі порахувати памʼять під ваги за загальними й за активними параметрами, запустити її на доступних GPU (можна орендований) з tensor parallelism, а за підтримки вашою версією vLLM ще й з expert parallelism, і порівняти памʼять та throughput; письмово пояснити, коли обрали б pipeline або data parallelism.
  en: For an open-weight MoE model, compute the weight memory from total and from active parameters, run it on available GPUs (a rented one is fine) with tensor parallelism, and with expert parallelism too if your vLLM version supports it, then compare memory and throughput; explain in writing when you would pick pipeline or data parallelism.

### Project

uk: Self-hosted LLM endpoint для внутрішніх сервісів: (1) docker compose з vLLM зафіксованої версії, volume для кешу ваг і healthcheck, стартує однією командою; (2) API захищене ключем і доступне через reverse proxy з таймаутами, а наявний застосунок переходить на нього зміною лише `base_url` і назви моделі; (3) дашборд Prometheus і Grafana з running/waiting requests, використанням KV cache і TTFT; (4) звіт навантажувального тесту з максимальною concurrency, за якої p95 TTFT вкладається в заданий SLO.
en: A self-hosted LLM endpoint for internal services: (1) docker compose with a pinned vLLM version, a weight-cache volume and a healthcheck starts with one command; (2) the API is protected by a key and exposed through a reverse proxy with timeouts, and an existing app moves to it by changing only `base_url` and the model name; (3) a Prometheus and Grafana dashboard shows running/waiting requests, KV cache usage and TTFT; (4) a load-test report gives the maximum concurrency at which p95 TTFT stays within a set SLO.

### Quiz: basic

#### 1

uk: Що таке continuous batching?
en: What is continuous batching?

- [ ] uk: Запити збираються в batch фіксованого розміру і чекають, поки повністю завершиться весь batch
  en: Requests are grouped into a fixed-size batch and wait until the whole batch finishes
- [x] uk: Нові запити входять у batch на кожному кроці генерації, а завершені з нього виходять
  en: New requests join the batch at every generation step and finished ones leave it
- [ ] uk: Сервер безперервно перезапускає модель, щоб звільнити памʼять GPU
  en: The server keeps restarting the model to free GPU memory
- [ ] uk: Клієнт надсилає кілька prompts одним HTTP-запитом
  en: The client sends several prompts in one HTTP request

why.uk: Статичний batch чекає на найдовшу відповідь, і GPU простоює. Continuous (iteration-level) batching планує роботу на кожному кроці decode, тому короткі запити не чекають довгих, а throughput зростає в рази.
why.en: A static batch waits for the longest reply while the GPU idles. Continuous (iteration-level) batching schedules work at every decode step, so short requests do not wait for long ones and throughput rises several times over.

#### 2

uk: Що задає `--gpu-memory-utilization` у vLLM?
en: What does `--gpu-memory-utilization` set in vLLM?

- [ ] uk: Цільове середнє завантаження обчислень GPU для scheduler
  en: The target average compute load of the GPU for the scheduler
- [ ] uk: Ліміт памʼяті на один запит у частках від VRAM
  en: The memory limit per request as a share of VRAM
- [ ] uk: Частку запитів, які обробляються на GPU, а не на CPU
  en: The share of requests processed on the GPU rather than the CPU
- [x] uk: Частку VRAM під ваги, активації та KV cache
  en: The VRAM share for weights, activations and KV cache

why.uk: vLLM займає вказану частку памʼяті GPU під ваги, активації та KV cache і заздалегідь виділяє під KV cache все, що лишилось. Тому більше значення дає більше одночасних запитів, але менше запасу для інших процесів на тому самому GPU.
why.en: vLLM claims the given share of GPU memory for weights, activations and the KV cache and pre-allocates everything left over to the KV cache. A higher value gives more concurrent requests but less headroom for other processes on the same GPU.

#### 3

uk: Застосунок працює з OpenAI API через офіційний SDK. Що мінімально треба змінити, щоб він ходив у власний vLLM-сервер?
en: An app talks to the OpenAI API through the official SDK. What is the minimum change to make it use your own vLLM server?

- [ ] uk: Перейти на сирі HTTP-виклики, бо SDK — лише для OpenAI
  en: Use raw HTTP calls, since the SDK only talks to OpenAI
- [ ] uk: Встановити окремий SDK vLLM і перейти на його методи
  en: Install a separate vLLM SDK and switch to its methods
- [x] uk: Вказати `base_url` сервера, назву моделі та його API-ключ
  en: Set the server's `base_url`, the model name and its API key
- [ ] uk: Конвертувати запити у формат `/generate` вручну
  en: Convert requests to the `/generate` format by hand

why.uk: vLLM і SGLang реалізують OpenAI-compatible endpoints, тож офіційний клієнт працює після зміни `base_url`, моделі та ключа. Різниця може бути в підтримці окремих параметрів, тому їх варто перевірити тестами.
why.en: vLLM and SGLang implement OpenAI-compatible endpoints, so the official client works after changing `base_url`, the model and the key. Support for individual parameters may differ, so check them with tests.

#### 4

uk: Чому для instruct-моделі важливий правильний chat template?
en: Why does an instruct model need the correct chat template?

- [x] uk: Він відповідає формату ролей і спецтокенів, на якому навчали модель
  en: It matches the role and special-token format the model was trained on
- [ ] uk: Без template сервер не порахує кількість токенів prompt у запиті
  en: Without a template the server cannot count a request's prompt tokens
- [ ] uk: Template шифрує prompt між клієнтом і сервером
  en: The template encrypts the prompt between the client and the server
- [ ] uk: Template потрібен лише для streaming-відповідей
  en: The template is needed only for streaming replies

why.uk: Chat template перетворює messages на рядок зі спецтокенами, які модель бачила під час instruction tuning. Неправильний template дає дивні відповіді, нескінченну генерацію або ігнорування `system` prompt без жодної помилки.
why.en: The chat template turns messages into a string with the special tokens the model saw during instruction tuning. A wrong template gives odd answers, endless generation or an ignored `system` prompt without any error.

#### 5

uk: Контейнер з vLLM не бачить GPU. Що потрібно на хості?
en: A vLLM container cannot see the GPU. What does the host need?

- [ ] uk: Повний CUDA Toolkit на хості, змонтований у контейнер
  en: The full CUDA Toolkit on the host, mounted into the container
- [ ] uk: Запуск контейнера з `--privileged` замість спеціального runtime
  en: Running the container with `--privileged` instead of a special runtime
- [ ] uk: Таку саму версію PyTorch на хості, як у контейнері
  en: The same PyTorch version on the host as in the container
- [x] uk: Драйвер NVIDIA, NVIDIA Container Toolkit і `--gpus`
  en: The NVIDIA driver, NVIDIA Container Toolkit and `--gpus`

why.uk: CUDA runtime і бібліотеки вже є в образі, а з хоста потрібен лише драйвер. NVIDIA Container Toolkit прокидає GPU і драйвер у контейнер, коли його запускають з `--gpus`. Драйвер має бути не старішим, ніж вимагає версія CUDA в образі.
why.en: The CUDA runtime and libraries are already in the image; the host only needs the driver. The NVIDIA Container Toolkit passes the GPU and driver into the container when it runs with `--gpus`. The driver must be at least as new as the image's CUDA version requires.

#### 6

uk: Що насамперед покращує streaming відповіді через SSE?
en: What does streaming a reply over SSE improve first of all?

- [ ] uk: Загальний час генерації відповіді на сервері
  en: The total generation time on the server
- [x] uk: Час до першого видимого тексту для користувача
  en: The time until the user sees the first text
- [ ] uk: Кількість запитів, які GPU обробляє одночасно в batch
  en: The number of requests the GPU handles at once in a batch
- [ ] uk: Вартість генерації одного токена
  en: The cost of generating one token

why.uk: Зі streaming користувач бачить перші токени через TTFT, а не після завершення всієї відповіді. Загальний час, throughput і вартість від цього майже не змінюються.
why.en: With streaming the user sees the first tokens after TTFT instead of after the whole reply. Total time, throughput and cost barely change.

### Quiz: advanced

#### 1

uk: Ви налаштовуєте autoscaling для vLLM-реплік. GPU-Util майже завжди 90-100%. На яку метрику масштабуватися?
en: You are setting up autoscaling for vLLM replicas. GPU-Util is almost always 90-100%. Which metric do you scale on?

- [ ] uk: GPU-Util, знизивши поріг масштабування до 50%
  en: GPU-Util, with the threshold lowered to 50%
- [ ] uk: Використання CPU контейнера
  en: The container's CPU usage
- [ ] uk: Кількість відкритих HTTP-зʼєднань на load balancer
  en: The number of open HTTP connections on the load balancer
- [x] uk: Довжина черги (`num_requests_waiting`) і TTFT проти SLO
  en: Queue length (`num_requests_waiting`) and TTFT vs SLO

why.uk: GPU-Util показує, що kernels працюють, а не наскільки сервер перевантажений. Черга, що росте, і TTFT, що виходить за SLO, прямо показують брак потужності. Кількість зʼєднань не враховує довжину prompts і відповідей.
why.en: GPU-Util shows that kernels are running, not how overloaded the server is. A growing queue and TTFT breaking the SLO directly show missing capacity. Connection counts ignore prompt and reply lengths.

#### 2

uk: Нова репліка стартує понад 5 хвилин, і autoscaling не встигає за піками. Що допоможе найбільше?
en: A new replica takes over 5 minutes to start, and autoscaling cannot keep up with peaks. What helps most?

- [ ] uk: Перейти на GPU з більшою памʼяттю
  en: Move to a GPU with more memory
- [x] uk: Кешувати ваги локально і тримати мінімум теплих реплік
  en: Cache weights locally and keep a warm minimum of replicas
- [ ] uk: Вимкнути healthcheck, щоб репліка раніше брала трафік
  en: Skip the healthcheck so the replica gets traffic sooner
- [ ] uk: Зменшити `--max-model-len` для швидшого старту моделі
  en: Lower `--max-model-len` so the model loads faster

why.uk: Холодний старт складається з завантаження десятків гігабайтів ваг, ініціалізації та прогріву. Локальний кеш ваг прибирає найдовшу частину, а мінімум теплих реплік покриває піки, поки стартують нові. Без healthcheck трафік піде на репліку, яка ще не готова.
why.en: A cold start is downloading tens of gigabytes of weights plus initialisation and warm-up. A local weight cache removes the longest part, and a warm minimum of replicas covers peaks while new ones start. Without a healthcheck traffic hits a replica that is not ready yet.

#### 3

uk: Команда підняла `--max-num-seqs` до 512, щоб збільшити throughput. Throughput зріс, але p95 inter-token latency стала неприйнятною. Що відбувається?
en: The team raised `--max-num-seqs` to 512 to increase throughput. Throughput grew, but p95 inter-token latency became unacceptable. What is happening?

- [x] uk: Більший batch подовжує кожен крок decode для всіх
  en: A larger batch makes each decode step longer for every request
- [ ] uk: vLLM обробляє запити понад ліміт послідовно, а не в batch
  en: vLLM processes requests over the limit sequentially, not in a batch
- [ ] uk: Сервер почав відкидати запити, і клієнти роблять retries
  en: The server started rejecting requests and clients are retrying
- [ ] uk: Більший `--max-num-seqs` вимикає continuous batching
  en: A larger `--max-num-seqs` turns off continuous batching

why.uk: Кожен крок decode генерує по токену для всіх активних запитів, і з великим batch він стає compute-bound та довшим. Це компроміс throughput проти latency: ліміт обирають за SLO на ITL, а не за максимумом tokens/s.
why.en: Each decode step produces one token for every active request, and with a large batch it becomes compute-bound and longer. It is a throughput-versus-latency trade-off: pick the limit by the ITL SLO, not by peak tokens/s.

#### 4

uk: У вас 10 fine-tuned варіантів однієї базової моделі (LoRA), кожен з невеликим трафіком. Як їх обслуговувати?
en: You have 10 fine-tuned variants of one base model (LoRA), each with low traffic. How do you serve them?

- [ ] uk: Окремий vLLM-деплой зі злитими вагами для кожного варіанта
  en: A separate vLLM deployment with merged weights for each variant
- [ ] uk: Один деплой, який перезапускається з потрібним адаптером на запит
  en: One deployment that restarts with the needed adapter per request
- [ ] uk: Злити всі адаптери в одну модель і вибирати варіант через prompt
  en: Merge all adapters into one model and pick the variant via the prompt
- [x] uk: Одна базова модель із multi-LoRA, адаптер на кожен запит
  en: One base model with multi-LoRA, an adapter per request

why.uk: vLLM з `--enable-lora` тримає одну копію базових ваг і застосовує різні адаптери до запитів в одному batch. Адаптер обирають полем `model` у запиті. Десять повних деплоїв займуть десять GPU, які переважно простоюють, а злиття адаптерів змішує їхню поведінку.
why.en: vLLM with `--enable-lora` keeps one copy of the base weights and applies different adapters to requests in the same batch. The adapter is picked by the request's `model` field. Ten full deployments would take ten mostly idle GPUs, and merging the adapters blends their behaviour.

## Skill: quantization

uk: Quantization моделей
en: Model quantization
requires: gpu-fundamentals

### Description

uk: Weight-only quantization (W8A16, W4A16) проти quantization ваг і активацій (W8A8, FP8), 4-бітні floating-point формати MXFP4 і NVFP4 (microscaling-блоки зі спільним scale, апаратна підтримка на новіших GPU, зокрема Blackwell, їх використовують у релізах open-weight моделей), методи GPTQ і AWQ, bitsandbytes (int8, NF4) і GGUF для llama.cpp. Calibration data, outliers в активаціях, quantization KV cache, а також оцінка втрати якості через perplexity і задачі вашого домену.
en: Weight-only quantization (W8A16, W4A16) versus quantizing weights and activations (W8A8, FP8), the 4-bit floating-point formats MXFP4 and NVFP4 (microscaling blocks with a shared scale, hardware support on newer GPUs such as Blackwell, used in open-weight model releases), the GPTQ and AWQ methods, bitsandbytes (int8, NF4) and GGUF for llama.cpp. Calibration data, activation outliers, KV cache quantization, and measuring quality loss through perplexity and tasks from your own domain.

### Sources

- [Hugging Face Transformers: Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview)
- [vLLM: Quantization](https://docs.vllm.ai/en/latest/features/quantization/index.html)
- [LLM Compressor](https://github.com/vllm-project/llm-compressor)
- [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323)
- [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/abs/2306.00978)
- [SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models](https://arxiv.org/abs/2211.10438)

### Tasks

- uk: Завантажити ту саму модель на 7-8B у bf16, 8-bit і 4-bit NF4 через `BitsAndBytesConfig` і записати для кожного варіанта памʼять GPU та tokens/s генерації.
  en: Load the same 7-8B model in bf16, 8-bit and 4-bit NF4 via `BitsAndBytesConfig` and record GPU memory and generation tokens/s for each variant.
- uk: Квантизувати модель у W4A16 через LLM Compressor (GPTQ або AWQ) на 256-512 calibration-прикладах зі свого домену і запустити результат у vLLM.
  en: Quantize a model to W4A16 with LLM Compressor (GPTQ or AWQ) using 256-512 calibration samples from your domain and serve the result in vLLM.
- uk: Порахувати perplexity на WikiText-2 або на текстах свого домену для bf16, int8 та int4 версій з однаковою довжиною контексту і stride.
  en: Compute perplexity on WikiText-2 or your own domain texts for bf16, int8 and int4 versions with the same context length and stride.
- uk: Прогнати bf16 і int4 версії через задачу з lm-evaluation-harness (наприклад, GSM8K) і через 100 власних прикладів, виписати випадки, де відповіді розійшлися.
  en: Run the bf16 and int4 versions through an lm-evaluation-harness task (for example, GSM8K) and through 100 of your own examples, and list the cases where answers diverge.
- uk: Конвертувати модель у GGUF, квантизувати в Q8_0 і Q4_K_M через llama.cpp та порівняти розмір файлу й tokens/s на CPU.
  en: Convert a model to GGUF, quantize it to Q8_0 and Q4_K_M with llama.cpp and compare file size and CPU tokens/s.
- uk: Увімкнути у vLLM `--kv-cache-dtype fp8` на GPU, що це підтримує, і порівняти максимальну concurrency з логів старту та якість на своєму eval.
  en: Turn on `--kv-cache-dtype fp8` in vLLM on a GPU that supports it and compare the maximum concurrency from the startup logs and the quality on your eval.
- uk: Порівняти FP8- або FP4-чекпойнт (MXFP4 чи NVFP4) з int4 AWQ або GPTQ тієї ж моделі за якістю на своєму eval і throughput у vLLM, наскільки дозволяє наявне залізо (можна орендований GPU), а в нотатках вказати, чи кернели були нативними для цього GPU.
  en: Compare an FP8 or FP4 checkpoint (MXFP4 or NVFP4) with an int4 AWQ or GPTQ one of the same model on quality on your eval and throughput in vLLM, as far as the available hardware allows (a rented GPU is fine), and note whether the kernels were native for that GPU.

### Project

uk: Дослідження quantization для конкретної моделі та задачі: (1) щонайменше три варіанти (bf16, int8 або FP8, int4 GPTQ чи AWQ) запускаються однаковим vLLM-конфігом; (2) таблиця з памʼяттю, максимальною concurrency, throughput і p50 latency для кожного варіанта; (3) якість на доменному eval з 200+ прикладів і perplexity, із розбивкою за сегментами (наприклад, мова або тип запиту); (4) обґрунтована рекомендація з порогом якості, а всі скрипти відтворюють результати однією командою.
en: A quantization study for a specific model and task: (1) at least three variants (bf16, int8 or FP8, int4 GPTQ or AWQ) run with the same vLLM config; (2) a table with memory, maximum concurrency, throughput and p50 latency for each variant; (3) quality on a domain eval of 200+ examples and perplexity, broken down by segment (for example, language or request type); (4) a justified recommendation with a quality threshold, and every script reproduces the results with one command.

### Quiz: basic

#### 1

uk: Скільки приблизно займуть ваги моделі на 8B параметрів у int4?
en: Roughly how much do the weights of an 8B-parameter model take in int4?

- [ ] 1 GB
- [ ] 8 GB
- [x] 4 GB
- [ ] 16 GB

why.uk: int4 — це пів байта на параметр, тож 8B параметрів займають близько 4 GB плюс трохи на scales і шари, які зазвичай не квантизують (embeddings, `lm_head`). 8 GB було б в int8, 16 GB — у bf16.
why.en: int4 is half a byte per parameter, so 8B parameters take about 4 GB plus a little for scales and the layers usually left unquantized (embeddings, `lm_head`). 8 GB would be int8 and 16 GB bf16.

#### 2

uk: Чому weight-only quantization (W4A16) прискорює decode з малим batch?
en: Why does weight-only quantization (W4A16) speed up decode at small batch sizes?

- [ ] uk: Матричні множення виконуються в int4, вчетверо швидше за bf16
  en: Matrix multiplications run in int4, 4 times faster than bf16
- [x] uk: З памʼяті на кожен токен читається в кілька разів менше байтів
  en: Several times fewer bytes are read from memory for every token
- [ ] uk: Квантизована модель генерує коротші відповіді
  en: A quantized model generates shorter replies
- [ ] uk: Квантизація прибирає потребу в KV cache
  en: Quantization removes the need for a KV cache

why.uk: Decode з малим batch обмежений bandwidth, а int4-ваги займають у 4 рази менше байтів, ніж bf16. Обчислення при цьому йдуть у 16 бітах після dequantization, тож виграш дає саме менший трафік памʼяті.
why.en: Small-batch decode is bandwidth-bound, and int4 weights take 4 times fewer bytes than bf16. The math still runs in 16 bits after dequantization, so the gain comes from less memory traffic.

#### 3

uk: Навіщо GPTQ та AWQ потрібні calibration data?
en: Why do GPTQ and AWQ need calibration data?

- [ ] uk: Щоб донавчити модель на новому домені під час квантизації
  en: To fine-tune the model on a new domain during quantization
- [ ] uk: Щоб перевірити, що квантизована модель проходить benchmarks
  en: To check that the quantized model passes benchmarks
- [ ] uk: Щоб вибрати, які шари видалити з моделі заради памʼяті
  en: To choose which layers to prune from the model to save memory
- [x] uk: Щоб мінімізувати похибку шарів на типових активаціях
  en: To minimise layer error on typical input activations

why.uk: Обидва методи пропускають невелику вибірку типових текстів через модель і за статистикою активацій підбирають квантизовані ваги чи scales так, щоб вихід шарів змінився якомога менше. Це не навчання і не eval, а вибірка має бути схожою на реальний трафік.
why.en: Both methods pass a small sample of typical texts through the model and use activation statistics to choose quantized weights or scales so layer outputs change as little as possible. It is neither training nor eval, and the sample should resemble real traffic.

#### 4

uk: Який формат файлів моделі є рідним для llama.cpp?
en: Which model file format is native to llama.cpp?

- [x] GGUF
- [ ] ONNX
- [ ] TorchScript
- [ ] TensorRT engine

why.uk: llama.cpp працює з GGUF: один файл містить ваги в обраному типі quantization (наприклад, Q4_K_M), tokenizer і метадані. ONNX, TorchScript і TensorRT engines належать до інших runtime.
why.en: llama.cpp works with GGUF: one file holds the weights in the chosen quantization type (for example, Q4_K_M), the tokenizer and metadata. ONNX, TorchScript and TensorRT engines belong to other runtimes.

#### 5

uk: Чому квантизувати активації LLM в int8 складніше, ніж ваги?
en: Why is quantizing LLM activations to int8 harder than quantizing weights?

- [ ] uk: Активації зберігаються в fp32, а ваги вже в bf16
  en: Activations are stored in fp32 while weights are already in bf16
- [ ] uk: Активації не потрапляють у tensor cores
  en: Activations never reach the tensor cores
- [x] uk: Активації мають канали-outliers з великими значеннями
  en: Activations have outlier channels with very large values
- [ ] uk: Активацій у моделі завжди значно більше, ніж параметрів
  en: A model has far more activations than weights

why.uk: У великих LLM окремі канали активацій мають значення на порядки більші за решту, і спільна шкала int8 втрачає точність для інших. LLM.int8() обробляє outliers окремо, а SmoothQuant переносить складність з активацій на ваги.
why.en: In large LLMs some activation channels hold values orders of magnitude larger than the rest, and a shared int8 scale loses precision for the others. LLM.int8() handles outliers separately, and SmoothQuant moves the difficulty from activations to weights.

#### 6

uk: Після int4 quantization perplexity зросла лише на 2%. Чи можна вважати якість збереженою?
en: After int4 quantization perplexity rose by only 2%. Can you consider quality preserved?

- [ ] uk: Так, perplexity повністю відображає якість генерації
  en: Yes, perplexity fully reflects generation quality
- [x] uk: Ні, окремі навички можуть просісти значно сильніше
  en: No, specific skills can drop much more
- [ ] uk: Так, якщо perplexity рахували на WikiText-2
  en: Yes, if perplexity was computed on WikiText-2
- [ ] uk: Ні, бо perplexity для квантизованих моделей не рахується
  en: No, because perplexity cannot be computed for quantized models

why.uk: Perplexity усереднює якість передбачення по всьому тексту й може приховати сильну деградацію в математиці, коді, довгому контексті чи неанглійських мовах. Рішення приймають за eval на своїх задачах.
why.en: Perplexity averages prediction quality over all text and can hide strong degradation in maths, code, long context or non-English languages. Decide using evals on your own tasks.

### Quiz: advanced

#### 1

uk: Int4 AWQ-модель дала 2x прискорення при одному запиті, але при високій concurrency виграш майже зник. Чому?
en: An int4 AWQ model gave a 2x speed-up for a single request, but at high concurrency the gain almost vanished. Why?

- [ ] uk: vLLM вимикає quantization, коли batch перевищує ліміт
  en: vLLM turns quantization off when the batch exceeds a limit
- [ ] uk: Квантизовані ваги не вміщаються в кеш L2 при великому batch
  en: Quantized weights stop fitting in L2 cache at large batch
- [x] uk: Decode з великим batch compute-bound, а W4A16 рахує в 16 бітах
  en: Large-batch decode is compute-bound; W4A16 computes in 16 bits
- [ ] uk: AWQ працює лише з batch розміром 1
  en: AWQ only works with a batch size of 1

why.uk: Weight-only quantization економить трафік памʼяті, а це важливо, поки decode memory-bound. З ростом batch вузьким місцем стають обчислення, які йдуть у 16 бітах плюс dequantization. Для compute-bound навантаження краще підходить W8A8 або FP8 на GPU з апаратною підтримкою.
why.en: Weight-only quantization saves memory traffic, which matters while decode is memory-bound. As the batch grows, compute becomes the bottleneck, and it runs in 16 bits plus dequantization. For a compute-bound load W8A8 or FP8 on a GPU with hardware support fits better.

#### 2

uk: Після переходу на int4 якість впала лише для україномовних користувачів. Калібрували на англійських текстах. Що робити?
en: After moving to int4, quality dropped only for Ukrainian-speaking users. Calibration used English texts. What do you do?

- [x] uk: Переквантизувати на даних, схожих на трафік, з eval за сегментами
  en: Re-quantize with calibration data like real traffic, eval per segment
- [ ] uk: Додати в `system` prompt вимогу уважніше писати українською
  en: Add a `system` prompt rule to answer in Ukrainian more carefully
- [ ] uk: Збільшити calibration-вибірку англійських текстів у 10 разів
  en: Make the English calibration set 10 times larger
- [ ] uk: Перейти з AWQ на GPTQ, бо він не залежить від мови
  en: Switch from AWQ to GPTQ, because it does not depend on language

why.uk: Calibration data визначають, які ваги й канали метод вважає важливими, тому вибірка лише англійською гірше зберігає поведінку на інших мовах. GPTQ теж використовує calibration. Eval за сегментами показує такі регресії до релізу.
why.en: Calibration data decide which weights and channels the method treats as important, so an English-only sample preserves behaviour in other languages less well. GPTQ uses calibration too. Per-segment evals catch such regressions before release.

#### 3

uk: Модель на 70B у bf16 працює на 4 GPU по 80 GB. Пропонують int4 на 1 GPU. Що з цього правда?
en: A 70B model in bf16 runs on 4 GPUs of 80 GB. Someone proposes int4 on 1 GPU. Which statement is true?

- [ ] uk: Int4 гарантує ту саму якість, бо GPTQ і AWQ майже без втрат
  en: Int4 guarantees the same quality because GPTQ and AWQ are nearly lossless
- [ ] uk: Це може знизити вартість, але лише після quantization-aware training моделі
  en: It can cut cost, but only after quantization-aware training of the model
- [ ] uk: Варіант нереальний, бо 70B в int4 не вміщається в 80 GB
  en: The option is unrealistic, because 70B in int4 does not fit in 80 GB
- [x] uk: Це може в рази знизити вартість, але треба перевірити на своєму eval
  en: The option can cut cost several times, but it must be checked on your eval

why.uk: 70B в int4 — це близько 35-40 GB, тож на одному GPU 80 GB лишається місце під KV cache, і зникає комунікація tensor parallelism. Але якість залежить від моделі, методу й задач, тому рішення ухвалюють за eval і навантажувальним тестом, а не за загальними твердженнями.
why.en: 70B in int4 is about 35-40 GB, so one 80 GB GPU still has room for the KV cache, and tensor-parallel communication disappears. Quality depends on the model, method and tasks, so the decision is made on evals and a load test, not on general claims.

#### 4

uk: Що насамперед дає FP8 KV cache порівняно з bf16 KV cache?
en: What does an FP8 KV cache give first of all compared with a bf16 KV cache?

- [ ] uk: Удвічі менший розмір ваг моделі в памʼяті GPU
  en: Model weights half the size in GPU memory
- [ ] uk: Швидший prefill завдяки FP8-матмулам
  en: Faster prefill thanks to FP8 matmuls
- [x] uk: Удвічі більше токенів у KV cache на кожен GB
  en: Twice as many cached tokens per GB of memory
- [ ] uk: Гарантовано ідентичні відповіді з меншою памʼяттю
  en: Guaranteed identical answers with less memory

why.uk: FP8 займає 1 байт замість 2, тож у ту саму памʼять влазить приблизно вдвічі більше токенів: більше одночасних запитів або довший контекст. Ваги це не зачіпає, а якість, особливо на довгому контексті, треба перевірити eval.
why.en: FP8 takes 1 byte instead of 2, so about twice as many tokens fit in the same memory: more concurrent requests or longer context. It does not touch the weights, and quality, especially on long contexts, has to be checked with evals.

#### 5

uk: Команда хоче запустити NVFP4-чекпойнт на парку A100 заради швидкості 4-бітних матмулів. Що тут не так?
en: A team wants to run an NVFP4 checkpoint on a fleet of A100s for the speed of 4-bit matmuls. What is wrong with this?

- [ ] uk: A100 має FP4 tensor cores, треба лише оновити драйвер
  en: The A100 has FP4 tensor cores, only the driver needs updating
- [x] uk: Нативні FP4-матмули потребують новіших GPU, як Blackwell
  en: Native FP4 matmuls need newer GPUs such as Blackwell
- [ ] uk: Блоковий scale в NVFP4 неможливо застосувати до ваг моделі
  en: NVFP4 block scales cannot be applied to model weights
- [ ] uk: NVFP4 дає ту саму швидкість на будь-якому GPU, лише файл менший
  en: NVFP4 gives the same speed on any GPU, only the file is smaller

why.uk: MXFP4 і NVFP4 зберігають 4-бітні значення з блоковим scale, але апаратне прискорення FP4 є на новіших GPU (Blackwell). На A100 у кращому разі лишається економія памʼяті з dequantization, а часто формат взагалі не підтримується, тож швидкість треба міряти, а для такого парку обирати int4 AWQ або GPTQ чи FP8-аналог залежно від підтримки.
why.en: MXFP4 and NVFP4 store 4-bit values with a block scale, but hardware acceleration of FP4 exists on newer GPUs (Blackwell). On an A100 at best you keep the memory savings with dequantization, and often the format is not supported at all, so speed has to be measured, and for such a fleet you pick int4 AWQ or GPTQ or an FP8 option depending on support.

## Skill: inference-optimization

uk: Оптимізація inference
en: Inference optimization
requires: model-serving, quantization

### Description

uk: Prefill і decode, KV cache та PagedAttention, prefix caching, chunked prefill, FlashAttention і speculative decoding (draft model, n-gram, EAGLE, MTP). Метрики TTFT, TPOT (середній час на токен у запиті), ITL (розподіл пауз між токенами), throughput і goodput, MoE-моделі та parallelism (tensor, pipeline, data, expert), методика бенчмарків на реалістичному навантаженні, профілювання kernels і disaggregated prefill/decode.
en: Prefill and decode, the KV cache and PagedAttention, prefix caching, chunked prefill, FlashAttention and speculative decoding (draft model, n-gram, EAGLE, MTP). The TTFT, TPOT (average time per token within a request), ITL (the distribution of gaps between tokens), throughput and goodput metrics, MoE models and parallelism (tensor, pipeline, data, expert), benchmarking on realistic load, kernel profiling and disaggregated prefill/decode.

### Sources

- [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
- [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
- [SARATHI: Efficient LLM Inference by Piggybacking Decodes with Chunked Prefills](https://arxiv.org/abs/2308.16369)
- [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized LLM Serving](https://arxiv.org/abs/2401.09670)
- [vLLM: Optimization and tuning](https://docs.vllm.ai/en/latest/configuration/optimization/)
- [vLLM: `vllm bench serve`](https://docs.vllm.ai/en/latest/cli/bench/serve/)

### Tasks

- uk: Виміряти окремо вартість prefill і decode: змінювати довжину input від 512 до 16k токенів з output в 1 токен, а потім output від 1 до 512 при фіксованому input, і вивести час на токен для кожної фази.
  en: Measure prefill and decode cost separately: vary input length from 512 to 16k tokens with a 1-token output, then output from 1 to 512 at a fixed input, and derive the per-token time for each phase.
- uk: Через `vllm bench serve` на датасеті з реалістичними довжинами (наприклад, ShareGPT) виміряти TTFT, TPOT та output throughput при кількох `--request-rate` і побудувати криву latency проти throughput.
  en: With `vllm bench serve` on a dataset with realistic lengths (for example, ShareGPT) measure TTFT, TPOT and output throughput at several `--request-rate` values and plot latency against throughput.
- uk: Надіслати 200 запитів зі спільним system prompt на 2k токенів з увімкненим і вимкненим prefix caching і порівняти TTFT та hit rate за `vllm:prefix_cache_hits` і `vllm:prefix_cache_queries`.
  en: Send 200 requests sharing a 2k-token system prompt with prefix caching on and off, and compare TTFT and the hit rate from `vllm:prefix_cache_hits` and `vllm:prefix_cache_queries`.
- uk: Налаштувати speculative decoding через `--speculative-config` (n-gram або draft model) і виміряти acceptance rate та ITL при concurrency 1 і 32.
  en: Configure speculative decoding with `--speculative-config` (n-gram or a draft model) and measure the acceptance rate and ITL at concurrency 1 and 32.
- uk: Перебрати `--max-num-seqs` і `--max-num-batched-tokens` та знайти конфіг із максимальним goodput, тобто throughput запитів, що вкладаються в SLO на p95 TTFT і ITL.
  en: Sweep `--max-num-seqs` and `--max-num-batched-tokens` and find the config with the highest goodput, meaning the throughput of requests that meet the p95 TTFT and ITL SLO.
- uk: Профілювати генерацію моделі з Hugging Face через `torch.profiler` і визначити топ CUDA kernels та їхню частку часу окремо для prefill і decode.
  en: Profile generation of a Hugging Face model with `torch.profiler` and identify the top CUDA kernels and their share of time separately for prefill and decode.

### Project

uk: Звіт з оптимізації inference для однієї моделі та реального навантаження: (1) відтворюваний benchmark harness з розподілом довжин input/output, схожим на production, і явними SLO на TTFT та ITL; (2) baseline і щонайменше три оптимізації (наприклад, prefix caching, quantization, speculative decoding, параметри batching), кожна виміряна окремо; (3) для кожного конфігу goodput і вартість 1M output-токенів за ціною GPU-години; (4) фінальний конфіг закріплено регресійним бенчмарком зі скриптом, який падає при виході за пороги.
en: An inference optimization report for one model and a real workload: (1) a reproducible benchmark harness with an input/output length distribution resembling production and explicit TTFT and ITL SLOs; (2) a baseline and at least three optimizations (for example, prefix caching, quantization, speculative decoding, batching settings), each measured separately; (3) goodput and the cost of 1M output tokens at the GPU-hour price for every config; (4) the final config is locked in with a regression benchmark script that fails when the thresholds are breached.

### Quiz: basic

#### 1

uk: Яка фаза генерації в основному визначає TTFT, якщо черги немає?
en: Which generation phase mainly determines TTFT when there is no queue?

- [ ] uk: Decode усіх токенів відповіді
  en: Decoding all the reply tokens
- [ ] uk: Detokenization останнього токена
  en: Detokenization of the last token
- [x] uk: Prefill усього prompt
  en: Prefill of the whole prompt
- [ ] uk: Завантаження ваг моделі в GPU
  en: Loading the model weights into the GPU

why.uk: Перед першим токеном модель має обробити весь prompt і заповнити KV cache, тож TTFT росте з довжиною input. Ваги завантажуються один раз при старті сервера, а не на кожен запит.
why.en: Before the first token the model has to process the whole prompt and fill the KV cache, so TTFT grows with input length. Weights are loaded once at server start, not per request.

#### 2

uk: Що зберігає KV cache?
en: What does the KV cache store?

- [x] uk: Keys і values attention для вже оброблених токенів
  en: Attention keys and values for tokens already processed
- [ ] uk: Готові відповіді на запити, які вже надходили з тим самим prompt
  en: Ready replies to requests that came in earlier with the same prompt
- [ ] uk: Ваги моделі, скопійовані ближче до tensor cores
  en: Model weights copied closer to the tensor cores
- [ ] uk: Token IDs запиту для повторної tokenization
  en: The request's token IDs for re-tokenization

why.uk: На кожному кроці decode новий токен звертається через attention до всіх попередніх. KV cache зберігає їхні keys і values, щоб не рахувати їх заново, і саме він займає більшу частину змінної памʼяті сервера.
why.en: At every decode step the new token attends to all previous ones. The KV cache keeps their keys and values so they are not recomputed, and it takes most of the server's variable memory.

#### 3

uk: Яку проблему розвʼязує PagedAttention?
en: What problem does PagedAttention solve?

- [ ] uk: Повільне обчислення softmax в attention на довгих послідовностях
  en: Slow softmax computation in attention on long sequences
- [ ] uk: Неможливість запускати моделі без tensor parallelism
  en: The inability to run models without tensor parallelism
- [ ] uk: Втрату якості під час quantization KV cache
  en: Quality loss during KV cache quantization
- [x] uk: Втрати памʼяті KV cache через фрагментацію
  en: Wasted KV cache memory from fragmentation

why.uk: Без paging кожному запиту резервують суцільний шматок під максимальну довжину, і більша частина простоює. PagedAttention ділить KV cache на блоки фіксованого розміру, які виділяються на вимогу, тому вміщається більше запитів і можна ділити спільні префікси.
why.en: Without paging each request reserves a contiguous chunk for the maximum length, and most of it sits unused. PagedAttention splits the KV cache into fixed-size blocks allocated on demand, so more requests fit and shared prefixes can be reused.

#### 4

uk: Чи змінює коректно реалізований speculative decoding розподіл відповідей цільової моделі?
en: Does correctly implemented speculative decoding change the target model's output distribution?

- [ ] uk: Так, відповіді стають ближчими до draft-моделі
  en: Yes, answers drift closer to the draft model
- [x] uk: Ні, цільова модель перевіряє кожен токен чернетки
  en: No, the target model verifies every drafted token
- [ ] uk: Так, тому його вмикають лише з `temperature` = 0
  en: Yes, which is why it is only enabled with `temperature` = 0
- [ ] uk: Ні, бо draft-модель лише прогріває KV cache
  en: No, because the draft model only warms up the KV cache

why.uk: Draft пропонує кілька токенів, а цільова модель перевіряє їх одним forward pass і через rejection sampling приймає лише сумісні з її розподілом. Тому якість та сама, а змінюється лише швидкість (з точністю до числових ефектів).
why.en: The draft proposes several tokens and the target model checks them in one forward pass, using rejection sampling to accept only tokens consistent with its distribution. Quality stays the same and only speed changes (up to numerical effects).

#### 5

uk: Що вимірює TPOT?
en: What does TPOT measure?

- [ ] uk: Час від надсилання запиту до першого токена
  en: The time from sending a request to the first token
- [ ] uk: Сумарну кількість токенів, які сервер генерує за секунду для всіх запитів
  en: The total number of tokens the server generates per second across all requests
- [x] uk: Середній час на один output-токен після першого в межах запиту
  en: The average time per output token after the first one within a request
- [ ] uk: Час обробки одного токена prompt під час prefill
  en: The time to process one prompt token during prefill

why.uk: TPOT (time per output token) — це (час відповіді мінус TTFT) / (кількість токенів мінус 1) для запиту, тобто те, як швидко «друкується» відповідь. ITL (inter-token latency) — це розподіл пауз між сусідніми токенами: його середнє близьке до TPOT, але p95/p99 показують затримки й нерівномірність. Сумарні tokens/s сервера — це throughput, а час до першого токена — TTFT.
why.en: TPOT (time per output token) is (response time minus TTFT) / (tokens minus 1) for a request, that is, how fast a reply "types out". ITL (inter-token latency) is the distribution of gaps between adjacent tokens: its mean is close to TPOT, but p95/p99 expose stalls and jitter. The server's total tokens/s is throughput, and the time to the first token is TTFT.

#### 6

uk: Коли prefix caching дає найбільший ефект?
en: When does prefix caching give the biggest effect?

- [ ] uk: Коли всі запити короткі й унікальні
  en: When all requests are short and unique
- [ ] uk: Коли відповіді довгі, а prompts короткі, як у чаті
  en: When replies are long and prompts are short, as in chat
- [ ] uk: Коли сервер працює на кількох GPU з tensor parallelism
  en: When the server runs on several GPUs with tensor parallelism
- [x] uk: Коли багато запитів мають спільний початок prompt
  en: When many requests share the start of the prompt

why.uk: Prefix caching перевикористовує KV-блоки вже обробленого спільного префікса (system prompt, few-shot приклади, історія чату), тож prefill рахується лише для нової частини. На унікальних запитах і на decode він майже нічого не дає.
why.en: Prefix caching reuses the KV blocks of an already processed shared prefix (system prompt, few-shot examples, chat history), so prefill runs only for the new part. On unique requests and on decode it gives almost nothing.

### Quiz: advanced

#### 1

uk: Speculative decoding прискорив відповіді вдвічі при одному запиті, але при високій concurrency загальний throughput упав. Чому?
en: Speculative decoding made replies twice as fast for a single request, but at high concurrency total throughput fell. Why?

- [ ] uk: Draft-модель займає tensor cores, і цільова модель чекає в черзі
  en: The draft model holds the tensor cores and the target model waits in a queue
- [x] uk: GPU уже compute-bound, і відхилені чернетки марнують обчислення
  en: The GPU is already compute-bound, so rejected drafts waste compute
- [ ] uk: Acceptance rate завжди падає до нуля, коли запитів багато
  en: The acceptance rate always falls to zero when there are many requests
- [ ] uk: Speculative decoding вимикає continuous batching
  en: Speculative decoding turns off continuous batching

why.uk: Speculative decoding використовує вільні обчислення memory-bound decode, щоб перевіряти кілька токенів за крок. Коли batch великий і GPU вже compute-bound, перевірка відхилених токенів забирає потужність в інших запитів. Тому його вмикають з урахуванням concurrency і вимірюють на своєму навантаженні.
why.en: Speculative decoding uses the spare compute of memory-bound decode to verify several tokens per step. When the batch is large and the GPU is already compute-bound, verifying rejected tokens takes capacity from other requests. So enable it with concurrency in mind and measure it on your own load.

#### 2

uk: RAG-запити з prompts на 20k токенів спричиняють сплески ITL у потокових відповідях інших користувачів. Що допоможе в межах одного сервера?
en: RAG requests with 20k-token prompts cause ITL spikes in other users' streamed replies. What helps within a single server?

- [x] uk: Chunked prefill з бюджетом токенів на крок
  en: Chunked prefill with a token budget per step
- [ ] uk: Збільшити `--max-num-seqs`, щоб довгі запити швидше пройшли
  en: Raise `--max-num-seqs` so long requests get through faster
- [ ] uk: Вимкнути KV cache для запитів довших за 8k токенів
  en: Disable the KV cache for requests longer than 8k tokens
- [ ] uk: Перейти на модель з більшим context window
  en: Switch to a model with a larger context window

why.uk: Довгий prefill, виконаний одним кроком, блокує decode усіх інших запитів. Chunked prefill ділить його на частини в межах бюджету `--max-num-batched-tokens` й змішує їх із decode-кроками, тож ITL стає рівнішим ціною трохи більшого TTFT для довгих запитів. На більшому масштабі ту саму проблему розвʼязує disaggregation.
why.en: A long prefill done in one step blocks decode for every other request. Chunked prefill splits it into pieces within the `--max-num-batched-tokens` budget mixed with decode steps, so ITL evens out at the cost of slightly higher TTFT for long requests. At larger scale disaggregation solves the same problem.

#### 3

uk: Команда порівнює конфіги на 128 випадкових токенах input і output, надсилаючи всі запити одночасно. Чому результатам не можна вірити і як краще?
en: A team compares configs with 128 random input and output tokens, sending all requests at once. Why can the results not be trusted, and what is better?

- [ ] uk: Випадкові токени швидші за текст, тож досить помножити результат на коефіцієнт
  en: Random tokens are faster than text, so multiplying the result by a factor is enough
- [ ] uk: Бенчмарк треба запускати на CPU, щоб прибрати вплив GPU
  en: The benchmark must run on CPU to remove the GPU's influence
- [ ] uk: Достатньо збільшити кількість запитів до 10 000
  en: It is enough to raise the request count to 10,000
- [x] uk: Навантаження не схоже на production: відтворити реальні довжини й темп запитів
  en: The load is unlike production: replay real lengths and arrival rates

why.uk: Довжини input/output визначають баланс prefill і decode, а спосіб прибуття запитів — черги й batching. Бенчмарк має відтворювати розподіл довжин з production, подавати запити з кількома request rates і рахувати goodput відносно SLO, а не пікові tokens/s.
why.en: Input/output lengths set the balance of prefill and decode, and the arrival pattern sets queueing and batching. A benchmark should replay the production length distribution, send requests at several request rates and count goodput against SLOs, not peak tokens/s.

#### 4

uk: Коли варто розглядати disaggregated prefill/decode (окремі інстанси для prefill і decode)?
en: When should you consider disaggregated prefill/decode (separate instances for prefill and decode)?

- [ ] uk: Для будь-якого деплою, бо це завжди підвищує throughput
  en: For any deployment, because it always increases throughput
- [ ] uk: Коли модель вміщається на один невеликий GPU і трафік низький
  en: When the model fits on a single small GPU and traffic is low
- [x] uk: На великому масштабі, коли prefill шкодить SLO для decode
  en: At large scale, when prefill hurts decode SLOs
- [ ] uk: Коли потрібно запускати моделі без KV cache
  en: When models must run without a KV cache

why.uk: Розділення дає змогу окремо масштабувати й налаштовувати фази та прибирає їхню взаємну інтерференцію. Але KV cache треба передавати між інстансами, а складність експлуатації зростає, тож це окуповується на великому масштабі зі швидким interconnect, а не на одному GPU.
why.en: Splitting lets you scale and tune the phases separately and removes their interference. But the KV cache has to move between instances and operations get more complex, so it pays off at large scale with a fast interconnect, not on a single GPU.

#### 5

uk: Команда оцінила GPU під MoE-модель за активними параметрами (10B із 100B загальних, приблизно 20 GB у bf16), але сервер падає з OOM на старті. Чому?
en: A team sized GPUs for an MoE model by its active parameters (10B of 100B total, about 20 GB in bf16), but the server runs out of memory at startup. Why?

- [ ] uk: Під час prefill router завантажує ваги всіх експертів у KV cache кожного запиту
  en: During prefill the router loads every expert's weights into each request's KV cache
- [ ] uk: MoE-моделі не підтримують quantization, тож ваги завжди у bf16
  en: MoE models do not support quantization, so weights are always bf16
- [x] uk: Різні токени йдуть до різних експертів, тож у памʼяті мають бути ваги всіх експертів
  en: Different tokens go to different experts, so all experts' weights must be in memory
- [ ] uk: Активні параметри рахуються за запит, тож решта ваг мусить лежати на диску
  en: Active parameters are counted per request, so the remaining weights must be on disk

why.uk: Активні параметри визначають обчислення на токен (і тому швидкість), але router обирає експертів окремо для кожного токена, тож усі експерти мають бути в памʼяті, а розмір ваг відповідає загальним параметрам (тут близько 200 GB у bf16). Для такої моделі потрібні кілька GPU з tensor або expert parallelism, quantization, а на кількох вузлах ще й pipeline або data parallelism.
why.en: Active parameters set the compute per token (and so the speed), but the router picks experts per token, so all experts must be in memory and the weight size follows the total parameters (about 200 GB in bf16 here). Such a model needs several GPUs with tensor or expert parallelism, quantization, and across several nodes pipeline or data parallelism as well.
