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

- uk: Відкрити ноутбук з безкоштовним GPU (Google Colab T4 або Kaggle T4/P100) і зібрати паспорт GPU через `nvidia-smi` і `torch.cuda.get_device_properties`: обсяг VRAM, compute capability, кількість SM, а з datasheet — пікові fp16/bf16 TFLOPS і memory bandwidth; записати таблицю в README.
  en: Open a notebook with a free GPU (Google Colab T4 or Kaggle T4/P100) and build a GPU spec sheet with `nvidia-smi` and `torch.cuda.get_device_properties`: VRAM, compute capability, SM count, and from the datasheet the peak fp16/bf16 TFLOPS and memory bandwidth. Write the table into a README.
- uk: Порахувати памʼять під ваги `Qwen/Qwen2.5-7B-Instruct` у fp32, bf16, int8 та int4, а потім на Colab T4 завантажити в fp16 `Qwen/Qwen2.5-3B-Instruct` і порівняти розрахунок для неї з `torch.cuda.memory_allocated()` (таблиця: модель, dtype, розрахунок GB, факт GB).
  en: Compute the weight memory of `Qwen/Qwen2.5-7B-Instruct` in fp32, bf16, int8 and int4, then on a Colab T4 load `Qwen/Qwen2.5-3B-Instruct` in fp16 and compare its estimate with `torch.cuda.memory_allocated()` (table: model, dtype, estimated GB, measured GB).
- uk: Виміряти час множення квадратних матриць 256…8192 (fp16 на T4, bf16 на GPU з compute capability ≥ 8.0) через `torch.cuda.Event` з прогрівом, порахувати досягнуті TFLOPS і зберегти PNG-графік з горизонтальною лінією пікових TFLOPS з Task 1.
  en: Time square matmuls from 256 to 8192 (fp16 on a T4, bf16 on a GPU with compute capability ≥ 8.0) with `torch.cuda.Event` after a warm-up, compute the achieved TFLOPS, and save a PNG plot with a horizontal line at the peak TFLOPS from Task 1.
- uk: Виміряти фактичну memory bandwidth на поелементному додаванні великих тензорів, порахувати arithmetic intensity цієї операції та matmul і розмістити обидві на roofline-графіку свого GPU.
  en: Measure the real memory bandwidth with an elementwise add of large tensors, compute the arithmetic intensity of that op and of a matmul, and place both on a roofline plot of your GPU.
- uk: За `config.json` моделі (кількість шарів, `num_key_value_heads`, `head_dim`, dtype) порахувати розмір KV cache на один токен і скільки послідовностей по 8k токенів вміститься на GPU 24 GB і 80 GB після ваг.
  en: From a model's `config.json` (layer count, `num_key_value_heads`, `head_dim`, dtype) compute the KV cache size per token and how many 8k-token sequences fit on a 24 GB and an 80 GB GPU after the weights.
- uk: Записати memory snapshot через `torch.cuda.memory._record_memory_history` під час генерації 512 токенів моделлю з Task 2, відкрити його в `pytorch.org/memory_viz` і записати в README таблицю складових пікової памʼяті (ваги, KV cache, activations/workspace, інше) у MB.
  en: Record a memory snapshot with `torch.cuda.memory._record_memory_history` while the Task 2 model generates 512 tokens, open it in `pytorch.org/memory_viz`, and write to the README a table of what makes up the peak memory (weights, KV cache, activations/workspace, other) in MB.

### Project

uk: CLI-калькулятор «чи влізе модель на GPU»: (1) за `config.json` моделі, параметрами GPU (VRAM, memory bandwidth), dtype, довжиною контексту та кількістю одночасних запитів виводить памʼять під ваги, KV cache і запас та мінімальний ступінь tensor parallelism; (2) оцінює верхню межу швидкості decode для одного запиту як memory bandwidth, поділений на байти, прочитані на один токен; (3) на безкоштовному Colab T4 прогноз для ваг і KV cache порівняно з виміряним `torch.cuda.max_memory_allocated()` для `Qwen/Qwen2.5-0.5B-Instruct` і `Qwen/Qwen2.5-3B-Instruct` у fp16 під час генерації 512 токенів, у таблиці README `model, dtype, context, forecast GB, measured GB, gap %` з розбіжністю не більше 20% і поясненням; (4) unit-тести покривають конфіг з MHA (як Llama-2-7B) і з GQA (як Llama-3-8B).
en: A "will the model fit on the GPU" CLI calculator: (1) from a model's `config.json`, GPU specs (VRAM, memory bandwidth), dtype, context length and concurrency it outputs the memory for weights, KV cache and headroom and the minimum tensor-parallel degree; (2) it estimates the upper bound of single-request decode speed as memory bandwidth divided by the bytes read per token; (3) on a free Colab T4 the forecast for weights plus KV cache is compared with the measured `torch.cuda.max_memory_allocated()` for `Qwen/Qwen2.5-0.5B-Instruct` and `Qwen/Qwen2.5-3B-Instruct` in fp16 while generating 512 tokens, in a README table `model, dtype, context, forecast GB, measured GB, gap %` with a gap of at most 20% and its explanation; (4) unit tests cover an MHA config (Llama-2-7B shaped) and a GQA config (Llama-3-8B shaped).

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

#### 7

uk: GPU має десятки гігабайтів HBM і лише кілька десятків мегабайтів on-chip памʼяті (registers, shared memory, L1, L2). Яке твердження про них правильне?
en: A GPU has tens of gigabytes of HBM and only a few tens of megabytes of on-chip memory (registers, shared memory, L1, L2). Which statement about them is correct?

- [ ] uk: On-chip памʼять більша, але повільніша, тому саме в ній тримають ваги моделі
  en: On-chip memory is larger but slower, so model weights live there
- [x] uk: HBM велика, але повільніша, тож kernels повторно використовують дані on-chip
  en: HBM is large but slower, so kernels reuse data held on-chip
- [ ] uk: HBM — це RAM хоста, до якої GPU звертається через PCIe
  en: HBM is host RAM that the GPU reaches over PCIe
- [ ] uk: On-chip памʼять призначена лише для KV cache і недоступна kernels
  en: On-chip memory is reserved for the KV cache and closed to kernels

why.uk: HBM розташована поруч із чипом на тому самому корпусі, має великий обсяг, але bandwidth набагато нижчу, ніж у on-chip SRAM. Тому швидкі kernels (зокрема FlashAttention) завантажують блоки даних on-chip і роблять над ними якомога більше роботи, перш ніж записати результат у HBM.
why.en: HBM sits next to the chip in the same package and is large, but its bandwidth is far lower than on-chip SRAM. So fast kernels (FlashAttention among them) load data tiles on-chip and do as much work on them as possible before writing results back to HBM.

#### 8

uk: Модель має 32 шари, 8 KV heads, `head_dim` 128, а KV cache зберігається в bf16. Скільки памʼяті займе KV cache однієї послідовності на 8192 токени?
en: A model has 32 layers, 8 KV heads, `head_dim` 128, and the KV cache is stored in bf16. How much memory does the KV cache of one 8192-token sequence take?

- [ ] 512 MiB
- [ ] 4 GiB
- [x] 1 GiB
- [ ] 32 MiB

why.uk: На токен: 2 (K і V) × 32 шари × 8 KV heads × 128 × 2 байти = 128 KiB, а на 8192 токени — 1 GiB. 4 GiB вийде, якщо рахувати 32 query heads замість KV heads, 512 MiB — якщо забути множник 2 за K і V.
why.en: Per token: 2 (K and V) × 32 layers × 8 KV heads × 128 × 2 bytes = 128 KiB, and for 8192 tokens 1 GiB. Counting 32 query heads instead of KV heads gives 4 GiB, and forgetting the factor of 2 for K and V gives 512 MiB.

#### 9

uk: Модель на 8B параметрів у bf16 запущено на GPU з memory bandwidth 2 TB/s. Яка приблизна верхня межа швидкості decode для одного запиту?
en: An 8B-parameter model in bf16 runs on a GPU with 2 TB/s of memory bandwidth. What is the rough upper bound on decode speed for a single request?

- [ ] uk: Близько 1000 tokens/s
  en: About 1000 tokens/s
- [ ] uk: Близько 16 tokens/s
  en: About 16 tokens/s
- [ ] uk: Близько 250 tokens/s
  en: About 250 tokens/s
- [x] uk: Близько 125 tokens/s
  en: About 125 tokens/s

why.uk: Ваги займають близько 16 GB, і кожен токен потребує прочитати їх усі: 2 TB/s ÷ 16 GB ≈ 125 tokens/s. Реальна швидкість нижча, бо ще читається KV cache і є накладні витрати, а 250 tokens/s вийшло б лише з int8-вагами.
why.en: The weights take about 16 GB, and every token has to read all of them: 2 TB/s ÷ 16 GB ≈ 125 tokens/s. The real speed is lower because the KV cache is read too and there is overhead, and 250 tokens/s would need int8 weights.

#### 10

uk: GPU має пікові 1000 TFLOPS у bf16 і memory bandwidth 4 TB/s. Операція має arithmetic intensity 50 FLOPs на байт. Яку максимальну продуктивність вона може досягти за roofline-моделлю?
en: A GPU has a peak of 1000 bf16 TFLOPS and 4 TB/s of memory bandwidth. An op has an arithmetic intensity of 50 FLOPs per byte. What is the most it can reach according to the roofline model?

- [x] 200 TFLOPS
- [ ] 1000 TFLOPS
- [ ] 50 TFLOPS
- [ ] 800 TFLOPS

why.uk: Ridge point цього GPU — 1000 TFLOPS ÷ 4 TB/s = 250 FLOPs на байт. Операція з intensity 50 лежить лівіше, тобто memory-bound, і її стеля — 50 × 4 TB/s = 200 TFLOPS. Пікові 1000 TFLOPS досяжні лише для операцій з intensity від 250.
why.en: The ridge point of this GPU is 1000 TFLOPS ÷ 4 TB/s = 250 FLOPs per byte. An op with intensity 50 lies to the left of it, so it is memory-bound and its ceiling is 50 × 4 TB/s = 200 TFLOPS. The 1000 TFLOPS peak is reachable only for ops with an intensity of 250 or more.

#### 11

uk: Чому пікові bf16 TFLOPS з datasheet стосуються matmul, а не softmax чи LayerNorm?
en: Why do the peak bf16 TFLOPS from a datasheet apply to matmuls and not to softmax or LayerNorm?

- [ ] uk: Softmax і LayerNorm завжди рахуються в fp32 на CPU, а не на GPU
  en: Softmax and LayerNorm are always computed in fp32 on the CPU, not on the GPU
- [ ] uk: Datasheet рахує лише операції, які заздалегідь оптимізував компілятор
  en: The datasheet counts only ops the compiler has optimised in advance
- [x] uk: Пік дають tensor cores, а вони виконують лише матричні множення
  en: Tensor cores give the peak, and they only do matrix multiplies
- [ ] uk: Softmax і LayerNorm не потребують жодних обчислень на GPU
  en: Softmax and LayerNorm need no computation on the GPU at all

why.uk: Більшість пікових FLOPs дають tensor cores, які виконують matrix multiply-accumulate над невеликими блоками в низьких точностях. Поелементні операції та редукції йдуть на звичайних CUDA cores і до того ж memory-bound, тому їх намагаються злити (fuse) з іншими kernels.
why.en: Most of the peak FLOPs come from tensor cores, which do matrix multiply-accumulate on small tiles in low precision. Elementwise ops and reductions run on regular CUDA cores and are memory-bound anyway, so they are usually fused into other kernels.

#### 12

uk: `nvidia-smi` показує «CUDA Version: 12.8», а в контейнері встановлено CUDA 12.4. Що означає число з `nvidia-smi`?
en: `nvidia-smi` shows "CUDA Version: 12.8", while the container has CUDA 12.4 installed. What does the `nvidia-smi` number mean?

- [ ] uk: Версію CUDA Toolkit, встановленого на хості
  en: The version of the CUDA Toolkit installed on the host
- [x] uk: Найновішу версію CUDA, яку підтримує драйвер
  en: The newest CUDA version the driver supports
- [ ] uk: Версію CUDA, яку обовʼязково має мати контейнер
  en: The CUDA version the container is required to have
- [ ] uk: Версію CUDA, з якою зібрано PyTorch у системі
  en: The CUDA version the system's PyTorch was built with

why.uk: `nvidia-smi` показує версію драйвера і найвищу версію CUDA, яку він підтримує, а не встановлений toolkit. Контейнер із CUDA 12.4 працює на такому драйвері, бо драйвери сумісні з попередніми версіями CUDA, а от образ із новішою CUDA, ніж підтримує драйвер, зазвичай не запуститься.
why.en: `nvidia-smi` shows the driver version and the highest CUDA version it supports, not an installed toolkit. A container with CUDA 12.4 runs on this driver because drivers are backward compatible with older CUDA versions, while an image needing newer CUDA than the driver supports usually fails to start.

#### 13

uk: `nvidia-smi topo -m` на сервері з 4 GPU показує `NV4` між GPU0 і GPU1, а `SYS` між GPU0 і GPU2. Яку пару краще взяти для tensor parallelism на 2 GPU?
en: On a 4-GPU server `nvidia-smi topo -m` shows `NV4` between GPU0 and GPU1 and `SYS` between GPU0 and GPU2. Which pair is better for tensor parallelism over 2 GPUs?

- [ ] uk: GPU0 і GPU2, бо `SYS` означає спільну системну памʼять
  en: GPU0 and GPU2, because `SYS` means shared system memory
- [ ] uk: Байдуже, бо tensor parallelism не передає даних між GPU
  en: Either, because tensor parallelism moves no data between GPUs
- [ ] uk: GPU0 і GPU2, бо `NV4` означає 4 віртуальні GPU на одній карті
  en: GPU0 and GPU2, because `NV4` means 4 virtual GPUs on one card
- [x] uk: GPU0 і GPU1, бо `NV4` означає звʼязок через NVLink
  en: GPU0 and GPU1, because `NV4` means they are linked by NVLink

why.uk: `NV#` означає прямий звʼязок через # ліній NVLink, а `SYS` — шлях через PCIe і міжпроцесорний звʼязок між NUMA-вузлами, тобто найповільніший варіант. Tensor parallelism робить all-reduce на кожному шарі, тож пара з NVLink дає набагато меншу затримку комунікації.
why.en: `NV#` means a direct link over # NVLink lanes, while `SYS` means a path over PCIe and the inter-socket link between NUMA nodes, the slowest option. Tensor parallelism runs an all-reduce in every layer, so the NVLink pair has far lower communication latency.

#### 14

uk: На одному GPU 80 GB треба запустити три невеликі моделі різних команд так, щоб OOM чи сплеск навантаження в однієї не зачіпав інших. Що з цього підходить?
en: Three small models from different teams must run on one 80 GB GPU so that an OOM or a load spike in one does not affect the others. Which option fits?

- [x] uk: MIG: розділити GPU на ізольовані інстанси з власною памʼяттю та SM
  en: MIG: split the GPU into isolated instances with their own memory and SMs
- [ ] uk: Time-slicing: він ділить GPU по черзі й заодно ізолює памʼять процесів
  en: Time-slicing: it shares the GPU in turns and also isolates process memory
- [ ] uk: NVLink: він обʼєднує три процеси в один спільний контекст CUDA
  en: NVLink: it merges the three processes into one shared CUDA context
- [ ] uk: Запустити три процеси, бо драйвер сам ділить памʼять порівну
  en: Start three processes, since the driver splits memory equally itself

why.uk: MIG (Multi-Instance GPU) на підтримуваних датацентрових GPU ділить карту на кілька апаратно ізольованих інстансів із власною памʼяттю, кешем і SM. Time-slicing і звичайні процеси ділять одну памʼять без ізоляції, тож один процес може забрати всю VRAM. Ціна MIG — фіксовані розміри інстансів.
why.en: MIG (Multi-Instance GPU) on supported data-centre GPUs splits the card into several hardware-isolated instances with their own memory, cache and SMs. Time-slicing and plain processes share one memory pool without isolation, so one process can take all the VRAM. The price of MIG is fixed instance sizes.

#### 15

uk: Після інференсу `torch.cuda.memory_allocated()` показує 15 GB, а `nvidia-smi` для цього процесу — 18 GB. Звідки різниця?
en: After inference `torch.cuda.memory_allocated()` shows 15 GB, while `nvidia-smi` shows 18 GB for the process. Where does the gap come from?

- [ ] uk: `nvidia-smi` рахує в GiB, а PyTorch — у GB
  en: `nvidia-smi` counts in GiB, while PyTorch counts in GB
- [ ] uk: Різниця — це витік памʼяті в драйвері, який зникне після reboot
  en: The gap is a driver memory leak that a reboot will clear
- [x] uk: PyTorch тримає звільнені блоки в кеші, плюс є контекст CUDA
  en: PyTorch caches freed blocks, plus the CUDA context
- [ ] uk: `nvidia-smi` додає памʼять, яку займають ваги в RAM хоста
  en: `nvidia-smi` adds the memory the weights take in host RAM

why.uk: Caching allocator PyTorch не повертає звільнену памʼять драйверу, а тримає її для наступних алокацій, і це видно в `torch.cuda.memory_reserved()`. Ще кілька сотень мегабайтів займає контекст CUDA, і `nvidia-smi` бачить усе це як зайняту памʼять.
why.en: PyTorch's caching allocator does not return freed memory to the driver but keeps it for later allocations, which `torch.cuda.memory_reserved()` shows. The CUDA context takes a few hundred megabytes more, and `nvidia-smi` sees all of it as used.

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

#### 5

uk: Вам пропонують новий GPU з удвічі вищими піковими TFLOPS, але з тією самою memory bandwidth. Що зміниться для LLM-сервісу?
en: You are offered a new GPU with twice the peak TFLOPS but the same memory bandwidth. What changes for an LLM service?

- [ ] uk: Усе прискориться вдвічі, бо inference LLM обмежений обчисленнями
  en: Everything gets twice as fast, because LLM inference is compute-bound
- [ ] uk: Нічого, бо inference LLM завжди memory-bound
  en: Nothing, because LLM inference is always memory-bound
- [ ] uk: Лише decode одного запиту прискориться вдвічі
  en: Only single-request decode gets twice as fast
- [x] uk: Prefill і великий batch прискоряться, decode одного запиту — ні
  en: Prefill and large batches speed up; single-request decode does not

why.uk: Prefill множить ваги на тисячі токенів одразу і має високу arithmetic intensity, тож він compute-bound, як і decode з дуже великим batch. Decode одного запиту читає всі ваги заради одного токена, і його стеля задана bandwidth, тому TTFT для довгих prompts покращиться, а швидкість потоку для одного користувача майже ні.
why.en: Prefill multiplies the weights by thousands of tokens at once and has high arithmetic intensity, so it is compute-bound, as is decode with a very large batch. Single-request decode reads all weights for one token, and bandwidth sets its ceiling, so TTFT on long prompts improves while one user's streaming speed barely changes.

#### 6

uk: Щоб зекономити памʼять, модель на 1B запустили у vLLM з `--enforce-eager`. Decode з малим batch став помітно повільнішим. Чому?
en: To save memory, a 1B model was started in vLLM with `--enforce-eager`. Small-batch decode became noticeably slower. Why?

- [ ] uk: Eager-режим вимикає tensor cores і рахує все в fp32
  en: Eager mode turns off the tensor cores and computes everything in fp32
- [x] uk: Без CUDA graphs кожен крок запускає сотні дрібних kernels з CPU
  en: Without CUDA graphs each step launches hundreds of kernels from the CPU
- [ ] uk: Eager-режим вимикає KV cache, і кожен токен потребує нового prefill
  en: Eager mode turns off the KV cache, so every new token needs a fresh prefill
- [ ] uk: `--enforce-eager` обмежує batch одним запитом
  en: `--enforce-eager` limits the batch to a single request

why.uk: Для малої моделі кожен kernel кроку decode виконується мікросекунди, і час іде на запуск kernels з CPU, а GPU простоює між ними. CUDA graphs записують послідовність kernels один раз і відтворюють її одним викликом, а `--enforce-eager` їх вимикає. Економія памʼяті тут невелика, а втрата швидкості суттєва.
why.en: For a small model each kernel of a decode step runs for microseconds, so time goes into launching kernels from the CPU while the GPU idles between them. CUDA graphs record the kernel sequence once and replay it with one call, and `--enforce-eager` turns them off. The memory saved is small, while the speed lost is large.

#### 7

uk: PyTorch падає з OOM: «Tried to allocate 2.00 GiB», хоча в повідомленні сказано, що 6 GiB «reserved but unallocated». Що найімовірніше і що зробити?
en: PyTorch fails with OOM: "Tried to allocate 2.00 GiB", although the message says 6 GiB are "reserved but unallocated". What is most likely, and what do you do?

- [ ] uk: Памʼять GPU пошкоджена, тож треба перевірити ECC-помилки і замінити карту
  en: The GPU memory is faulty, so check the ECC errors and replace the card
- [ ] uk: Перейти з fp16 на bf16, бо bf16 займає менше памʼяті
  en: Move from fp16 to bf16, since bf16 takes less memory
- [ ] uk: Збільшити batch, щоб allocator виділяв памʼять більшими блоками
  en: Raise the batch so the allocator hands out larger blocks
- [x] uk: Фрагментація allocator: `expandable_segments:True` або менший пік
  en: Allocator fragmentation: `expandable_segments:True` or a lower peak

why.uk: Вільна зарезервована памʼять розбита на шматки, жоден з яких не вміщає суцільні 2 GiB. Документація PyTorch радить для цього `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, а також варто зменшити пікове використання (batch, довжину контексту). bf16 і fp16 обидва займають 2 байти.
why.en: The free reserved memory is split into pieces, none of which holds a contiguous 2 GiB. The PyTorch docs suggest `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` for this, and lowering peak usage (batch, context length) helps too. bf16 and fp16 both take 2 bytes.

#### 8

uk: GPU на 80 GiB, `--gpu-memory-utilization 0.9`. Ваги займають 16 GiB, активації та інші накладні витрати — ще 4 GiB. KV cache — 128 KiB на токен. Скільки запитів з повним контекстом 32k токенів вміститься одночасно?
en: An 80 GiB GPU, `--gpu-memory-utilization 0.9`. The weights take 16 GiB, activations and other overhead another 4 GiB. The KV cache is 128 KiB per token. How many requests with a full 32k-token context fit at once?

- [ ] uk: Близько 15
  en: About 15
- [x] uk: Близько 13
  en: About 13
- [ ] uk: Близько 52
  en: About 52
- [ ] uk: Близько 6
  en: About 6

why.uk: Бюджет — 0.9 × 80 = 72 GiB, після ваг і накладних витрат на KV cache лишається 52 GiB. Один запит на 32k токенів займає 32k × 128 KiB = 4 GiB, тож вміщається близько 13. 15 виходить, якщо забути про ліміт 0.9, а з PagedAttention коротші запити дають більшу concurrency.
why.en: The budget is 0.9 × 80 = 72 GiB, and after the weights and overhead 52 GiB remain for the KV cache. One 32k-token request takes 32k × 128 KiB = 4 GiB, so about 13 fit. Forgetting the 0.9 limit gives 15, and with PagedAttention shorter requests allow higher concurrency.

#### 9

uk: Ridge point GPU у bf16 — близько 300 FLOPs на байт. Приблизно з якого batch decode щільної bf16-моделі перестає бути memory-bound, якщо не враховувати читання KV cache?
en: A GPU's bf16 ridge point is about 300 FLOPs per byte. Roughly from what batch size does decode of a dense bf16 model stop being memory-bound, ignoring KV cache reads?

- [ ] uk: З batch близько 2, бо 2 FLOPs на параметр уже дають compute-bound
  en: From a batch of about 2, since 2 FLOPs per parameter already make it compute-bound
- [ ] uk: З batch близько 150, бо кожен параметр займає 2 байти
  en: From a batch of about 150, since each parameter takes 2 bytes
- [x] uk: З batch близько 300, бо intensity decode приблизно дорівнює batch
  en: From a batch of about 300, since decode intensity roughly equals the batch size
- [ ] uk: Ніколи, бо decode memory-bound за будь-якого batch
  en: Never, because decode is memory-bound at any batch size

why.uk: Крок decode робить близько 2 × параметри × batch FLOPs і читає 2 × параметри байтів ваг, тож intensity ≈ batch. Отже, частина з вагами стає compute-bound десь із batch ~300. Але читання KV cache росте разом із batch і контекстом, тому attention лишається memory-bound і на практиці межа зсувається.
why.en: A decode step does about 2 × parameters × batch FLOPs and reads 2 × parameters bytes of weights, so intensity ≈ batch. The weight part therefore becomes compute-bound around a batch of ~300. But KV cache reads grow with batch and context, so attention stays memory-bound and in practice the threshold moves.

#### 10

uk: FP8-чекпойнт моделі запускають у vLLM на A100 (Ampere), де немає FP8 tensor cores. Чого очікувати?
en: An FP8 checkpoint of a model runs in vLLM on an A100 (Ampere), which has no FP8 tensor cores. What should you expect?

- [x] uk: Weight-only режим: ваги менші, але matmul рахується в 16 бітах
  en: Weight-only mode: smaller weights, but matmuls run in 16 bits
- [ ] uk: Таке саме прискорення обчислень, як на Hopper, через емуляцію FP8
  en: The same compute speed-up as on Hopper through FP8 emulation
- [ ] uk: Модель не завантажиться, бо FP8 вимагає апаратної підтримки
  en: The model will not load, since FP8 always requires hardware support
- [ ] uk: vLLM конвертує ваги у fp32, тож памʼяті знадобиться вдвічі більше
  en: vLLM converts weights to fp32, so twice the memory is needed

why.uk: На GPU без нативного FP8 vLLM запускає такі моделі як W8A16 через Marlin kernels: ваги зберігаються в 8 бітах і економлять памʼять та bandwidth, але обчислення йдуть у 16 бітах. Прискорення compute-bound частин, як на Hopper, Ada чи Blackwell, тут не буде.
why.en: On GPUs without native FP8, vLLM runs such models as W8A16 through Marlin kernels: weights stay in 8 bits and save memory and bandwidth, but the math runs in 16 bits. There is no speed-up of compute-bound parts as on Hopper, Ada or Blackwell.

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

- uk: Орендувати GPU-VM з Docker (RunPod/Vast/Lambda, L4 або RTX 4090, ≈$0.3-0.8/год), запустити `Qwen/Qwen2.5-1.5B-Instruct` через `vllm serve` у Docker з `--gpus all` і викликати її клієнтом `openai` зі зміненим `base_url` у streaming і звичайному режимі (скрипт друкує обидві відповіді).
  en: Rent a GPU VM with Docker (RunPod/Vast/Lambda, L4 or RTX 4090, ~$0.3-0.8/h), run `Qwen/Qwen2.5-1.5B-Instruct` with `vllm serve` in Docker with `--gpus all`, and call it with the `openai` client and a changed `base_url` in streaming and non-streaming mode (the script prints both replies).
- uk: Запустити сервер з 4 комбінаціями `--max-model-len` (4096, 16384) і `--gpu-memory-utilization` (0.5, 0.9), знайти в логах старту розмір KV cache у токенах і maximum concurrency та записати таблицю з однорядковим поясненням кожної зміни. (Орендований GPU із Task 1, ~$0.3–0.8/год.)
  en: Start the server with 4 combinations of `--max-model-len` (4096, 16384) and `--gpu-memory-utilization` (0.5, 0.9), find the KV cache size in tokens and the maximum concurrency in the startup logs, and record a table with a one-line explanation of each change. (The rented GPU from Task 1, ~$0.3–0.8/h.)
- uk: Надіслати одну розмову через `/v1/chat/completions` і через `/v1/completions` з prompt, зібраним `tokenizer.apply_chat_template`, переконатися, що `usage.prompt_tokens` збігаються, і показати, що ламається з неправильним template. (Орендований GPU із Task 1, ~$0.3–0.8/год.)
  en: Send one conversation through `/v1/chat/completions` and through `/v1/completions` with a prompt built by `tokenizer.apply_chat_template`, confirm that `usage.prompt_tokens` match, and show what breaks with a wrong template. (The rented GPU from Task 1, ~$0.3–0.8/h.)
- uk: Додати в docker compose volume для кешу ваг і healthcheck на `/health`, виміряти холодний старт із завантаженням ваг і теплий старт з кешу. (Орендований GPU із Task 1, ~$0.3–0.8/год.)
  en: Add a weight-cache volume and a healthcheck on `/health` to docker compose, then measure a cold start that downloads the weights and a warm start from the cache. (The rented GPU from Task 1, ~$0.3–0.8/h.)
- uk: Додати в docker compose Prometheus (scrape `/metrics` кожні 5 с) і Grafana, дати навантаження `vllm bench serve` (або скриптом з 64 паралельними запитами) протягом 5 хв і зберегти скриншот дашборда з графіками `vllm:num_requests_running`, `vllm:num_requests_waiting` і `vllm:kv_cache_usage_perc`. (Орендований GPU із Task 1, ~$0.3–0.8/год.)
  en: Add Prometheus (scraping `/metrics` every 5 s) and Grafana to docker compose, generate load with `vllm bench serve` (or a script with 64 concurrent requests) for 5 minutes, and save a dashboard screenshot with charts of `vllm:num_requests_running`, `vllm:num_requests_waiting` and `vllm:kv_cache_usage_perc`. (The rented GPU from Task 1, ~$0.3–0.8/h.)
- uk: Запустити ту саму модель у SGLang, переключити клієнт Task 1 лише через `base_url` у конфігу, прогнати 20 однакових запитів з `temperature=0` на обох серверах і записати таблицю: сервер, кількість ідентичних відповідей, середні output tokens/s. (Орендований GPU із Task 1, ~$0.3–0.8/год.)
  en: Run the same model in SGLang, switch the Task 1 client by changing only `base_url` in config, send 20 identical `temperature=0` requests to both servers, and record a table: server, number of identical answers, mean output tokens/s. (The rented GPU from Task 1, ~$0.3–0.8/h.)
- uk: Для `Qwen/Qwen3-30B-A3B` порахувати памʼять під ваги в bf16 за загальними й активними параметрами і письмово пояснити, коли обрали б pipeline або data parallelism.
  en: For `Qwen/Qwen3-30B-A3B`, compute the bf16 weight memory from total and from active parameters, and explain in writing when you would pick pipeline or data parallelism.
- uk: (Опційно) На орендованих 2×L40S або 2×A100 (≈$2-4/год) запустити її у vLLM з `--tensor-parallel-size 2`, а за підтримки — з `--enable-expert-parallel`, і записати таблицю: режим, памʼять на GPU, output tokens/s з `vllm bench serve`.
  en: (Optional) On rented 2×L40S or 2×A100 (~$2-4/h), run it in vLLM with `--tensor-parallel-size 2` and, if supported, `--enable-expert-parallel`, and record a table: mode, memory per GPU, output tokens/s from `vllm bench serve`.

### Project

uk: Self-hosted endpoint для `Qwen/Qwen2.5-1.5B-Instruct` (або іншої моделі до 8B, що вміщається на GPU) на орендованому L4 чи RTX 4090: (1) docker compose з vLLM зафіксованої версії образу, volume для кешу ваг і healthcheck на `/health` стартує однією командою; (2) API захищене ключем і доступне через nginx reverse proxy з таймаутами й вимкненою буферизацією для streaming, а клієнтський скрипт з Task 1 переходить на нього зміною лише `base_url`, ключа і назви моделі; (3) дашборд Prometheus і Grafana з `vllm:num_requests_running`, `vllm:num_requests_waiting`, `vllm:kv_cache_usage_perc` і p95 TTFT з `vllm:time_to_first_token_seconds`; (4) звіт навантажувального тесту на 200 prompts з ShareGPT з таблицею `concurrency, requests, p50 TTFT, p95 TTFT, error rate` для concurrency 1, 2, 4 … 128 і максимальною concurrency, за якої p95 TTFT ≤ 1 с і помилок < 1%. (Орендований GPU, ~$5–10 загалом.)
en: A self-hosted endpoint for `Qwen/Qwen2.5-1.5B-Instruct` (or another model of up to 8B that fits the GPU) on a rented L4 or RTX 4090: (1) docker compose with a pinned vLLM image version, a weight-cache volume and a healthcheck on `/health` starts with one command; (2) the API is protected by a key and exposed through an nginx reverse proxy with timeouts and buffering off for streaming, and the Task 1 client script moves to it by changing only `base_url`, the key and the model name; (3) a Prometheus and Grafana dashboard shows `vllm:num_requests_running`, `vllm:num_requests_waiting`, `vllm:kv_cache_usage_perc` and p95 TTFT from `vllm:time_to_first_token_seconds`; (4) a load-test report on 200 ShareGPT prompts with a table `concurrency, requests, p50 TTFT, p95 TTFT, error rate` for concurrency 1, 2, 4 … 128 and the maximum concurrency at which p95 TTFT ≤ 1 s with < 1% errors. (Rented GPU, ~$5–10 in total.)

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

#### 7

uk: vLLM не стартує з помилкою, що `max_model_len` 131072 більший за кількість токенів, які вміщаються в KV cache. Що зробити насамперед?
en: vLLM fails to start with an error that `max_model_len` 131072 is larger than the number of tokens that fit in the KV cache. What do you do first?

- [ ] uk: Збільшити `--max-num-seqs`, щоб розподілити контекст між запитами
  en: Raise `--max-num-seqs` to spread the context across requests
- [ ] uk: Вимкнути KV cache, бо для довгого контексту він не потрібен
  en: Turn off the KV cache, since long contexts do not really need it
- [x] uk: Зменшити `--max-model-len` до потрібної довжини контексту
  en: Lower `--max-model-len` to the context length you actually need
- [ ] uk: Змінити `rope_scaling` у `config.json`, щоб скоротити контекст
  en: Change `rope_scaling` in `config.json` to shorten the context

why.uk: За замовчуванням vLLM бере максимальний контекст із конфігу моделі, і KV cache має вмістити хоча б одну таку послідовність. Якщо памʼяті не вистачає, задають меншу `--max-model-len`, вищу `--gpu-memory-utilization` або додають GPU через tensor parallelism.
why.en: By default vLLM takes the maximum context from the model config, and the KV cache must hold at least one such sequence. If memory is short, set a smaller `--max-model-len`, a higher `--gpu-memory-utilization`, or add GPUs with tensor parallelism.

#### 8

uk: Що робить `vllm serve ... --tensor-parallel-size 2`?
en: What does `vllm serve ... --tensor-parallel-size 2` do?

- [x] uk: Ділить ваги кожного шару між 2 GPU з all-reduce після шару
  en: Splits each layer's weights across 2 GPUs with an all-reduce per layer
- [ ] uk: Запускає дві копії моделі й ділить між ними вхідні запити
  en: Starts two copies of the model and splits incoming requests between them
- [ ] uk: Кладе першу половину шарів на один GPU, а другу — на інший
  en: Puts the first half of the layers on one GPU and the second half on the other
- [ ] uk: Обробляє prefill на одному GPU, а decode — на іншому
  en: Handles prefill on one GPU and decode on the other

why.uk: Tensor parallelism ділить ваги кожного шару між GPU, тож обидва працюють над кожним токеном і обмінюються результатами через all-reduce. Дві копії — це data parallelism, поділ шарів — pipeline parallelism, а окремі prefill і decode — disaggregation.
why.en: Tensor parallelism splits each layer's weights across GPUs, so both work on every token and exchange results through all-reduce. Two copies is data parallelism, splitting layers is pipeline parallelism, and separate prefill and decode is disaggregation.

#### 9

uk: Команда починає новий self-hosted LLM-сервіс і хоче взяти Text Generation Inference (TGI) від Hugging Face. Що варто знати?
en: A team is starting a new self-hosted LLM service and wants to use Hugging Face's Text Generation Inference (TGI). What should they know?

- [ ] uk: TGI — єдиний сервер з OpenAI-compatible API, тож альтернатив немає
  en: TGI is the only server with an OpenAI-compatible API, so there is no alternative
- [ ] uk: TGI вбудовано в vLLM, тож обидва варіанти однакові
  en: TGI is built into vLLM, so both options are the same
- [ ] uk: TGI підтримує лише моделі, що зберігаються в GGUF
  en: TGI only supports models stored in GGUF
- [x] uk: TGI у maintenance mode, а HF радить vLLM, SGLang та інші рушії
  en: TGI is in maintenance mode, and HF points to vLLM, SGLang and others

why.uk: Hugging Face перевела TGI в maintenance mode: приймаються лише дрібні виправлення, а для нових деплоїв радять vLLM, SGLang, llama.cpp та інші рушії. Брати його для нового сервісу означає відмовитися від нових моделей і оптимізацій.
why.en: Hugging Face moved TGI to maintenance mode: only minor fixes are accepted, and new deployments are pointed to vLLM, SGLang, llama.cpp and other engines. Picking it for a new service means giving up new models and optimisations.

#### 10

uk: Розробник хоче запускати модель на 8B офлайн на своєму MacBook для локальних експериментів. Що підходить найкраще?
en: A developer wants to run an 8B model offline on their MacBook for local experiments. What fits best?

- [ ] uk: vLLM з tensor parallelism, бо він найшвидший у будь-якому середовищі
  en: vLLM with tensor parallelism, since it is fastest in every setting
- [x] uk: Ollama або llama.cpp з квантизованою GGUF-моделлю
  en: Ollama or llama.cpp with a quantized GGUF model
- [ ] uk: TensorRT-LLM, бо він оптимізований під Apple Silicon
  en: TensorRT-LLM, since it is optimised for Apple Silicon
- [ ] uk: Kubernetes-кластер із vLLM, піднятий у Docker Desktop
  en: A Kubernetes cluster with vLLM inside Docker Desktop

why.uk: llama.cpp і Ollama (зручна обгортка над ним) запускають GGUF-моделі на CPU, Apple Silicon та споживчих GPU і також мають OpenAI-compatible API. vLLM і TensorRT-LLM створені для серверних GPU і багатьох одночасних користувачів, а TensorRT-LLM працює лише на GPU NVIDIA.
why.en: llama.cpp and Ollama (a convenient wrapper around it) run GGUF models on CPUs, Apple Silicon and consumer GPUs and also expose an OpenAI-compatible API. vLLM and TensorRT-LLM are built for server GPUs and many concurrent users, and TensorRT-LLM runs only on NVIDIA GPUs.

#### 11

uk: Що таке RadixAttention у SGLang?
en: What is RadixAttention in SGLang?

- [ ] uk: Новий тип attention-шару, який треба додати в модель і донавчити
  en: A new attention layer type that has to be added to the model and trained
- [ ] uk: Спосіб ділити attention heads між GPU для tensor parallelism
  en: A way of splitting attention heads across GPUs for tensor parallelism
- [ ] uk: Режим, що прибирає KV cache, щоб обслужити більше запитів
  en: A mode that drops the KV cache to serve more requests
- [x] uk: Radix tree з KV cache попередніх запитів для спільних префіксів
  en: A radix tree of earlier requests' KV cache for shared prefixes

why.uk: SGLang зберігає KV cache завершених запитів у radix tree і автоматично перевикористовує його для нових запитів зі спільним префіксом: system prompt, few-shot прикладів, історії чату чи гілок агента. Модель при цьому не змінюється, а рідко потрібні гілки витісняються за LRU.
why.en: SGLang keeps the KV cache of finished requests in a radix tree and reuses it automatically for new requests that share a prefix: a system prompt, few-shot examples, chat history or agent branches. The model itself does not change, and rarely used branches are evicted by LRU.

#### 12

uk: Pod з vLLM у Kubernetes потрапляє в restart loop: ваги вантажаться кілька хвилин, а liveness probe на `/health` починає перевірки через 30 секунд. Що виправити?
en: A vLLM pod in Kubernetes ends up in a restart loop: the weights take several minutes to load, while a liveness probe on `/health` starts checking after 30 seconds. What do you fix?

- [ ] uk: Прибрати всі probes, щоб Kubernetes не втручався
  en: Remove all probes so Kubernetes does not interfere
- [ ] uk: Перевіряти `/health` частіше, щоб швидше зловити готовність
  en: Check `/health` more often to catch readiness sooner
- [x] uk: Додати startupProbe з часом, що покриває завантаження ваг
  en: Add a startupProbe long enough to cover weight loading
- [ ] uk: Замінити liveness probe на періодичну перевірку `nvidia-smi`
  en: Replace the liveness probe with a periodic `nvidia-smi` check

why.uk: Поки vLLM вантажить ваги, `/health` ще не відповідає, і liveness probe вбиває pod до завершення старту. startupProbe відкладає liveness і readiness, доки сервер не підніметься, а readiness на `/health` не пускає трафік на непрогріту репліку. Без probes зависання ніхто не помітить.
why.en: While vLLM loads the weights `/health` does not answer yet, and the liveness probe kills the pod before startup finishes. A startupProbe holds off liveness and readiness until the server is up, and readiness on `/health` keeps traffic off a replica that is not ready. Without probes nobody notices a hang.

#### 13

uk: На дашборді `vllm:kv_cache_usage_perc` тримається біля 100%, а `vllm:num_requests_waiting` постійно більше нуля. Що це означає?
en: On the dashboard `vllm:kv_cache_usage_perc` stays near 100% and `vllm:num_requests_waiting` is constantly above zero. What does it mean?

- [x] uk: Памʼяті під KV cache не вистачає, і нові запити чекають у черзі
  en: KV cache memory is short, and new requests wait in the queue
- [ ] uk: Сервер працює ідеально, бо памʼять GPU використовується повністю
  en: The server is running perfectly, since GPU memory is fully used
- [ ] uk: Prefix caching зламався й треба очистити кеш
  en: Prefix caching is broken and the cache has to be cleared
- [ ] uk: Клієнти надсилають запити з неправильним chat template
  en: Clients are sending requests with a wrong chat template

why.uk: Запит у черзі чекає, доки звільниться місце в KV cache для нових блоків. Постійна черга при повному кеші означає брак потужності: потрібні нові репліки, більше памʼяті (quantization, FP8 KV cache, більше GPU) або коротші контексти.
why.en: A queued request waits until there is room in the KV cache for new blocks. A constant queue with a full cache means a lack of capacity: you need more replicas, more memory (quantization, an FP8 KV cache, more GPUs) or shorter contexts.

#### 14

uk: Яке твердження про NVIDIA TensorRT-LLM і Triton Inference Server правильне?
en: Which statement about NVIDIA TensorRT-LLM and Triton Inference Server is correct?

- [ ] uk: Triton — мова для написання GPU kernels, а TensorRT-LLM — формат файлів
  en: Triton is a language for writing GPU kernels; TensorRT-LLM is a file format
- [ ] uk: Обидва однаково добре працюють на GPU NVIDIA, AMD та Apple
  en: Both run equally well on NVIDIA, AMD and Apple GPUs
- [x] uk: TensorRT-LLM прискорює LLM на GPU NVIDIA, Triton може його хостити
  en: TensorRT-LLM optimises LLMs for NVIDIA GPUs; Triton can serve it
- [ ] uk: Обидва — внутрішні модулі vLLM, що вмикаються прапорцем
  en: Both are internal vLLM modules turned on by a flag

why.uk: TensorRT-LLM — бібліотека NVIDIA з оптимізованими kernels і runtime для LLM на її GPU. Triton Inference Server — універсальний сервер для моделей різних фреймворків, і TensorRT-LLM — один із його backends. Мову kernels Triton від OpenAI легко сплутати з ним, але це окремий проєкт.
why.en: TensorRT-LLM is NVIDIA's library of optimised kernels and runtime for LLMs on its GPUs. Triton Inference Server is a general server for models from many frameworks, and TensorRT-LLM is one of its backends. OpenAI's Triton kernel language is easy to confuse with it, but it is a separate project.

#### 15

uk: Що таке expert parallelism під час serving MoE-моделі?
en: What is expert parallelism when serving an MoE model?

- [ ] uk: Кожен GPU тримає повну копію моделі й обробляє лише свої запити
  en: Every GPU holds a full copy of the model and handles only its own requests
- [ ] uk: Router запускає всіх експертів для кожного токена паралельно
  en: The router runs every expert for every token in parallel
- [x] uk: Експерти розкладені між GPU, токени йдуть до GPU свого експерта
  en: Experts are spread across GPUs, and tokens go to their expert's GPU
- [ ] uk: Кожен експерт є окремою моделлю у своєму vLLM-деплої
  en: Each expert is a separate model in its own vLLM deployment

why.uk: В expert parallelism цілі експерти MoE-шарів розкладено по різних GPU, а токени після router пересилаються до GPU з потрібним експертом і назад через all-to-all. Повна копія на кожному GPU — це data parallelism, а router активує лише кілька експертів на токен.
why.en: In expert parallelism whole experts of the MoE layers are placed on different GPUs, and after the router tokens are sent to the GPU holding their expert and back through all-to-all. A full copy on every GPU is data parallelism, and the router activates only a few experts per token.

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

#### 5

uk: Модель має 64 attention heads і 8 KV heads. У вас 3 вільні GPU, і `vllm serve` з `--tensor-parallel-size 3` падає на старті. Чому і що робити?
en: A model has 64 attention heads and 8 KV heads. You have 3 free GPUs, and `vllm serve` with `--tensor-parallel-size 3` fails at startup. Why, and what do you do?

- [ ] uk: Tensor parallelism працює лише на одному GPU, тож треба TP=1
  en: Tensor parallelism works on one GPU only, so use TP=1
- [x] uk: Heads не діляться на 3 порівну, тож брати TP=2 або PP=3
  en: Heads do not split evenly by 3, so use TP=2 or PP=3
- [ ] uk: Для TP потрібен NVLink, тож на PCIe він завжди падає
  en: TP requires NVLink, so it always fails on PCIe
- [ ] uk: vLLM підтримує лише TP=8, тож треба ще 5 GPU
  en: vLLM only supports TP=8, so 5 more GPUs are needed

why.uk: Tensor parallelism ділить attention heads між GPU, тож кількість heads має ділитися на TP. 64 на 3 не ділиться, тому беруть TP=2 (або TP=4, якщо додати GPU) чи pipeline parallelism, який ділить шари, а не heads. Через PCIe TP працює, хоч і повільніше.
why.en: Tensor parallelism splits the attention heads across GPUs, so the head count must be divisible by TP. 64 is not divisible by 3, so use TP=2 (or TP=4 with one more GPU) or pipeline parallelism, which splits layers rather than heads. TP does work over PCIe, only slower.

#### 6

uk: Модель потребує 16 GPU: два вузли по 8 GPU з NVLink усередині та значно повільнішою мережею між вузлами. Яку конфігурацію parallelism обрати?
en: A model needs 16 GPUs: two nodes of 8 GPUs with NVLink inside and a much slower network between the nodes. Which parallelism setup do you pick?

- [ ] uk: TP=16, щоб усі GPU рахували кожен шар разом
  en: TP=16 so all GPUs compute every layer together
- [ ] uk: Data parallelism на 16 GPU, кожен з повною копією моделі
  en: Data parallelism over 16 GPUs, each with a full model copy
- [ ] uk: PP=16, щоб кожен GPU мав одну шістнадцяту шарів
  en: PP=16 so each GPU holds one sixteenth of the layers
- [x] uk: TP=8 усередині вузла і PP=2 між вузлами
  en: TP=8 within a node and PP=2 across nodes

why.uk: Tensor parallelism робить all-reduce на кожному шарі, тож його тримають у межах швидкого NVLink. Pipeline parallelism передає між етапами лише активації на межі шарів, тому він терпиміший до повільної мережі. Data parallelism неможливий, бо модель не вміщається на один GPU, а PP=16 дає довгий конвеєр із простоями.
why.en: Tensor parallelism runs an all-reduce in every layer, so it is kept within fast NVLink. Pipeline parallelism only passes activations at layer boundaries between stages, so it tolerates a slow network better. Data parallelism is impossible since the model does not fit on one GPU, and PP=16 makes a long pipeline full of bubbles.

#### 7

uk: Велику MoE-модель із сотнями експертів запускають на 8 GPU з `--enable-expert-parallel` замість чистого tensor parallelism. Який головний ризик цього вибору?
en: A large MoE model with hundreds of experts runs on 8 GPUs with `--enable-expert-parallel` instead of pure tensor parallelism. What is the main risk of this choice?

- [x] uk: Перекіс навантаження: GPU з популярними експертами гальмують крок
  en: Uneven load: GPUs holding popular experts become bottlenecks
- [ ] uk: Кожен GPU мусить тримати копії всіх експертів, і памʼяті не вистачить
  en: Every GPU must hold copies of all experts, so memory runs out
- [ ] uk: Router перестає працювати, і токени йдуть до випадкових експертів
  en: The router stops working, and tokens go to random experts
- [ ] uk: Expert parallelism вимикає KV cache для attention-шарів
  en: Expert parallelism turns off the KV cache for attention layers

why.uk: З expert parallelism кожен GPU тримає свою частину експертів цілими, а токени розсилаються через all-to-all, що уникає дрібного поділу матриць експертів. Але router розподіляє токени нерівномірно, і GPU з популярними експертами гальмує весь крок, тому потрібен балансувальник (наприклад, EPLB) і моніторинг.
why.en: With expert parallelism each GPU holds its share of experts whole, and tokens are dispatched through all-to-all, avoiding fine-grained splits of expert matrices. But the router spreads tokens unevenly, and a GPU with popular experts slows the whole step, so you need load balancing (for example, EPLB) and monitoring.

#### 8

uk: Під піковим навантаженням у логах vLLM зʼявляються попередження про preemption, а p99 latency окремих запитів різко зростає. Що відбувається?
en: Under peak load the vLLM logs show preemption warnings, and the p99 latency of some requests jumps sharply. What is happening?

- [ ] uk: Kubernetes витісняє pods через брак CPU на вузлі
  en: Kubernetes is evicting pods because the node is short of CPU
- [ ] uk: Клієнти скасовують запити, і сервер їх перезапускає
  en: Clients cancel requests and the server restarts them
- [x] uk: KV cache заповнився: vLLM витісняє запити, а потім перераховує їх
  en: The KV cache is full: vLLM evicts requests and recomputes them later
- [ ] uk: Scheduler переключився на статичний batching через перевантаження
  en: The scheduler switched back to static batching because of the overload

why.uk: Коли запитам, що вже виконуються, потрібні нові блоки KV cache, а вільних немає, vLLM витісняє частину запитів і пізніше перераховує їхній prefill. Це рятує від OOM, але дорого коштує в latency. Допомагають нижчий `--max-num-seqs`, більше памʼяті під KV cache або більше реплік, а лічильник preemptions варто моніторити.
why.en: When running requests need new KV cache blocks and none are free, vLLM preempts some requests and later recomputes their prefill. This prevents OOM but costs a lot of latency. A lower `--max-num-seqs`, more memory for the KV cache or more replicas help, and the preemption counter is worth monitoring.

#### 9

uk: Чотири репліки vLLM з prefix caching стоять за round-robin load balancer. Запити мають довгі спільні system prompts і багатокрокові чати, але hit rate prefix cache низький. Що змінити?
en: Four vLLM replicas with prefix caching sit behind a round-robin load balancer. Requests share long system prompts and multi-turn chats, yet the prefix cache hit rate is low. What do you change?

- [ ] uk: Вимкнути prefix caching, бо з кількома репліками він не працює
  en: Turn off prefix caching, since it does not work with several replicas
- [ ] uk: Обʼєднати всі репліки в одну з tensor parallelism на 4 GPU
  en: Merge all replicas into one with tensor parallelism over 4 GPUs
- [ ] uk: Збільшити `--gpu-memory-utilization`, щоб кеш тримав більше префіксів
  en: Raise `--gpu-memory-utilization` so the cache keeps more prefixes
- [x] uk: Маршрутизувати з урахуванням префікса або сесії, а не round-robin
  en: Route by prefix or session affinity instead of round-robin

why.uk: Кожна репліка має свій KV cache, і round-robin розкидає продовження однієї розмови по різних репліках, тож кожна заново рахує prefill. Prefix-aware або cache-aware routing (наприклад, у SGLang router чи llm-d) надсилає схожі запити туди, де префікс уже в кеші, але треба стежити, щоб навантаження лишалося рівномірним.
why.en: Each replica has its own KV cache, and round-robin scatters the turns of one conversation across replicas, so each recomputes the prefill. Prefix-aware or cache-aware routing (for example, in the SGLang router or llm-d) sends similar requests where the prefix is already cached, while keeping the load balanced.

#### 10

uk: vLLM-деплой перевели на модель іншого сімейства, залишивши прапорці `--enable-auto-tool-choice --tool-call-parser hermes`. Агент перестав викликати tools: `tool_calls` порожні, а JSON виклику приходить текстом у `content`. Що найімовірніше?
en: A vLLM deployment was moved to a model from another family, keeping the flags `--enable-auto-tool-choice --tool-call-parser hermes`. The agent stopped calling tools: `tool_calls` is empty and the call JSON arrives as text in `content`. What is most likely?

- [ ] uk: OpenAI SDK не розбирає `tool_calls` у відповідях сторонніх серверів
  en: The OpenAI SDK does not parse `tool_calls` in replies from third-party servers
- [ ] uk: Tool calling у vLLM працює лише в streaming, тож потрібен `stream=True`
  en: vLLM tool calling only works when streaming, so `stream=True` is required
- [x] uk: Parser не відповідає формату нової моделі: взяти її parser і template
  en: The parser does not match the new model's format: use its parser and template
- [ ] uk: Нова модель надто креативна, і `temperature` 0 поверне `tool_calls`
  en: The new model is too creative, and `temperature` 0 will restore `tool_calls`

why.uk: Модель генерує виклик tool у власному форматі спецтокенів чи JSON, а `--tool-call-parser` витягує його з тексту в поле `tool_calls`. Parser і chat template мають відповідати сімейству моделі (наприклад, `hermes`, `llama3_json`, `mistral`), тому зміну моделі перевіряють контрактними тестами на tool calling.
why.en: The model emits a tool call in its own special-token or JSON format, and `--tool-call-parser` extracts it from the text into the `tool_calls` field. The parser and chat template must match the model family (for example, `hermes`, `llama3_json`, `mistral`), so a model change is checked with tool-calling contract tests.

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

- uk: Завантажити `Qwen/Qwen2.5-7B-Instruct` у bf16, 8-bit і 4-bit NF4 через `BitsAndBytesConfig` на орендованому GPU з 24 GB (L4/A10, ~$0.5–0.8/год) і записати таблицю: variant, `torch.cuda.max_memory_allocated()` (GB), tokens/s при генерації 256 токенів.
  en: Load `Qwen/Qwen2.5-7B-Instruct` in bf16, 8-bit and 4-bit NF4 via `BitsAndBytesConfig` on a rented 24 GB GPU (L4/A10, ~$0.5–0.8/h) and record a table: variant, `torch.cuda.max_memory_allocated()` (GB), tokens/s for a 256-token generation.
- uk: Квантизувати `Qwen/Qwen2.5-7B-Instruct` у W4A16 через LLM Compressor (GPTQ або AWQ) на 512 прикладах з train-частини `ag_news` як calibration data, запустити результат у `vllm serve` і записати розмір чекпойнта та відповідь на тестовий запит. (Орендований GPU на 24 GB із Task 1, ~$0.5–0.8/год, близько 1 год.)
  en: Quantize `Qwen/Qwen2.5-7B-Instruct` to W4A16 with LLM Compressor (GPTQ or AWQ) using 512 `ag_news` train samples as calibration data, serve it with `vllm serve`, and record the checkpoint size and the reply to a test request. (The rented 24 GB GPU from Task 1, ~$0.5–0.8/h, about 1 h.)
- uk: Порахувати perplexity на test-частині WikiText-2 (`max_length=2048`, `stride=512`) для bf16, 8-bit і NF4 варіантів із задачі 1 і записати таблицю variant / perplexity. (Орендований GPU на 24 GB із Task 1, ~$0.5–0.8/год.)
  en: Compute perplexity on the WikiText-2 test split (`max_length=2048`, `stride=512`) for the bf16, 8-bit and NF4 variants from Task 1 and record a variant / perplexity table. (The rented 24 GB GPU from Task 1, ~$0.5–0.8/h.)
- uk: Прогнати bf16 і W4A16 (із задачі 2) через `lm_eval --tasks gsm8k --limit 200` і через 100 прикладів `ag_news` test з промптом-класифікатором на 4 класи (збережіть як `my_eval.jsonl`). Записати accuracy обох і файл із прикладами, де відповіді розійшлися. (Орендований GPU на 24 GB із Task 1, ~$0.5–0.8/год.)
  en: Run bf16 and W4A16 (from Task 2) through `lm_eval --tasks gsm8k --limit 200` and through 100 `ag_news` test items with a 4-class classification prompt (save them as `my_eval.jsonl`). Record both accuracies and a file listing the items where the answers diverge. (The rented 24 GB GPU from Task 1, ~$0.5–0.8/h.)
- uk: Конвертувати `Qwen/Qwen2.5-1.5B-Instruct` у GGUF через `convert_hf_to_gguf.py`, квантизувати в Q8_0 і Q4_K_M через `llama-quantize` і записати таблицю: формат, розмір файлу, tokens/s з `llama-bench -ngl 0` (тільки CPU).
  en: Convert `Qwen/Qwen2.5-1.5B-Instruct` to GGUF with `convert_hf_to_gguf.py`, quantize to Q8_0 and Q4_K_M with `llama-quantize`, and record a table: format, file size, tokens/s from `llama-bench -ngl 0` (CPU only).
- uk: На орендованому L4 (~$0.8/год) запустити `vllm serve` тієї ж моделі без і з `--kv-cache-dtype fp8`, записати рядок "Maximum concurrency" з логів старту та accuracy на `my_eval.jsonl` для обох запусків.
  en: On a rented L4 (~$0.8/h) run `vllm serve` for the same model with and without `--kv-cache-dtype fp8`, and record the "Maximum concurrency" line from the startup logs and the accuracy on `my_eval.jsonl` for both runs.
- uk: (Опційно) На орендованому H100 (~$2–3/год) порівняти FP8-чекпойнт і AWQ int4-чекпойнт тієї самої моделі (наприклад, `Qwen2.5-7B-Instruct`) у vLLM: таблиця — checkpoint, accuracy на `my_eval.jsonl`, output throughput з `vllm bench serve`, чи кернел нативний для GPU (так/ні). FP4 — опційно, лише якщо є Blackwell.
  en: (Optional) On a rented H100 (~$2–3/h) compare an FP8 checkpoint and an AWQ int4 checkpoint of the same model (e.g. `Qwen2.5-7B-Instruct`) in vLLM: a table of checkpoint, accuracy on `my_eval.jsonl`, output throughput from `vllm bench serve`, and native kernel for the GPU (yes/no). FP4 is optional and only if a Blackwell GPU is available.

### Project

uk: Дослідження quantization для `Qwen/Qwen2.5-7B-Instruct` на 4-класовій класифікації `ag_news`: (1) щонайменше три варіанти (bf16, int8 W8A8 або FP8, int4 W4A16 через GPTQ чи AWQ з LLM Compressor на 256–512 прикладах `ag_news` train) запускаються однаковим vLLM-конфігом на одному орендованому L4; (2) таблиця `variant, weights GB, max concurrency, output tokens/s, p50 latency` для кожного варіанта; (3) accuracy на 200+ прикладах `ag_news` test, збалансованих за 4 класами, з розбивкою за класом, і perplexity на WikiText-2; (4) рекомендація найшвидшого варіанта, що втрачає не більше 2 п.п. accuracy в кожному класі порівняно з bf16, а дослідження відтворюється двома командами: одна будує checkpoints, друга — таблиці й рекомендацію. (Орендований GPU, ~$5–10 загалом.)
en: A quantization study for `Qwen/Qwen2.5-7B-Instruct` on 4-class `ag_news` classification: (1) at least three variants (bf16, int8 W8A8 or FP8, int4 W4A16 via GPTQ or AWQ with LLM Compressor on 256–512 `ag_news` train samples) run with the same vLLM config on one rented L4; (2) a table `variant, weights GB, max concurrency, output tokens/s, p50 latency` for each variant; (3) accuracy on 200+ `ag_news` test items balanced across the 4 classes, broken down by class, and WikiText-2 perplexity; (4) a recommendation of the fastest variant that loses at most 2 pp of accuracy in every class against bf16, and the study reproduces with two commands, one that builds the checkpoints and one for the tables and the recommendation. (Rented GPU, ~$5–10 in total.)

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

#### 7

uk: У конфігу GPTQ стоїть `group_size=128`. Що це означає?
en: A GPTQ config has `group_size=128`. What does it mean?

- [ ] uk: Квантизуються лише 128 найважливіших шарів моделі
  en: Only the 128 most important layers of the model are quantized
- [x] uk: Кожна група зі 128 сусідніх ваг отримує власний scale
  en: Each group of 128 adjacent weights gets its own scale
- [ ] uk: Calibration виконується батчами по 128 прикладів
  en: Calibration runs in batches of 128 samples each
- [ ] uk: Ваги округлюються до 128 можливих значень, тобто до 7 біт
  en: Weights are rounded to 128 possible values, that is, 7 bits

why.uk: Замість одного scale на весь канал кожна група зі 128 сусідніх ваг має свій scale (і zero-point), тож outlier псує точність лише своєї групи. Менші групи точніші, але додають більше памʼяті на scales.
why.en: Instead of one scale per channel, each group of 128 adjacent weights has its own scale (and zero-point), so an outlier only hurts the precision of its own group. Smaller groups are more accurate but add more memory for scales.

#### 8

uk: Чим у llama.cpp відрізняються Q4_K_M і Q4_K_S?
en: How do Q4_K_M and Q4_K_S differ in llama.cpp?

- [ ] uk: Q4_K_M призначений для Mac (Metal), а Q4_K_S — для серверів
  en: Q4_K_M is meant for Macs (Metal), and Q4_K_S is meant for servers
- [ ] uk: Q4_K_S зберігає всі тензори в 4 бітах, а Q4_K_M — у 8 бітах
  en: Q4_K_S stores all its tensors in 4 bits, and Q4_K_M in 8 bits
- [x] uk: M лишає частину тензорів у вищих типах, тож він трохи більший
  en: M keeps some tensors in higher-bit types, so it is a bit larger
- [ ] uk: Q4_K_M розрахований на середній контекст, а Q4_K_S — на короткий
  en: Q4_K_M targets medium-length contexts and Q4_K_S short ones

why.uk: Обидва — 4-бітні k-quants з блоками і scales. Суфікси S/M/L показують, скільки чутливих тензорів (частину attention і FFN) збережено у вищих типах на кшталт Q6_K: M — частий компроміс між розміром і якістю.
why.en: Both are 4-bit k-quants with blocks and scales. The S/M/L suffixes show how many sensitive tensors (part of attention and FFN) are kept in higher types such as Q6_K: M is a common balance between size and quality.

#### 9

uk: Чим NF4 з bitsandbytes відрізняється від звичайного int4?
en: How does NF4 from bitsandbytes differ from plain int4?

- [x] uk: Рівні NF4 стоять у квантилях нормального розподілу
  en: NF4 levels sit at normal-distribution quantiles
- [ ] uk: NF4 — це 4-бітний float з нативною апаратною підтримкою на всіх GPU
  en: NF4 is a 4-bit float with native hardware support on every GPU
- [ ] uk: NF4 пакує по 4 ваги в один байт замість двох
  en: NF4 packs four weights into each byte instead of two
- [ ] uk: NF4 квантизує і ваги, і активації, на відміну від int4
  en: NF4 quantizes both weights and activations, unlike int4

why.uk: Ваги нейромереж розподілені приблизно нормально, тому NF4 ставить 16 рівнів щільніше біля нуля, а не рівномірно, як int4. Це формат зберігання з QLoRA: перед множенням ваги деквантизуються в bf16.
why.en: Neural network weights are roughly normally distributed, so NF4 places its 16 levels more densely near zero instead of evenly like int4. It is a storage format from QLoRA: weights are dequantized to bf16 before the multiplication.

#### 10

uk: Чим post-training quantization (GPTQ, AWQ) відрізняється від quantization-aware training (QAT)?
en: How does post-training quantization (GPTQ, AWQ) differ from quantization-aware training (QAT)?

- [ ] uk: PTQ дає вищу якість за QAT за будь-якої розрядності й розміру моделі
  en: PTQ gives better quality than QAT at any bit width and model size
- [ ] uk: QAT працює без GPU, а PTQ потребує кластера для навчання
  en: QAT works without GPUs, while PTQ needs a training cluster
- [ ] uk: PTQ квантизує лише активації, а QAT — лише ваги моделі
  en: PTQ quantizes only activations, and QAT only the weights
- [x] uk: PTQ не потребує навчання, а QAT імітує quantization під час навчання
  en: PTQ needs no training; QAT simulates quantization while training

why.uk: PTQ бере вже навчену модель і на невеликій calibration-вибірці підбирає квантизовані ваги. QAT додає імітацію округлення у forward під час навчання чи донавчання, тож модель адаптується й на низьких бітах зазвичай втрачає менше, але це коштує ресурсів на навчання.
why.en: PTQ takes an already trained model and picks quantized weights using a small calibration sample. QAT adds simulated rounding to the forward pass during training or fine-tuning, so the model adapts and usually loses less at low bit widths, but it costs training compute.

#### 11

uk: Чому для ваг і активацій в inference зазвичай обирають FP8 E4M3, а не E5M2?
en: Why is FP8 E4M3 usually chosen over E5M2 for weights and activations in inference?

- [ ] uk: E4M3 займає менше памʼяті, ніж E5M2, для того самого тензора
  en: E4M3 takes less memory than E5M2 for the same tensor
- [x] uk: E4M3 має більше біт мантиси, тож він точніший
  en: E4M3 has more mantissa bits, so it is more precise
- [ ] uk: E5M2 не підтримують tensor cores жодного GPU
  en: E5M2 is not supported by the tensor cores of any GPU
- [ ] uk: E4M3 зберігає цілі числа, а E5M2 — дробові значення
  en: E4M3 stores integers, while E5M2 stores fractional values

why.uk: Обидва формати займають 8 біт. E4M3 віддає більше біт мантисі й точніше передає значення, а ширший діапазон E5M2 корисніший для градієнтів у навчанні. Вужчий діапазон E4M3 компенсують scales.
why.en: Both formats take 8 bits. E4M3 gives more bits to the mantissa and represents values more precisely, while the wider range of E5M2 suits gradients in training better. Scales make up for the narrower range of E4M3.

#### 12

uk: Що зберігає microscaling-формат на кшталт MXFP4?
en: What does a microscaling format such as MXFP4 store?

- [ ] uk: Один scale на весь тензор і 4-бітні значення
  en: One scale for the whole tensor plus 4-bit values
- [ ] uk: 4-бітні індекси в один codebook, спільний для всієї моделі
  en: 4-bit indices into one codebook shared by the whole model
- [x] uk: Невеликі блоки 4-бітних значень, у кожного блоку свій scale
  en: Small blocks of 4-bit values, each block with its own scale
- [ ] uk: Лише знак і порядок кожної ваги, зовсім без мантиси
  en: Only the sign and exponent of each weight, with no mantissa

why.uk: MX-формати ділять тензор на маленькі блоки (у MXFP4 — по 32 значення) зі спільним scale, тож діапазон підлаштовується під кожен блок. NVFP4 бере ще менші блоки (по 16) з FP8-scale.
why.en: MX formats split a tensor into small blocks (32 values in MXFP4) with a shared scale, so the range adapts to each block. NVFP4 uses even smaller blocks (16 values) with an FP8 scale.

#### 13

uk: Симетрична int8 quantization: максимальне за модулем значення в тензорі 2.54, а scale = absmax / 127. У яке ціле число перейде вага 0.5?
en: Symmetric int8 quantization: the largest absolute value in the tensor is 2.54, and scale = absmax / 127. Which integer does the weight 0.5 become?

- [ ] 50
- [ ] 64
- [ ] 127
- [x] 25

why.uk: scale = 2.54 / 127 = 0.02, тож q = round(0.5 / 0.02) = 25. Значення 127 отримає лише сама вага 2.54, а 50 відповідало б вазі 1.0.
why.en: scale = 2.54 / 127 = 0.02, so q = round(0.5 / 0.02) = 25. Only the weight 2.54 itself maps to 127, and 50 would correspond to a weight of 1.0.

#### 14

uk: Модель на 8B завантажили в 4-bit NF4, і ваги зменшилися приблизно вчетверо. Але з контекстом 32k все одно виникає OOM. Чому?
en: An 8B model was loaded in 4-bit NF4, and the weights shrank about fourfold. But with a 32k context it still runs out of memory. Why?

- [x] uk: KV cache лишається в bf16 і росте з довжиною контексту
  en: The KV cache stays in bf16 and grows with context length
- [ ] uk: NF4 деквантизує всю модель у bf16 перед кожним запитом
  en: NF4 dequantizes the whole model to bf16 before each request
- [ ] uk: 4-бітні ваги займають більше памʼяті на довгому контексті
  en: 4-bit weights take more memory on a long context
- [ ] uk: bitsandbytes вимикає KV cache, тож усе рахується наново
  en: bitsandbytes turns off the KV cache, so all is recomputed

why.uk: Weight quantization зменшує лише ваги. KV cache має свій dtype (зазвичай bf16) і росте лінійно з кількістю токенів, тож на довгому контексті може перевищити розмір ваг. Його зменшують окремо: FP8 KV cache, коротший контекст, менший batch.
why.en: Weight quantization shrinks only the weights. The KV cache has its own dtype (usually bf16) and grows linearly with the number of tokens, so on a long context it can exceed the weights. It is reduced separately: an FP8 KV cache, a shorter context, a smaller batch.

#### 15

uk: Що робить `bnb_4bit_use_double_quant=True` у `BitsAndBytesConfig`?
en: What does `bnb_4bit_use_double_quant=True` do in `BitsAndBytesConfig`?

- [ ] uk: Квантизує модель двічі, щоб зменшити похибку округлення
  en: Quantizes the model twice to reduce rounding error
- [x] uk: Квантизує самі scales, щоб заощадити ще трохи памʼяті
  en: Quantizes the scales themselves to save more memory
- [ ] uk: Зберігає дві копії ваг: у 4 і в 16 бітах
  en: Keeps two copies of the weights: in 4 and 16 bits
- [ ] uk: Вмикає одночасно 4-бітні ваги та 4-бітні активації
  en: Enables both 4-bit weights and 4-bit activations

why.uk: У 4-бітному bitsandbytes кожен блок ваг має свій scale, і ці scales теж займають памʼять. Double quantization (з QLoRA) квантизує їх ще раз і заощаджує частку біта на параметр майже без втрати якості.
why.en: In 4-bit bitsandbytes every block of weights has its own scale, and these scales take memory too. Double quantization (from QLoRA) quantizes them again and saves a fraction of a bit per parameter with almost no quality loss.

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

#### 6

uk: W8A8 int8-модель зі статичними per-tensor scales активацій калібрували на коротких чат-репліках. На довгих запитах з кодом якість різко впала. Що найімовірніше?
en: A W8A8 int8 model with static per-tensor activation scales was calibrated on short chat turns. On long code requests quality dropped sharply. What is most likely?

- [ ] uk: Int8-кернели не підтримують prompts, довші за calibration-приклади
  en: Int8 kernels do not support prompts longer than the calibration samples
- [ ] uk: PTQ ніколи не працює для коду, тож потрібен повний QAT
  en: PTQ never works for code, so the model needs full QAT instead
- [x] uk: Активації виходять за відкалібрований діапазон і обрізаються
  en: Activations exceed the calibrated range and get clipped
- [ ] uk: KV cache переповнився, бо int8-активації займають більше памʼяті
  en: The KV cache overflowed because int8 activations take more memory

why.uk: Static scale фіксується за статистикою calibration, і якщо реальні активації ширші, значення обрізаються. Dynamic per-token scales рахуються під час inference для кожного токена: трохи дорожче, але стійкіше до зсуву розподілу. Інша опція — calibration на даних, схожих на трафік.
why.en: A static scale is fixed from calibration statistics, and if real activations are wider, values get clipped. Dynamic per-token scales are computed at inference time for each token: slightly more expensive but robust to distribution shift. Another option is calibration on data that resembles traffic.

#### 7

uk: Для compute-bound сервісу хочуть W8A8 int8, але наївна quantization активацій ламає якість через outliers. Що робить SmoothQuant?
en: For a compute-bound service the team wants W8A8 int8, but naive activation quantization breaks quality because of outliers. What does SmoothQuant do?

- [ ] uk: Рахує outlier-канали окремим fp16-матмулом, а решту — в int8
  en: Runs outlier channels in a separate fp16 matmul, the rest in int8
- [x] uk: Масштабує канали так, що outliers активацій переходять у ваги
  en: Rescales channels so activation outliers move into the weights
- [ ] uk: Обнуляє outlier-канали, бо вони несуть мало корисного сигналу
  en: Zeroes out outlier channels, since they carry little useful signal
- [ ] uk: Донавчає модель так, щоб в активаціях більше не було outliers
  en: Fine-tunes the model so that activations stop having outliers

why.uk: SmoothQuant ділить кожен канал активацій на коефіцієнт і множить на нього відповідні ваги, тож добуток не змінюється, а діапазони вирівнюються й обидва тензори добре квантизуються в int8. Ділення можна вбудувати в попередній LayerNorm. Окремий fp16-матмул для outliers — це підхід LLM.int8(), він повільніший.
why.en: SmoothQuant divides each activation channel by a factor and multiplies the matching weights by it, so the product is unchanged while the ranges even out and both tensors quantize well to int8. The division can be folded into the preceding LayerNorm. A separate fp16 matmul for outliers is the LLM.int8() approach, which is slower.

#### 8

uk: Ви квантизуєте велику MoE-модель у W4A16. Які шари зазвичай лишають у вищій точності і чому?
en: You are quantizing a large MoE model to W4A16. Which layers are usually kept at higher precision, and why?

- [ ] uk: Експертні FFN, бо саме в них зосереджені знання моделі
  en: The expert FFNs, because the model's knowledge lives there
- [ ] uk: Усі attention-шари, бо MoE-експерти не терплять змішаної точності
  en: All attention layers, because MoE experts cannot handle mixed precision
- [ ] uk: Embeddings і LayerNorm, а все інше квантизують до 2 біт
  en: Embeddings and LayerNorm, while everything else goes to 2 bits
- [x] uk: Router і `lm_head`: вони малі, а похибка змінює вибір експертів
  en: The router and `lm_head`: small, yet errors change expert choice

why.uk: Більшість памʼяті MoE-моделі — у вагах експертів, тож їх quantization дає основний виграш. Router важить мало, але похибка в ньому перекидає токени на інших експертів, а `lm_head` прямо визначає logits, тому обидва зазвичай додають в `ignore`.
why.en: Most of an MoE model's memory sits in the expert weights, so quantizing them gives the main gain. The router is tiny, but an error in it sends tokens to other experts, and `lm_head` directly sets the logits, so both are usually added to `ignore`.

#### 9

uk: Сервіс на моделі 1.5B у bf16 працює на GPU 24 GB, і команда хоче перейти на int4 GPTQ «заради економії памʼяті». Що тут найважливіше врахувати?
en: A service runs a 1.5B model in bf16 on a 24 GB GPU, and the team wants to move to int4 GPTQ "to save memory". What matters most here?

- [ ] uk: Малі моделі мають менше outliers, тож int4 для них майже без втрат
  en: Small models have fewer outliers, so int4 is nearly lossless for them
- [x] uk: Виграш у памʼяті малий, а малі моделі в int4 зазвичай втрачають більше
  en: The memory gain is small, and small models usually lose more in int4
- [ ] uk: Int4 звільнить місце під KV cache і вчетверо прискорить prefill
  en: Int4 frees room for the KV cache and makes prefill four times faster
- [ ] uk: GPTQ працює лише для моделей від 7B, тож треба брати AWQ
  en: GPTQ only works for models from 7B up, so AWQ is needed instead

why.uk: Ваги 1.5B у bf16 займають близько 3 GB, тож int4 звільнить лише ~2 GB із 24, а KV cache і так має багато місця. Водночас у малої моделі менше надлишковості, і похибка округлення сильніше бʼє по якості, тому для неї частіше лишають bf16 або FP8 і перевіряють eval.
why.en: A 1.5B model takes about 3 GB in bf16, so int4 frees only ~2 GB of 24, and the KV cache already has plenty of room. Meanwhile a small model has less redundancy, so rounding error hurts quality more, which is why it usually stays in bf16 or FP8, checked with evals.

#### 10

uk: На 100 прикладах з `temperature` 0.7 int4-версія набрала 78%, а bf16 — 76%. Команда пише: «quantization покращила якість». Що не так?
en: On 100 examples at `temperature` 0.7 the int4 version scored 78% and bf16 scored 76%. The team writes: "quantization improved quality". What is wrong?

- [ ] uk: Нічого: int4 часто працює як регуляризація й покращує модель
  en: Nothing: int4 often acts as regularisation and improves the model
- [ ] uk: Треба порівнювати лише perplexity, бо eval-задачі нестабільні
  en: Only perplexity should be compared, as eval tasks are unstable
- [ ] uk: Треба підняти `temperature` до 1.0, щоб побачити справжню різницю між ними
  en: Raise `temperature` to 1.0 to see the real difference between them
- [x] uk: Це шум: порівнювати попарно, з фіксованим decoding і на більшій вибірці
  en: It is noise: compare per example, fix decoding, use more data

why.uk: На 100 прикладах стандартна похибка точності близько 4 п.п., тож 2 п.п. — це шум, а sampling додає ще варіації. Порівнюють на тих самих прикладах (попарно, з розбором розбіжностей), з greedy decoding або кількома seeds і на більшій доменній вибірці.
why.en: On 100 examples the standard error of accuracy is about 4 points, so 2 points is noise, and sampling adds more variance. Compare on the same examples (paired, reviewing the disagreements), with greedy decoding or several seeds, and on a larger domain sample.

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

- uk: Через `vllm bench serve --dataset-name random` виміряти TTFT для input 512/1k/2k/4k/8k/16k токенів з output 1, потім загальну latency для output 1/64/256/512 при input 1k. Записати дві таблиці і порахувати мс на токен prefill і мс на токен decode. (Орендований GPU, наприклад L4, ~$0.5–0.8/год.)
  en: Using `vllm bench serve --dataset-name random`, measure TTFT for inputs of 512/1k/2k/4k/8k/16k tokens with a 1-token output, then total latency for outputs of 1/64/256/512 at a 1k input. Record two tables and derive ms per prefill token and ms per decode token. (Rented GPU such as an L4, ~$0.5–0.8/h.)
- uk: Через `vllm bench serve` на датасеті з реалістичними довжинами (наприклад, ShareGPT) виміряти TTFT, TPOT та output throughput при кількох `--request-rate` і побудувати криву latency проти throughput. (Орендований GPU, наприклад L4, ~$0.5–0.8/год.)
  en: With `vllm bench serve` on a dataset with realistic lengths (for example, ShareGPT) measure TTFT, TPOT and output throughput at several `--request-rate` values and plot latency against throughput. (Rented GPU such as an L4, ~$0.5–0.8/h.)
- uk: Надіслати 200 запитів зі спільним system prompt на 2k токенів з увімкненим і вимкненим prefix caching і порівняти TTFT та hit rate за `vllm:prefix_cache_hits` і `vllm:prefix_cache_queries`. (Орендований GPU, наприклад L4, ~$0.5–0.8/год.)
  en: Send 200 requests sharing a 2k-token system prompt with prefix caching on and off, and compare TTFT and the hit rate from `vllm:prefix_cache_hits` and `vllm:prefix_cache_queries`. (Rented GPU such as an L4, ~$0.5–0.8/h.)
- uk: Увімкнути n-gram speculative decoding через `--speculative-config` і на задачі, де відповідь копіює вхід (наприклад, "виправ граматику" для 200 абзаців з WikiText), записати acceptance rate з `/metrics` (`vllm:spec_decode_*`) та p50 ITL при concurrency 1 і 32 — з і без speculation. (Орендований GPU, наприклад L4, ~$0.5–0.8/год.)
  en: Enable n-gram speculative decoding via `--speculative-config` and, on a task where the output copies the input (e.g. "fix the grammar" for 200 WikiText paragraphs), record the acceptance rate from `/metrics` (`vllm:spec_decode_*`) and p50 ITL at concurrency 1 and 32, with and without speculation. (Rented GPU such as an L4, ~$0.5–0.8/h.)
- uk: Перебрати сітку `--max-num-seqs` {64,128,256} × `--max-num-batched-tokens` {2048,8192} при фіксованому `--request-rate` на ShareGPT і для кожної комбінації записати goodput з `vllm bench serve --goodput ttft:2000 tpot:100`. Таблиця + конфіг-переможець. (Орендований GPU, наприклад L4, ~$0.5–0.8/год.)
  en: Sweep `--max-num-seqs` {64,128,256} × `--max-num-batched-tokens` {2048,8192} at a fixed `--request-rate` on ShareGPT and record goodput from `vllm bench serve --goodput ttft:2000 tpot:100` for each combination. A table plus the winning config. (Rented GPU such as an L4, ~$0.5–0.8/h.)
- uk: На безкоштовному Colab T4 профілювати `model.generate` для `Qwen/Qwen2.5-0.5B-Instruct` через `torch.profiler`, обгорнувши перший forward і решту кроків у `record_function("prefill")` / `record_function("decode")`, і записати топ-5 CUDA kernels з % часу для кожної фази.
  en: On a free Colab T4, profile `model.generate` for `Qwen/Qwen2.5-0.5B-Instruct` with `torch.profiler`, wrapping the first forward and the remaining steps in `record_function("prefill")` / `record_function("decode")`, and record the top-5 CUDA kernels with % time per phase.

### Project

uk: Звіт з оптимізації inference для `Qwen/Qwen2.5-7B-Instruct` (або моделі з навички model-serving) у vLLM на орендованому L4 під навантаженням з довжинами input/output з ShareGPT і спільним system prompt на 2k токенів у частині запитів: (1) відтворюваний benchmark harness із seed і явними SLO: p95 TTFT ≤ 2 с і p95 ITL ≤ 100 мс; (2) baseline і щонайменше три оптимізації (наприклад, prefix caching, quantization, n-gram speculative decoding, `--max-num-seqs`/`--max-num-batched-tokens`), кожна з яких змінює одне налаштування відносно baseline; (3) таблиця `config, throughput, goodput, p95 TTFT, p95 ITL, $ за 1M output-токенів` за вказаною ціною GPU-години; (4) фінальний конфіг закріплено регресійним бенчмарком зі скриптом, що завершується з ненульовим кодом, коли goodput або p95 TTFT/ITL виходять за пороги. (Орендований GPU, ~$5–15 загалом.)
en: An inference optimization report for `Qwen/Qwen2.5-7B-Instruct` (or the model-serving skill's model) in vLLM on a rented L4, under a workload with ShareGPT input/output lengths and a shared 2k-token system prompt on part of the requests: (1) a reproducible, seeded benchmark harness with explicit SLOs, p95 TTFT ≤ 2 s and p95 ITL ≤ 100 ms; (2) a baseline and at least three optimizations (for example, prefix caching, quantization, n-gram speculative decoding, `--max-num-seqs`/`--max-num-batched-tokens`), each changing one setting against the baseline; (3) a table `config, throughput, goodput, p95 TTFT, p95 ITL, $ per 1M output tokens` at a stated GPU-hour price; (4) the final config is locked in with a regression benchmark script that exits non-zero when goodput or p95 TTFT/ITL breach the thresholds. (Rented GPU, ~$5–15 in total.)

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

#### 7

uk: Що з цього правда про FlashAttention?
en: Which of these is true about FlashAttention?

- [ ] uk: Це наближена attention, яка жертвує точністю заради швидкості
  en: An approximate attention that trades some accuracy for higher speed
- [ ] uk: Вона кешує результати attention між запитами зі спільним prompt
  en: It caches attention outputs between requests that share a prompt
- [x] uk: Точна attention, яку рахують блоками в on-chip памʼяті без матриці n×n у HBM
  en: Exact attention computed in on-chip tiles, without an n×n matrix in HBM
- [ ] uk: Вона дає моделі змогу працювати з контекстом, довшим за той, на якому її навчали
  en: It lets models run at context lengths beyond what they were trained on

why.uk: FlashAttention ділить Q, K, V на блоки, рахує softmax онлайн у швидкій on-chip памʼяті й не записує повну матрицю scores у HBM. Результат математично той самий, а виграш — у меншому трафіку й лінійній памʼяті, тоді як кількість операцій лишається квадратичною.
why.en: FlashAttention splits Q, K and V into tiles, computes softmax online in fast on-chip memory and never writes the full score matrix to HBM. The result is mathematically the same; the gain is less memory traffic and linear memory, while the operation count stays quadratic.

#### 8

uk: Чим EAGLE відрізняється від класичного speculative decoding з окремою draft-моделлю?
en: How does EAGLE differ from classic speculative decoding with a separate draft model?

- [ ] uk: EAGLE пропускає перевірку чернетки цільовою моделлю, тому він швидший
  en: EAGLE skips the target model's check of the draft, which makes it faster
- [ ] uk: EAGLE бере чернетку з повторів у prompt, тож навчання йому не потрібне
  en: EAGLE takes drafts from repeats in the prompt, so it needs no training
- [ ] uk: EAGLE — це будь-яка менша модель того ж сімейства зі спільним tokenizer
  en: EAGLE is any smaller model of the same family with a shared tokenizer
- [x] uk: Draft — легка голова на прихованих станах цільової моделі, навчена під неї
  en: The draft is a light head on the target's hidden states, trained for it

why.uk: EAGLE-голова (зазвичай один шар transformer) передбачає наступні токени за прихованими станами самої цільової моделі, тому вона дешева й має високий acceptance rate. Але її навчають під конкретну цільову модель, а остаточне рішення, як і в інших методах, ухвалює перевірка цільовою моделлю.
why.en: An EAGLE head (usually one transformer layer) predicts upcoming tokens from the target model's own hidden states, so it is cheap and has a high acceptance rate. But it is trained for a specific target model, and as in the other methods the target model's verification has the final say.

#### 9

uk: SLO для запиту: TTFT < 1 с і TPOT < 50 мс. Конфіг A дає 1200 токенів/с, але 30% запитів порушують SLO. Конфіг B дає 900 токенів/с, і всі запити вкладаються в SLO. Що покаже goodput?
en: The per-request SLO is TTFT < 1 s and TPOT < 50 ms. Config A gives 1200 tokens/s, but 30% of requests break the SLO. Config B gives 900 tokens/s, and every request meets the SLO. What will goodput show?

- [ ] uk: A кращий, бо goodput — це пікові tokens/s сервера
  en: A is better, because goodput is the server's peak tokens/s
- [x] uk: Goodput рахує лише запити в межах SLO, тож тут B попереду
  en: Goodput counts only requests within SLO, so B is ahead here
- [ ] uk: Goodput — це частка запитів без HTTP-помилок, тож вони рівні
  en: Goodput is the share of requests without HTTP errors, so they tie
- [ ] uk: Goodput — це throughput, поділений на кількість GPU
  en: Goodput is throughput divided by the number of GPUs used

why.uk: Goodput — це throughput лише тих запитів, що вклалися в SLO. У A корисними лишаються приблизно 70% від 1200, тобто близько 840 токенів/с, що менше за 900 у B. Тому конфіги порівнюють за goodput, а не за піковими tokens/s.
why.en: Goodput is the throughput of only the requests that met the SLO. In A about 70% of 1200 remains useful, roughly 840 tokens/s, which is less than B's 900. That is why configs are compared on goodput, not peak tokens/s.

#### 10

uk: Розробник міряє matmul так: `t = time.time(); y = x @ w; print(time.time() - t)`. Для матриць 1024 і 8192 на GPU час майже однаковий. Чому?
en: A developer times a matmul like this: `t = time.time(); y = x @ w; print(time.time() - t)`. On the GPU the time is almost the same for 1024 and 8192 matrices. Why?

- [ ] uk: Великі матриці повністю потрапляють у кеш L2 і рахуються так само швидко
  en: Large matrices fit entirely in L2 cache, so they are computed just as fast
- [x] uk: Kernels запускаються асинхронно, і без синхронізації видно лише запуск
  en: Kernels launch asynchronously, so without a sync you only time the launch
- [ ] uk: PyTorch рахує matmul на CPU, доки розмір тензора не перевищить поріг
  en: PyTorch runs the matmul on the CPU until the tensor size exceeds a threshold
- [ ] uk: `time.time()` на машинах з GPU не має точності, меншої за секунду
  en: `time.time()` has no sub-second precision on machines with a GPU

why.uk: CUDA-операції PyTorch ставляться в чергу stream і одразу повертають керування, тож вимір без синхронізації показує лише накладні витрати запуску. Правильно робити прогрів, а потім міряти через `torch.cuda.Event` або `torch.cuda.synchronize()` до й після, а для повної картини брати `torch.profiler`.
why.en: PyTorch CUDA ops are queued on a stream and return immediately, so timing without synchronization shows only the launch overhead. The right way is a warm-up, then timing with `torch.cuda.Event` or `torch.cuda.synchronize()` before and after, and `torch.profiler` for the full picture.

#### 11

uk: Модель вміщається на один GPU. Що дасть запуск 4 реплік (data parallelism) за load balancer?
en: The model fits on one GPU. What does running 4 replicas (data parallelism) behind a load balancer give?

- [x] uk: Більше паралельних запитів, а TPOT одного запиту майже той самий
  en: More concurrent requests, but per-request TPOT barely changes
- [ ] uk: Кожен запит генерується вчетверо швидше, бо його ділять між GPU
  en: Each request generates four times faster as it is split across GPUs
- [ ] uk: Спільний KV cache на 4 GPU, тож context window зросте вчетверо
  en: A shared KV cache over 4 GPUs, so the context window grows fourfold
- [ ] uk: Нічого, бо vLLM використовує лише перший GPU на вузлі
  en: Nothing, because vLLM only ever uses the first GPU on a node

why.uk: Кожна репліка — незалежна копія моделі, тож пропускна здатність росте майже лінійно, а швидкість генерації одного запиту лишається тією самою. Знизити latency окремого запиту можна через tensor parallelism, speculative decoding або quantization.
why.en: Each replica is an independent copy of the model, so capacity grows almost linearly while the generation speed of a single request stays the same. Per-request latency is lowered with tensor parallelism, speculative decoding or quantization.

#### 12

uk: Для якого навантаження n-gram speculative decoding (prompt lookup) дасть найбільше прискорення?
en: For which workload does n-gram speculative decoding (prompt lookup) give the biggest speed-up?

- [x] uk: Редагування коду чи тексту, де відповідь копіює шматки prompt
  en: Editing code or text where the reply copies parts of the prompt
- [ ] uk: Генерація креативних історій з високою `temperature` і довгими відповідями
  en: Creative story generation at a high `temperature` with long replies
- [ ] uk: Короткі відповіді «так/ні» на унікальні, не повʼязані запитання
  en: Short yes/no answers to unique, unrelated questions
- [ ] uk: Переклад тексту на мову, якої взагалі немає в prompt
  en: Translation into a language that is absent from the prompt

why.uk: N-gram speculation шукає в контексті послідовність, що збігається з останніми токенами, і пропонує її продовження як чернетку. Це працює, коли вихід повторює вхід (правки коду, витяг із документів), а на новому тексті чернетки майже завжди відхиляються.
why.en: N-gram speculation looks in the context for a sequence matching the latest tokens and proposes its continuation as the draft. It works when the output repeats the input (code edits, extraction from documents), while on new text the drafts are almost always rejected.

#### 13

uk: Що таке MTP (multi-token prediction) у контексті speculative decoding?
en: What is MTP (multi-token prediction) in the context of speculative decoding?

- [ ] uk: Режим, у якому сервер повертає кілька альтернативних відповідей
  en: A mode where the server returns several alternative replies
- [ ] uk: Окрема маленька модель того ж сімейства, яка пише чернетку для великої
  en: A separate small model of the same family that writes drafts for the big one
- [ ] uk: Пошук продовження в тексті, який уже є в prompt
  en: Looking up a continuation in text already present in the prompt
- [x] uk: Модулі, навчені разом з моделлю передбачати наступні токени, як draft
  en: Modules trained with the model to predict later tokens, used as draft

why.uk: Деякі моделі (наприклад, DeepSeek-V3) навчені з MTP-модулями, що передбачають кілька наступних токенів, і під час inference їх використовують як вбудований draft без окремої моделі. Окрема мала модель — це класичний draft model, а пошук у prompt — n-gram.
why.en: Some models (for example, DeepSeek-V3) are trained with MTP modules that predict several upcoming tokens, and at inference time they serve as a built-in draft without a separate model. A separate small model is the classic draft model, and lookup in the prompt is n-gram.

#### 14

uk: У vLLM `block_size` 16 і prefix caching увімкнено. Перший запит уже оброблено. Другий має ті самі перші 40 токенів prompt, а далі відрізняється. Скільки токенів його prompt візьметься з кешу?
en: vLLM has `block_size` 16 and prefix caching on. The first request has already been processed. The second shares its first 40 prompt tokens and differs after that. How many of its prompt tokens come from the cache?

- [ ] 40
- [ ] 16
- [x] 32
- [ ] 0

why.uk: vLLM кешує лише повні блоки, а hash блоку залежить від усіх попередніх токенів. Перші два блоки (32 токени) збігаються повністю, а третій містить і спільні, і різні токени, тож його рахують заново. 16 вийшло б, якби кешувався лише перший блок, а 40 — за кешування з точністю до токена.
why.en: vLLM caches only full blocks, and a block's hash depends on all earlier tokens. The first two blocks (32 tokens) match fully, while the third mixes shared and different tokens, so it is recomputed. 16 would mean only the first block is cached, and 40 would need token-level caching.

#### 15

uk: Prompts короткі, але в пік TTFT зріс з 0.2 до 3 с, а TPOT майже не змінився. Що найімовірніше?
en: Prompts are short, but at peak TTFT grew from 0.2 to 3 s while TPOT barely changed. What is most likely?

- [ ] uk: Модель довше «думає» над першим токеном, коли запитів багато
  en: The model "thinks" longer about the first token under many requests
- [x] uk: Запити чекають у черзі планувальника, а TTFT включає це очікування
  en: Requests wait in the scheduler queue, and TTFT includes that wait
- [ ] uk: Під навантаженням tokenizer переходить у повільний режим
  en: Under load the tokenizer switches into a slower mode
- [ ] uk: TTFT рахує генерацію всієї відповіді, тож росте з навантаженням
  en: TTFT counts generating the whole reply, so it grows with load

why.uk: TTFT вимірюють від надсилання запиту, тож він включає час у черзі, поки для запиту немає місця в batch чи KV cache. Стабільний TPOT означає, що запущені запити генеруються нормально, а бракує ємності: допоможуть більше реплік або більше памʼяті під KV cache.
why.en: TTFT is measured from when the request is sent, so it includes time in the queue while there is no room in the batch or KV cache. A stable TPOT means running requests generate normally and capacity is short: more replicas or more memory for the KV cache help.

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

#### 6

uk: Для draft-моделі збільшили `num_speculative_tokens` з 3 до 8, і ITL погіршився. Чому?
en: With a draft model, `num_speculative_tokens` was raised from 3 to 8, and ITL got worse. Why?

- [ ] uk: Більше чернеткових токенів змінює розподіл відповідей цільової моделі
  en: More draft tokens change the target model's output distribution
- [ ] uk: KV cache draft-моделі витісняє ваги цільової моделі з GPU
  en: The draft model's KV cache pushes the target weights off the GPU
- [ ] uk: vLLM обмежує batch одним запитом, коли чернетка довша за пʼять токенів
  en: vLLM limits the batch to a single request when drafts exceed five tokens
- [x] uk: Далекі токени чернетки приймаються рідко, а draft усіх 8 коштує щокроку
  en: Later draft tokens are rarely accepted, but drafting all 8 still costs

why.uk: Токен чернетки приймається лише тоді, коли прийняті всі попередні, тож очікувана кількість прийнятих токенів швидко насичується, а draft генерує всі k послідовно і цільова модель перевіряє їх усі. Оптимальне k підбирають за acceptance rate на своєму трафіку.
why.en: A draft token is accepted only if all earlier ones were, so the expected number of accepted tokens saturates quickly, while the draft generates all k in sequence and the target model verifies them all. The best k is tuned from the acceptance rate on your own traffic.

#### 7

uk: Та сама модель і та сама concurrency: на запитах з контекстом 100k TPOT помітно вищий, ніж на запитах на 2k. Чому?
en: Same model, same concurrency: with 100k-token contexts TPOT is noticeably higher than with 2k-token ones. Why?

- [ ] uk: На довгому контексті модель повторює весь prefill prompt на кожному кроці
  en: On long contexts the model reruns the full prefill at every single step
- [x] uk: Кожен крок decode читає весь KV cache запиту, а він росте з контекстом
  en: Each decode step reads the whole KV cache, which grows with context
- [ ] uk: FlashAttention вимикається для контексту, довшого за 32k токенів
  en: FlashAttention is switched off for contexts longer than 32k tokens
- [ ] uk: Довгий контекст збільшує розмір ваг, які читаються на кожному кроці
  en: A long context makes the weights read at every step larger

why.uk: Ваги читаються один раз на крок для всього batch, а KV cache — окремо для кожного запиту, тож на 100k він стає основним трафіком памʼяті. Допомагають моделі з GQA чи MLA, FP8 KV cache та обмеження concurrency для довгих запитів.
why.en: Weights are read once per step for the whole batch, but the KV cache is read separately for each request, so at 100k it becomes the main memory traffic. Models with GQA or MLA, an FP8 KV cache and limiting concurrency for long requests help.

#### 8

uk: Навантаження: документи на 30k токенів, відповіді на 150 токенів, а на початку всіх prompts спільний шаблон інструкцій. Яка оптимізація, найімовірніше, дасть найменше?
en: The workload: 30k-token documents, 150-token replies, and every prompt starts with a shared instruction template. Which optimization is likely to give the least?

- [x] uk: Speculative decoding для швидшої генерації відповіді
  en: Speculative decoding to speed up reply generation
- [ ] uk: FP8 W8A8 на GPU з FP8 tensor cores для швидшого prefill
  en: FP8 W8A8 on a GPU with FP8 tensor cores for a faster prefill
- [ ] uk: Prefix caching для спільного шаблону інструкцій
  en: Prefix caching for the shared instruction template
- [ ] uk: FP8 KV cache, щоб одночасно вміщалося більше запитів на 30k
  en: An FP8 KV cache so more 30k-token requests fit at once

why.uk: Тут більшість часу йде на prefill 30k токенів, а decode 150 токенів — мала частка, тож speculative decoding, що прискорює лише decode, мало що змінить. Prefix caching зрізає спільний prefill, FP8-матмули прискорюють compute-bound prefill, а FP8 KV cache вміщає більше довгих запитів.
why.en: Most of the time here goes to prefilling 30k tokens, and decoding 150 tokens is a small share, so speculative decoding, which only speeds up decode, changes little. Prefix caching cuts the shared prefill, FP8 matmuls speed up the compute-bound prefill, and an FP8 KV cache fits more long requests.

#### 9

uk: Hit rate prefix caching уночі 80%, а в пік падає до 20%, хоча шаблони prompts ті самі. Що найімовірніше?
en: The prefix caching hit rate is 80% at night but drops to 20% at peak, although the prompt templates are the same. What is most likely?

- [ ] uk: Під навантаженням vLLM автоматично вимикає prefix caching, щоб захистити latency
  en: Under load vLLM automatically turns prefix caching off to protect latency
- [x] uk: Кешовані блоки лежать у вільній памʼяті KV і витісняються, коли її бракує
  en: Cached blocks live in free KV memory and get evicted when it runs short
- [ ] uk: У пік відповіді довші, а кеш зберігає лише output-токени
  en: At peak replies are longer, and the cache stores only output tokens
- [ ] uk: Hash префіксів залежить від часу доби, тож кеш скидається
  en: Prefix hashes depend on the time of day, so the cache gets reset

why.uk: Prefix cache не має окремої памʼяті: блоки завершених запитів лишаються в пулі KV cache, доки їх не витіснять за LRU під нові запити. У пік активні запити займають майже всю памʼять, і кеш витісняється раніше, ніж до нього повернуться. Допомагають більше памʼяті під KV (FP8 KV cache, більше реплік) і cache-aware routing.
why.en: The prefix cache has no separate memory: blocks of finished requests stay in the KV cache pool until LRU eviction hands them to new requests. At peak, active requests take almost all memory, and the cache is evicted before anyone comes back to it. More KV memory (FP8 KV cache, more replicas) and cache-aware routing help.

#### 10

uk: Нічна задача: класифікувати 10M документів, latency не важлива, важить лише вартість. Який підхід правильний?
en: A nightly job: classify 10M documents; latency does not matter, only cost does. Which approach is right?

- [ ] uk: Мінімізувати TTFT: малий `--max-num-seqs` і speculative decoding
  en: Minimise TTFT: a small `--max-num-seqs` and speculative decoding
- [ ] uk: Tensor parallelism на всі GPU, щоб кожен документ проходив найшвидше
  en: Tensor parallelism across all GPUs so each document finishes fastest
- [x] uk: Максимізувати throughput: великі batches, DP-репліки, ігнорувати ITL
  en: Maximise throughput: big batches, data-parallel replicas, ignore ITL
- [ ] uk: Надсилати документи по одному, щоб уникнути preemption
  en: Send documents one at a time to avoid any preemption

why.uk: Без SLO на latency мірило — вартість документа, тобто throughput на GPU-годину. Великий batch повністю завантажує GPU, а data parallelism масштабується без комунікацій, тоді як TP і speculative decoding купують latency ціною throughput.
why.en: With no latency SLO the measure is cost per document, that is, throughput per GPU-hour. Large batches fully load the GPU and data parallelism scales without communication, while TP and speculative decoding buy latency at the cost of throughput.
