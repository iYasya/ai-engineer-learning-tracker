# ML Engineer

uk: ML Engineer
en: ML Engineer
order: 9

## Summary

uk: Навчає та доставляє в production моделі на власних даних: від класичного ML на табличних даних до нейромереж на PyTorch. Відповідає за відтворюваність експериментів, автоматизовані training pipelines і моніторинг якості моделей після релізу.
en: Trains models on in-house data and ships them to production, from classical ML on tabular data to neural networks in PyTorch. Owns reproducible experiments, automated training pipelines and monitoring of model quality after release.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| testing | 2 | 3 |
| backend-api | 2 | 3 |
| sql-postgres | 2 | 3 |
| docker-ci | 2 | 3 |
| ml-basics | 3 | 4 |
| llm-basics | 2 | 2 |
| gpu-fundamentals | 1 | 2 |
| hf-transformers | 1 | 2 |
| data-quality | 2 | 3 |
| kubernetes | 0 | 2 |
| pytorch | 3 | 4 |
| classical-ml | 3 | 4 |
| experiment-tracking | 3 | 4 |
| ml-pipelines | 3 | 4 |
| model-monitoring | 2 | 4 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: pytorch

uk: PyTorch
en: PyTorch
requires: ml-basics

### Description

uk: Тензори, autograd і `nn.Module`, `Dataset` та `DataLoader`, власний training loop з optimizer, loss і валідацією. Збереження й відновлення через `state_dict`, відтворюваність, навчання на GPU та mixed precision (AMP).
en: Tensors, autograd and `nn.Module`, `Dataset` and `DataLoader`, a hand-written training loop with an optimizer, a loss and validation. Saving and resuming via `state_dict`, reproducibility, GPU training and mixed precision (AMP).

### Sources

- [PyTorch: Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)
- [PyTorch: Automatic differentiation with torch.autograd](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html)
- [PyTorch: Datasets and DataLoaders](https://docs.pytorch.org/tutorials/beginner/basics/data_tutorial.html)
- [PyTorch: Saving and loading models](https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html)
- [PyTorch: Automatic mixed precision (torch.amp)](https://docs.pytorch.org/docs/stable/amp.html)
- [Andrej Karpathy: A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/)

### Tasks

- uk: На даних з `make_classification(n_samples=500, n_features=5)` реалізувати логістичну регресію на тензорах з `requires_grad=True`, викликати `backward()` і перевірити `torch.allclose` градієнта з аналітичною формулою `X.T @ (sigmoid(Xw) - y) / n`.
  en: On `make_classification(n_samples=500, n_features=5)` data implement logistic regression on tensors with `requires_grad=True`, call `backward()` and check with `torch.allclose` that the gradient matches the analytic `X.T @ (sigmoid(Xw) - y) / n`.
- uk: Зберегти California Housing (`fetch_california_housing`) у CSV, написати для нього `Dataset` і `DataLoader` з `batch_size=64`, `shuffle=True` і записати час епохи при `num_workers` 0 і 4.
  en: Save California Housing (`fetch_california_housing`) to CSV, write a `Dataset` and a `DataLoader` for it with `batch_size=64`, `shuffle=True`, and record epoch time with `num_workers` 0 and 4.
- uk: Описати MLP як `nn.Module` і написати training loop з `model.train()`/`model.eval()`, валідацією під `torch.no_grad()` та early stopping за validation loss.
  en: Define an MLP as an `nn.Module` and write a training loop with `model.train()`/`model.eval()`, validation under `torch.no_grad()` and early stopping on validation loss.
- uk: Перенавчити MLP із задачі 3 на одному batch до loss < 0.01, потім по черзі внести 2 баги (без `optimizer.zero_grad()`, перемішані labels) і записати для кожного, чи перевірка його ловить.
  en: Overfit the MLP from Task 3 on one batch to loss < 0.01, then inject 2 bugs one at a time (no `optimizer.zero_grad()`, shuffled labels) and record for each whether the check catches it.
- uk: Зберігати checkpoint (`state_dict` моделі й optimizer, епоха) і показати, що відновлене навчання з фіксованими seeds дає ту саму криву loss, що й безперервне.
  en: Save a checkpoint (model and optimizer `state_dict`, epoch) and show that resumed training with fixed seeds gives the same loss curve as an uninterrupted run.
- uk: На безкоштовному Colab T4 навчити ResNet-18 з `torchvision` на CIFAR-10 одну епоху в fp32 і з `torch.autocast(dtype=torch.float16)` + `GradScaler` і записати таблицю: час епохи, `torch.cuda.max_memory_allocated()`, test accuracy.
  en: On a free Colab T4 train `torchvision` ResNet-18 on CIFAR-10 for one epoch in fp32 and with `torch.autocast(dtype=torch.float16)` + `GradScaler`, and record a table: epoch time, `torch.cuda.max_memory_allocated()`, test accuracy.

### Project

uk: Табличний класифікатор на PyTorch з відтворюваним навчанням на adult (`fetch_openml("adult", version=2)`; ціль `class` як 0/1, категоріальні колонки закодовані one-hot під час збереження в CSV): (1) скрипт навчання з TOML-конфігом запускається на CPU і на CUDA GPU (безкоштовний Colab T4) без змін коду й друкує обраний device; (2) checkpoint (`state_dict` моделі й optimizer, епоха, seed) зберігається щоепохи, а запуск, перерваний після епохи 2 і відновлений, дає ту саму validation loss по епохах, що й безперервний, з допуском 1e-6 на CPU; (3) таблиця в README з колонками модель | accuracy | macro F1 на тих самих test-рядках порівнює MLP з baseline scikit-learn `LogisticRegression`; (4) функція inference завантажує ваги через `torch.load(..., weights_only=True)`, застосовує збережену стандартизацію і покрита тестом на фіксованому вході з відомою відповіддю.
en: A tabular classifier in PyTorch with reproducible training on adult (`fetch_openml("adult", version=2)`; the target `class` as 0/1, categorical columns one-hot encoded when saving the CSV): (1) the training script runs from a TOML config on CPU and on a CUDA GPU (free Colab T4) without code changes and prints the chosen device; (2) a checkpoint (model and optimizer `state_dict`, epoch, seed) is saved every epoch, and a run interrupted after epoch 2 and resumed gives the same per-epoch validation loss as an uninterrupted run within 1e-6 on CPU; (3) a README table with columns model | accuracy | macro F1 on the same test rows compares the MLP with a scikit-learn `LogisticRegression` baseline; (4) the inference function loads weights with `torch.load(..., weights_only=True)`, applies the stored standardisation and is covered by a test on a fixed input with a known answer.

### Quiz: basic

#### 1

uk: Навіщо викликати `optimizer.zero_grad()` на кожному кроці навчання?
en: Why call `optimizer.zero_grad()` on every training step?

- [ ] uk: Щоб повернути ваги моделі до початкової ініціалізації
  en: To reset the weights to their initial values
- [ ] uk: Щоб звільнити памʼять GPU, зайняту активаціями
  en: To free the GPU memory taken by activations
- [x] uk: Бо за замовчуванням градієнти в `.grad` накопичуються
  en: Because gradients in `.grad` accumulate by default
- [ ] uk: Щоб скинути learning rate до значення з конфігу
  en: To reset the learning rate to the config value

why.uk: `backward()` додає нові градієнти до вже наявних у `.grad`. Без обнулення крок optimizer використовує суму градієнтів кількох batch, що ламає навчання (якщо це не навмисне gradient accumulation).
why.en: `backward()` adds new gradients to whatever is already in `.grad`. Without zeroing, the optimizer step uses a sum over several batches, which breaks training (unless that is deliberate gradient accumulation).

#### 2

uk: Що робить `model.eval()`?
en: What does `model.eval()` do?

- [x] uk: Перемикає dropout і batch norm у режим inference
  en: Switches dropout and batch norm to inference behaviour
- [ ] uk: Вимикає autograd, тож градієнти більше не рахуються
  en: Turns off autograd, so gradients are not computed
- [ ] uk: Заморожує ваги, щоб optimizer не міг їх змінити
  en: Freezes weights so the optimizer cannot change them
- [ ] uk: Переносить модель на CPU для стабільного inference
  en: Moves the model to the CPU for stable inference

why.uk: `eval()` змінює лише поведінку шарів на кшталт dropout і batch norm. Обчислення градієнтів вимикають окремо через `torch.no_grad()` або `torch.inference_mode()`.
why.en: `eval()` only changes the behaviour of layers like dropout and batch norm. Gradient tracking is turned off separately with `torch.no_grad()` or `torch.inference_mode()`.

#### 3

uk: Що очікує на вході `nn.CrossEntropyLoss` для багатокласової класифікації?
en: What does `nn.CrossEntropyLoss` expect as input for multi-class classification?

- [ ] uk: Ймовірності класів після `softmax`
  en: Class probabilities after `softmax`
- [ ] uk: Log-ймовірності після `log_softmax`
  en: Log-probabilities after `log_softmax`
- [ ] uk: Ймовірності кожного класу після `sigmoid`
  en: Per-class probabilities after `sigmoid`
- [x] uk: Сирі logits з останнього лінійного шару
  en: Raw logits from the last linear layer

why.uk: `CrossEntropyLoss` сам застосовує `log_softmax` і NLL. Якщо подати йому ймовірності після `softmax`, нормалізація відбудеться двічі, і навчання погіршиться без жодної помилки. Log-ймовірності очікує `NLLLoss`.
why.en: `CrossEntropyLoss` applies `log_softmax` and NLL itself. Feeding it probabilities after `softmax` normalises twice and quietly hurts training. Log-probabilities are what `NLLLoss` expects.

#### 4

uk: Який спосіб збереження моделі для подальшого inference рекомендує документація PyTorch?
en: Which way of saving a model for later inference does the PyTorch documentation recommend?

- [ ] uk: Зберегти весь обʼєкт моделі через `torch.save(model)`
  en: Save the whole model object with `torch.save(model)`
- [x] uk: Зберегти `state_dict` і відновити його в класі моделі
  en: Save the `state_dict` and load it into the model class
- [ ] uk: Експортувати ваги кожного шару окремо в JSON
  en: Export each layer's weights separately to JSON
- [ ] uk: Зберегти лише `state_dict` optimizer з останнього кроку
  en: Save only the optimizer `state_dict` from the last step

why.uk: `state_dict` — це словник тензорів, не привʼязаний до шляхів класів і структури файлів проєкту. Pickle усієї моделі ламається після рефакторингу коду, а ваги optimizer потрібні лише для продовження навчання.
why.en: A `state_dict` is a dictionary of tensors not tied to class paths or the project's file layout. Pickling the whole model breaks after code refactoring, and optimizer state is only needed to resume training.

#### 5

uk: Навчання падає з помилкою «Expected all tensors to be on the same device». Що найімовірніше виправити?
en: Training fails with "Expected all tensors to be on the same device". What is most likely the fix?

- [ ] uk: Зменшити `batch_size`, щоб batch вмістився в памʼять GPU
  en: Lower `batch_size` so the batch fits into GPU memory
- [ ] uk: Встановити `num_workers=0`, щоб уникнути гонок у `DataLoader`
  en: Set `num_workers=0` to avoid races in the `DataLoader`
- [x] uk: Перенести і модель, і кожен batch на той самий `device`
  en: Move both the model and every batch to the same `device`
- [ ] uk: Перевстановити PyTorch з версією CUDA під ваш драйвер
  en: Reinstall PyTorch with the CUDA version matching your driver

why.uk: Модель переносять через `model.to(device)` один раз, а тензори batch — на кожному кроці. Нестача памʼяті дає іншу помилку (out of memory), як і несумісний драйвер.
why.en: The model is moved once with `model.to(device)`, and batch tensors on every step. Running out of memory gives a different error (out of memory), and so does a driver mismatch.

#### 6

uk: Навіщо обгортати validation loop у `torch.no_grad()` або `torch.inference_mode()`?
en: Why wrap the validation loop in `torch.no_grad()` or `torch.inference_mode()`?

- [ ] uk: Інакше validation-дані теж оновлюватимуть ваги моделі на кожному кроці
  en: Otherwise the validation data would also update the model weights on each step
- [ ] uk: Бо без цього dropout лишається увімкненим під час validation
  en: Because without it dropout stays switched on during validation
- [ ] uk: Щоб результати validation стали повністю детермінованими між запусками
  en: To make validation results fully deterministic across repeated runs
- [x] uk: Щоб не будувати граф обчислень і заощадити памʼять і час
  en: To skip building the autograd graph and save memory and time

why.uk: Без цього autograd зберігає проміжні активації для можливого `backward()`. Ваги без кроку optimizer не змінюються, а dropout вимикає `model.eval()`.
why.en: Without it, autograd keeps intermediate activations for a possible `backward()`. Weights do not change without an optimizer step, and dropout is turned off by `model.eval()`.

#### 7

uk: Training loop рахує середній loss епохи як `total_loss += loss` і з кожним кроком памʼять GPU зростає. Що не так?
en: A training loop sums the epoch loss as `total_loss += loss`, and GPU memory grows with every step. What is wrong?

- [ ] uk: `DataLoader` не звільняє batch, доки епоха не закінчиться
  en: The `DataLoader` keeps every batch until the epoch ends
- [x] uk: `total_loss` тримає граф кожного кроку; треба `loss.item()`
  en: `total_loss` holds every step's graph; use `loss.item()`
- [ ] uk: Optimizer зберігає копію loss для кожного кроку навчання
  en: The optimizer keeps a copy of the loss for every training step
- [ ] uk: Без `model.eval()` усі активації кроку лишаються в памʼяті GPU
  en: Without `model.eval()` all activations stay in memory

why.uk: Сума тензорів з `requires_grad` сама стає частиною графа і тримає його живим разом з активаціями. `loss.item()` повертає Python-число без графа.
why.en: Summing tensors that require grad builds a graph that keeps every step's activations alive. `loss.item()` returns a plain Python number with no graph attached.

#### 8

uk: У `__init__` шари зберегли так: `self.layers = [nn.Linear(64, 64) for _ in range(3)]`. Що станеться під час навчання?
en: In `__init__` the layers are stored as `self.layers = [nn.Linear(64, 64) for _ in range(3)]`. What happens during training?

- [x] uk: Їх немає в `model.parameters()`, тож вони не навчаються
  en: Their weights skip `model.parameters()`, so they never train
- [ ] uk: PyTorch видасть помилку, бо атрибут модуля не може бути списком
  en: PyTorch raises an error because a module attribute cannot be a list
- [ ] uk: Усе працює так само, як із `nn.Sequential`, лише трохи повільніше
  en: Everything works as with `nn.Sequential`, only a little slower
- [ ] uk: Три шари ділитимуть одні й ті самі ваги, бо створені в одному циклі
  en: The three layers share the same weights because one loop created them

why.uk: `nn.Module` реєструє лише підмодулі, присвоєні напряму, або в `nn.ModuleList`/`nn.ModuleDict`. Шари у звичайному списку не потрапляють у `parameters()`, `state_dict()` і `model.to(device)`.
why.en: `nn.Module` registers only submodules assigned directly or held in `nn.ModuleList`/`nn.ModuleDict`. Layers in a plain list are missing from `parameters()`, `state_dict()` and `model.to(device)`.

#### 9

uk: Що виведе `print(w.grad)` після `w = torch.ones(3, requires_grad=True)`, `y = (w * 2).sum()` і `y.backward()`?
en: What does `print(w.grad)` show after `w = torch.ones(3, requires_grad=True)`, `y = (w * 2).sum()` and `y.backward()`?

- [ ] `tensor([1., 1., 1.])`
- [x] `tensor([2., 2., 2.])`
- [ ] `tensor(6.)`
- [ ] `None`

why.uk: `y = 2·w₁ + 2·w₂ + 2·w₃`, тож похідна за кожним елементом дорівнює 2. `.grad` має ту саму форму, що й `w`; `6` — це значення `y`, а не градієнт.
why.en: `y = 2·w₁ + 2·w₂ + 2·w₃`, so the derivative for each element is 2. `.grad` has the same shape as `w`; `6` is the value of `y`, not the gradient.

#### 10

uk: Чим `torch.inference_mode()` відрізняється від `torch.no_grad()`?
en: How does `torch.inference_mode()` differ from `torch.no_grad()`?

- [ ] uk: Він ще й перемикає dropout і batch norm у режим inference
  en: It also switches dropout and batch norm to inference behaviour
- [ ] uk: Він автоматично переносить модель на GPU, якщо вона доступна
  en: It moves the model to the GPU automatically when one is available
- [ ] uk: Він вмикає mixed precision для всіх операцій усередині блоку
  en: It turns on mixed precision for every operation inside the block
- [x] uk: Ще й вимикає облік версій; тензори з нього не йдуть в autograd
  en: Also skips version tracking; its tensors cannot enter autograd

why.uk: `inference_mode` додатково прибирає службовий облік autograd, тому трохи швидший, але створені в ньому тензори не можна потім використати в обчисленнях з градієнтами. Dropout і batch norm, як і раніше, перемикає лише `model.eval()`.
why.en: `inference_mode` also drops autograd bookkeeping, so it is a bit faster, but tensors created inside it cannot later be used in computations that need gradients. Dropout and batch norm are still switched only by `model.eval()`.

#### 11

uk: Batch із 64 прикладів не влазить у GPU, тому ви вантажите batch по 16 і хочете градієнт як для 64. Як правильно?
en: A batch of 64 does not fit on the GPU, so you load batches of 16 and want the gradient of a 64 batch. What is the right way?

- [ ] uk: Викликати `optimizer.step()` після кожного batch, але з learning rate, поділеним на 4
  en: Call `optimizer.step()` after every batch with the learning rate divided by 4
- [ ] uk: Викликати `zero_grad()` перед кожним `backward()`, а `step()` — раз на 4 batch
  en: Call `zero_grad()` before every `backward()` and `step()` once every 4 batches
- [x] uk: Ділити loss на 4, робити `backward()` щоразу, а `step()` і `zero_grad()` — раз на 4
  en: Divide the loss by 4, call `backward()` every time, `step()` and `zero_grad()` every 4
- [ ] uk: Зібрати loss чотирьох batch у список і викликати `backward()` для кожного окремо
  en: Collect the losses of four batches in a list and call `backward()` on each separately

why.uk: Градієнти накопичуються в `.grad`, тож чотири `backward()` поспіль дають їхню суму; ділення на 4 перетворює її на середнє, як для batch 64. Обнулення перед кожним `backward()` стирає накопичене.
why.en: Gradients accumulate in `.grad`, so four `backward()` calls give their sum; dividing by 4 turns it into the mean of a 64 batch. Zeroing before every `backward()` wipes what was accumulated.

#### 12

uk: Навіщо `DataLoader(..., pin_memory=True)` під час навчання на GPU?
en: Why use `DataLoader(..., pin_memory=True)` when training on a GPU?

- [x] uk: Щоб batch лежав у page-locked памʼяті й швидше копіювався на GPU
  en: So batches sit in page-locked memory and copy to the GPU faster
- [ ] uk: Щоб закріпити кожен batch за певним worker і уникнути гонок
  en: To pin each batch to one worker and avoid race conditions
- [ ] uk: Щоб тримати весь датасет у памʼяті GPU між епохами навчання
  en: To keep the whole dataset in GPU memory between training epochs
- [ ] uk: Щоб зафіксувати порядок batch і зробити навчання повністю відтворюваним
  en: To fix the batch order and make training reproducible

why.uk: Копіювання на GPU з page-locked (pinned) памʼяті хоста швидше і з `tensor.to(device, non_blocking=True)` може йти асинхронно з обчисленнями. На порядок batch і розподіл між workers це не впливає.
why.en: Copies to the GPU from page-locked (pinned) host memory are faster and, with `tensor.to(device, non_blocking=True)`, can overlap with compute. It does not affect batch order or how work is split across workers.

#### 13

uk: Що відбувається з вагами моделі всередині `torch.autocast(device_type="cuda", dtype=torch.bfloat16)`?
en: What happens to the model weights inside `torch.autocast(device_type="cuda", dtype=torch.bfloat16)`?

- [ ] uk: Ваги назавжди конвертуються в bf16, щоб заощадити памʼять
  en: The weights are converted to bf16 for good to save memory
- [ ] uk: Ваги копіюються на CPU, а на GPU лишаються лише активації
  en: The weights are copied to the CPU and only activations stay on the GPU
- [ ] uk: Усі операції, включно з softmax і loss, рахуються лише в bf16
  en: Every operation, including softmax and the loss, runs only in bf16
- [x] uk: Ваги лишаються fp32, а matmul і conv рахуються в bf16
  en: The weights stay fp32 while matmul and conv run in bf16

why.uk: Autocast обирає точність для кожної операції: matmul і згортки йдуть у нижчій точності, а чутливі операції на кшталт softmax і loss лишаються у fp32. Параметри й оновлення optimizer зберігаються у fp32.
why.en: Autocast picks a precision per operation: matmuls and convolutions run in lower precision, while sensitive ops such as softmax and losses stay in fp32. Parameters and optimizer updates are kept in fp32.

#### 14

uk: Після `model = torch.compile(model)` перші кроки навчання помітно повільніші, а далі швидші, ніж без compile. Чому?
en: After `model = torch.compile(model)` the first training steps are noticeably slower, and later ones faster than without compile. Why?

- [x] uk: На першому виклику захоплюється граф і компілюються kernels
  en: The first call captures the graph and compiles the kernels
- [ ] uk: Compile спершу проганяє модель на CPU, щоб перевірити коректність
  en: Compile first runs the model on the CPU to check correctness
- [ ] uk: Перші кроки компілятор вимикає autograd, а потім вмикає знову
  en: The compiler disables autograd for the first steps, then re-enables it
- [ ] uk: Compile поступово збільшує batch size, доки GPU не заповниться
  en: Compile grows the batch size step by step until the GPU is full

why.uk: `torch.compile` через TorchDynamo захоплює граф і генерує оптимізовані kernels (за замовчуванням TorchInductor) під час першого виклику. Нові форми входів чи інші умови можуть викликати повторну компіляцію.
why.en: `torch.compile` captures the graph with TorchDynamo and generates optimized kernels (TorchInductor by default) on the first call. New input shapes or other conditions can trigger a recompile.

#### 15

uk: Модуль зберігає фіксовану маску як `self.mask = torch.tril(torch.ones(n, n))`. Після `model.to("cuda")` forward падає з помилкою про різні devices. Як виправити?
en: A module stores a fixed mask as `self.mask = torch.tril(torch.ones(n, n))`. After `model.to("cuda")` the forward fails with a device mismatch error. How do you fix it?

- [ ] uk: Обгорнути маску в `nn.Parameter`, щоб optimizer її оновлював
  en: Wrap the mask in `nn.Parameter` so the optimizer updates it
- [ ] uk: Викликати `torch.cuda.set_device(0)` перед створенням моделі
  en: Call `torch.cuda.set_device(0)` before building the model
- [x] uk: Зареєструвати маску через `self.register_buffer("mask", ...)`
  en: Register the mask with `self.register_buffer("mask", ...)`
- [ ] uk: Створювати маску в `__init__` одразу з параметром `requires_grad=True`
  en: Create the mask in `__init__` with `requires_grad=True`

why.uk: Buffer — це тензор стану модуля без градієнтів: він переїжджає разом із `model.to()` і потрапляє в `state_dict`. `nn.Parameter` теж переїхав би, але маска стала б вагою, яку змінює optimizer.
why.en: A buffer is module state without gradients: it moves with `model.to()` and is saved in the `state_dict`. `nn.Parameter` would move too, but the mask would become a weight the optimizer changes.

### Quiz: advanced

#### 1

uk: Після кількох епох навчання з fp16 AMP loss стає NaN. Що найімовірніше і що робити?
en: After a few epochs of fp16 AMP training the loss becomes NaN. What is most likely, and what do you do?

- [ ] uk: `DataLoader` погано перемішує дані: вимкнути `shuffle`
  en: The `DataLoader` shuffles badly: turn off `shuffle`
- [x] uk: Переповнення у fp16: `GradScaler` або bf16 і clipping
  en: fp16 overflow: `GradScaler` or bf16, plus clipping
- [ ] uk: Забагато `num_workers` пошкоджують batch: лишити один
  en: Too many `num_workers` corrupt batches: keep only one
- [ ] uk: Модель забула `model.eval()`: викликати його перед кроком
  en: The model lacks `model.eval()`: call it before each step

why.uk: fp16 має вузький діапазон: великі значення переповнюються, а малі градієнти зникають. `GradScaler` масштабує loss і пропускає кроки з inf/NaN, bf16 має діапазон fp32; варто також перевірити learning rate і обмежити норму градієнтів.
why.en: fp16 has a narrow range: large values overflow and small gradients underflow. `GradScaler` scales the loss and skips steps with inf/NaN, bf16 has the fp32 range; also check the learning rate and clip the gradient norm.

#### 2

uk: GPU завантажений на 30%, і навчання повільне. Що перевірити першим?
en: The GPU sits at 30% utilisation and training is slow. What do you check first?

- [ ] uk: Чи не замала модель: додати шари, щоб повністю завантажити GPU
  en: Whether the model is too small: add more layers to fully load the GPU
- [ ] uk: Чи не варто перейти на `float64` для стабільності
  en: Whether to switch to `float64` for stability
- [ ] uk: Чи ввімкнено `CUDA_LAUNCH_BLOCKING=1` для пришвидшення
  en: Whether `CUDA_LAUNCH_BLOCKING=1` is set to speed things up
- [x] uk: Чи не гальмує завантаження даних: профілювати `DataLoader`
  en: Whether data loading is the bottleneck: profile the `DataLoader`

why.uk: Низьке завантаження GPU найчастіше означає, що він чекає на дані: важкий препроцесинг на льоту, мало `num_workers`, немає `pin_memory`. `float64` і `CUDA_LAUNCH_BLOCKING` лише сповільнюють, а більша модель не вирішує вузьке місце.
why.en: Low GPU utilisation most often means the GPU is waiting for data: heavy on-the-fly preprocessing, too few `num_workers`, no `pin_memory`. `float64` and `CUDA_LAUNCH_BLOCKING` only slow things down, and a bigger model does not fix the bottleneck.

#### 3

uk: Є 20 тис. рядків табличних даних з числовими й категоріальними ознаками. Команда хоче одразу глибоку MLP на PyTorch. Ваша оцінка?
en: There are 20k rows of tabular data with numeric and categorical features. The team wants to start with a deep MLP in PyTorch. Your assessment?

- [x] uk: Спершу baseline на gradient boosting, нейромережа — якщо його переможе
  en: First a gradient boosting baseline; a neural net only if it beats it
- [ ] uk: Нейромережа завжди виграє, якщо навчати достатньо епох
  en: A neural net always wins if trained for enough epochs
- [ ] uk: Варто, бо gradient boosting не працює з категоріальними ознаками
  en: Worth it, because gradient boosting cannot handle categorical features
- [ ] uk: Варто, бо моделі не з PyTorch важко розгортати в production
  en: Worth it, because non-PyTorch models are hard to deploy to production

why.uk: На табличних даних середнього розміру дерева з boosting зазвичай не поступаються нейромережам, швидше навчаються і простіші в підтримці. Сучасні бібліотеки boosting підтримують категоріальні ознаки, а розгортання sklearn/LightGBM-моделей — стандартна практика.
why.en: On medium-sized tabular data boosted trees usually match or beat neural nets, train faster and are simpler to maintain. Modern boosting libraries support categorical features, and deploying sklearn/LightGBM models is standard practice.

#### 4

uk: Ви завантажуєте `.pt` checkpoint з невідомого репозиторію. Який головний ризик і як його зменшити?
en: You are loading a `.pt` checkpoint from an unknown repository. What is the main risk, and how do you reduce it?

- [ ] uk: Інший dtype тихо зіпсує метрики: конвертувати все в fp32
  en: A different dtype will silently skew metrics: convert all to fp32
- [ ] uk: Файли понад 2 GB не завантажаться: ділити їх на частини
  en: Files over 2 GB will not load: split them into parts
- [x] uk: Pickle може виконати код: `weights_only=True` або safetensors
  en: Pickle can execute code: use `weights_only=True` or safetensors
- [ ] uk: Checkpoint з GPU зламає CPU: вантажити лише на тій самій GPU
  en: A GPU checkpoint breaks on CPU: load it only on the same GPU

why.uk: Формат `torch.save` базується на pickle, і довільний pickle може виконати код під час завантаження. Починаючи з PyTorch 2.6, `torch.load` за замовчуванням використовує `weights_only=True`; формат safetensors взагалі не містить коду. Перенесення між пристроями вирішує `map_location`.
why.en: The `torch.save` format is based on pickle, and an arbitrary pickle can execute code on load. Since PyTorch 2.6, `torch.load` defaults to `weights_only=True`; the safetensors format contains no code at all. Moving across devices is handled by `map_location`.

#### 5

uk: Модель із fp32-вагами та станом Adam не влазить у памʼять однієї GPU, а є 8 GPU. Що обрати, DDP чи FSDP, і чому?
en: A model with fp32 weights and Adam state does not fit in one GPU's memory, and you have 8 GPUs. DDP or FSDP, and why?

- [ ] uk: DDP, бо він ділить модель на 8 частин за шарами
  en: DDP, because it splits the model into 8 parts by layer
- [x] uk: FSDP, бо він шардує ваги, градієнти й стан optimizer
  en: FSDP, because it shards weights, gradients and optimizer state
- [ ] uk: DDP, бо він тримає стан optimizer лише на rank 0
  en: DDP, because it keeps optimizer state on rank 0 only
- [ ] uk: Будь-який, бо обидва однаково ділять памʼять між GPU
  en: Either, because both split memory across GPUs the same way

why.uk: DDP тримає повну копію моделі, градієнтів і стану optimizer на кожній GPU і синхронізує лише градієнти. FSDP шардує все це між ranks і збирає повні ваги шару лише на час його обчислення, ціною додаткового звʼязку.
why.en: DDP keeps a full copy of the model, gradients and optimizer state on every GPU and only syncs gradients. FSDP shards all of these across ranks and gathers a layer's full weights only while computing it, at the cost of extra communication.

#### 6

uk: CNN з BatchNorm навчають з gradient accumulation: micro-batch 4, ефективний batch 64. Якість гірша, ніж зі справжнім batch 64. Чому?
en: A CNN with BatchNorm is trained with gradient accumulation: micro-batch 4, effective batch 64. Quality is worse than with a real batch of 64. Why?

- [ ] uk: Accumulation рахує градієнт не так, як великий batch, навіть без BatchNorm
  en: Accumulation computes a different gradient than a big batch, even without BatchNorm
- [ ] uk: Optimizer робить у 16 разів більше кроків, тож learning rate завеликий
  en: The optimizer takes 16 times more steps, so the learning rate is too high
- [x] uk: BatchNorm рахує статистики по 4 прикладах, і вони дуже шумні
  en: BatchNorm computes statistics over 4 examples, and they are very noisy
- [ ] uk: Accumulation вимикає оновлення running mean у шарах BatchNorm
  en: Accumulation turns off the running mean updates in BatchNorm layers

why.uk: Accumulation відтворює градієнт великого batch лише для операцій, незалежних між прикладами, а BatchNorm нормалізує кожен micro-batch окремо. Допомагають GroupNorm/LayerNorm, більший micro-batch або `SyncBatchNorm` при кількох GPU.
why.en: Accumulation reproduces a big-batch gradient only for per-example operations, while BatchNorm normalizes each micro-batch separately. GroupNorm/LayerNorm, a larger micro-batch or `SyncBatchNorm` across GPUs help.

#### 7

uk: Навчання на DDP використовує `DistributedSampler(shuffle=True)`, але графік loss по batch має той самий візерунок у кожній епосі. Що пропустили?
en: DDP training uses `DistributedSampler(shuffle=True)`, but the per-batch loss plot shows the same pattern in every epoch. What was missed?

- [x] uk: `sampler.set_epoch(epoch)` на початку епохи
  en: Calling `sampler.set_epoch(epoch)` each epoch
- [ ] uk: Параметр `shuffle=True` ще й у самому `DataLoader`
  en: Also passing `shuffle=True` to the `DataLoader` itself
- [ ] uk: Різні `torch.manual_seed` на кожному rank на старті
  en: A different `torch.manual_seed` on every rank at start-up
- [ ] uk: `drop_last=True`, щоб усі ranks мали рівні batches
  en: `drop_last=True`, so every rank gets equal batches

why.uk: `DistributedSampler` перемішує з seed, що залежить від epoch; без `set_epoch` кожна епоха має той самий порядок. `shuffle=True` у `DataLoader` разом із sampler дає помилку, а `torch.manual_seed` на порядок sampler не впливає, бо той має власний генератор із seed `seed + epoch`.
why.en: `DistributedSampler` shuffles with a seed derived from the epoch; without `set_epoch` every epoch has the same order. `shuffle=True` on a `DataLoader` that has a sampler raises an error, and `torch.manual_seed` does not change the sampler's order, since it seeds its own generator with `seed + epoch`.

#### 8

uk: Текстову модель скомпілювали через `torch.compile(model, dynamic=False)`, а довжина послідовностей у batch змінюється на кожному кроці. Навчання повільніше, ніж без compile. Що найімовірніше і що робити?
en: A text model is compiled with `torch.compile(model, dynamic=False)`, and the sequence length in each batch changes every step. Training is slower than without compile. What is most likely, and what do you do?

- [ ] uk: Compile не підтримує текстові моделі: повернутися до eager mode
  en: Compile does not support text models: go back to eager mode
- [ ] uk: Kernels виконуються у fp64: явно ввімкнути autocast
  en: The kernels run in fp64: turn on autocast explicitly
- [ ] uk: Compile вимикає `pin_memory`: увімкнути його вручну
  en: Compile disables `pin_memory`: turn it back on by hand
- [x] uk: Кожна нова довжина — recompile: bucketing або dynamic shapes
  en: Each new length recompiles: bucket or use dynamic shapes

why.uk: З `dynamic=False` граф спеціалізується під кожен розмір, тож нова довжина запускає компіляцію заново, а після ліміту перекомпіляцій функція переходить в eager. Padding до кількох фіксованих довжин або dynamic shapes (типовий automatic dynamic чи `torch._dynamo.mark_dynamic`) обмежують компіляції; їх видно через `TORCH_LOGS="recompiles"`.
why.en: With `dynamic=False` the graph is specialized to every size, so each new length compiles again, and past the recompile limit the function falls back to eager. Padding to a few fixed lengths or dynamic shapes (the default automatic dynamic or `torch._dynamo.mark_dynamic`) limits compiles; `TORCH_LOGS="recompiles"` shows them.

#### 9

uk: Навчання з Adam і cosine scheduler відновили з checkpoint, де був лише `model.state_dict()`. Loss після відновлення стрибає вгору. Чому?
en: Training with Adam and a cosine scheduler was resumed from a checkpoint holding only `model.state_dict()`. After resuming, the loss jumps up. Why?

- [ ] uk: `state_dict` не зберігає ваги шарів BatchNorm, і їх ініціалізовано заново
  en: The `state_dict` does not save BatchNorm weights, so they were re-initialized
- [x] uk: Моменти Adam і крок scheduler обнулились, тож оновлення вже інші
  en: Adam's moments and the scheduler step were reset, so the updates differ
- [ ] uk: Ваги після `torch.load` завжди трохи відрізняються через округлення
  en: Weights after `torch.load` always differ slightly due to rounding
- [ ] uk: Відновлення завжди потребує кількох епох warmup, навіть із повним checkpoint
  en: Resuming always needs a few warmup epochs, even with a full checkpoint

why.uk: Adam тримає ковзні середні градієнтів, а scheduler — поточний крок; без них learning rate і масштаб оновлень починаються з нуля. Checkpoint для продовження містить `state_dict` моделі, optimizer, scheduler, `GradScaler` і номер епохи.
why.en: Adam keeps running averages of gradients and the scheduler keeps the current step; without them the learning rate and update scale restart from scratch. A resumable checkpoint holds the model, optimizer, scheduler and `GradScaler` state dicts plus the epoch.

#### 10

uk: Checkpoint зберегли через `torch.save(ddp_model.state_dict(), ...)`. Завантаження у звичайну модель для inference падає з «Unexpected key(s): module.fc.weight…». Що сталося?
en: A checkpoint was saved with `torch.save(ddp_model.state_dict(), ...)`. Loading it into a plain model for inference fails with "Unexpected key(s): module.fc.weight…". What happened?

- [ ] uk: Кожен rank зберіг свою частину ваг, і їх треба обʼєднати
  en: Each rank saved its own slice of the weights, and they must be merged
- [ ] uk: Ваги збережено у fp16, а модель для inference очікує fp32
  en: The weights were saved in fp16, while the inference model expects fp32
- [x] uk: DDP-обгортка додала префікс `module.`; зберігати `ddp_model.module`
  en: The DDP wrapper added a `module.` prefix; save `ddp_model.module`
- [ ] uk: Checkpoint з GPU не можна завантажити без `map_location="cuda"`
  en: A GPU checkpoint cannot be loaded without `map_location="cuda"`

why.uk: DDP тримає модель в атрибуті `module`, тож ключі `state_dict` обгортки починаються з `module.`. Зберігають `ddp_model.module.state_dict()` (зазвичай лише на rank 0) або прибирають префікс під час завантаження; DDP, на відміну від FSDP, ваги не шардує.
why.en: DDP holds the model in a `module` attribute, so the wrapper's `state_dict` keys start with `module.`. Save `ddp_model.module.state_dict()` (usually on rank 0 only) or strip the prefix when loading; unlike FSDP, DDP does not shard weights.

## Skill: classical-ml

uk: Класичний ML на табличних даних
en: Classical ML on tabular data
requires: ml-basics

### Description

uk: Препроцесинг ознак через `ColumnTransformer`, gradient boosting (`HistGradientBoosting`, XGBoost, LightGBM) з early stopping і стратегії cross-validation для згрупованих даних. Калібрування ймовірностей, target encoding без leakage та інтерпретація моделі через permutation importance.
en: Feature preprocessing with `ColumnTransformer`, gradient boosting (`HistGradientBoosting`, XGBoost, LightGBM) with early stopping, and cross-validation strategies for grouped data. Probability calibration, target encoding without leakage, and model interpretation with permutation importance.

### Sources

- [scikit-learn: Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html)
- [scikit-learn: Ensembles, gradient boosting](https://scikit-learn.org/stable/modules/ensemble.html)
- [scikit-learn: Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)
- [XGBoost: Introduction to boosted trees](https://xgboost.readthedocs.io/en/stable/tutorials/model.html)
- [scikit-learn: Probability calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [scikit-learn: Permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html)

### Tasks

- uk: На `fetch_openml("adult", version=2)` зібрати `ColumnTransformer` (числові: imputer + scaler; категоріальні: `OneHotEncoder(handle_unknown="ignore")`) у `Pipeline` з логістичною регресією і перевірити, що `predict` на рядку з `native-country="Atlantis"` повертає прогноз без помилки.
  en: On `fetch_openml("adult", version=2)` build a `ColumnTransformer` (numeric: imputer + scaler; categorical: `OneHotEncoder(handle_unknown="ignore")`) in a `Pipeline` with logistic regression, and check that `predict` on a row with `native-country="Atlantis"` returns without error.
- uk: На adult навчити `HistGradientBoostingClassifier` і LightGBM з early stopping на validation і записати таблицю ROC AUC на test і час навчання разом з логістичною регресією із задачі 1.
  en: On adult train `HistGradientBoostingClassifier` and LightGBM with early stopping on validation and record a table of test ROC AUC and training time alongside the logistic regression from Task 1.
- uk: Згенерувати скриптом 500 клієнтів × 20 рядків із сильним ефектом клієнта, порівняти AUC з `KFold` і `GroupKFold` за `customer_id` з AUC на holdout з нових клієнтів і записати три числа та одне речення, чому `KFold` завищує.
  en: Generate 500 customers × 20 rows with a strong per-customer effect, compare `KFold` and `GroupKFold` (by `customer_id`) AUC with the AUC on a holdout of new customers, and record the three numbers plus one sentence on why `KFold` is optimistic.
- uk: Додати до adult шумову колонку з 2000 випадкових категорій, закодувати її наївним target mean на всьому train і через `TargetEncoder` у pipeline і записати таблицю CV AUC / holdout AUC для обох.
  en: Add a noise column with 2,000 random categories to adult, encode it with a naive target mean over the whole train set and with `TargetEncoder` in the pipeline, and record a CV AUC / holdout AUC table for both.
- uk: Для LightGBM із задачі 2 побудувати `CalibrationDisplay` до і після `CalibratedClassifierCV(method="isotonic")` на test і записати Brier score обох.
  en: For the LightGBM from Task 2 plot `CalibrationDisplay` before and after `CalibratedClassifierCV(method="isotonic")` on test and record both Brier scores.
- uk: Додати до adult колонку `row_id`, навчити `RandomForestClassifier`, записати топ-10 за `feature_importances_` і за permutation importance на validation і одним реченням пояснити, чому `row_id` високо лише в першому.
  en: Add a `row_id` column to adult, train a `RandomForestClassifier`, record the top-10 by `feature_importances_` and by permutation importance on validation, and explain in one sentence why `row_id` ranks high only in the former.

### Project

uk: Модель скорингу відтоку на табличних даних з кількома рядками на клієнта і колонкою періоду: seeded-генератор `make_churn_frame` зі scaffold на 5000 клієнтів × 12 місячних періодів, плюс за бажанням публічна таблиця відтоку чи кредитного ризику з id клієнта і датою (вибір записано в README): (1) препроцесинг (числові, категоріальні, `TargetEncoder` для high-cardinality) і `HistGradientBoostingClassifier` з early stopping — один sklearn `Pipeline`, збережений як один joblib-файл; (2) README називає стратегію CV (`GroupKFold` за клієнтом на періодах 1–9) і дає таблицю схема (KFold, GroupKFold, відкладені періоди 10–12) | ROC AUC з реченням, чому KFold оптимістичний; (3) парний bootstrap (1000 ресемплів відкладеного періоду) дає ROC AUC моделі й логістичної регресії з 95% інтервалами та інтервал їхньої різниці; (4) ймовірності відкалібровані на пізнішому періоді, не використаному в навчанні, README показує Brier score до і після та calibration plot, а також таблицю топ-10 ознак за permutation importance на відкладених рядках (ID-подібний `account_number` близький до нуля).
en: A churn scoring model on tabular data with several rows per customer and a period column: the scaffold's seeded generator `make_churn_frame` at 5,000 customers × 12 monthly periods, plus optionally a public churn or credit-risk table with a customer id and a date (record the choice in the README): (1) preprocessing (numeric, categorical, `TargetEncoder` for high cardinality) and `HistGradientBoostingClassifier` with early stopping are one sklearn `Pipeline` saved as one joblib file; (2) the README names the CV strategy (`GroupKFold` by customer on periods 1-9) and gives a table scheme (KFold, GroupKFold, held-out periods 10-12) | ROC AUC with a sentence on why KFold is optimistic; (3) a paired bootstrap (1,000 resamples of the held-out period) gives the ROC AUC of the model and of logistic regression with 95% intervals and the interval of their difference; (4) probabilities are calibrated on a later period not used for training, the README shows the Brier score before and after and the calibration plot, and a top-10 permutation-importance table on held-out rows (the ID-like `account_number` near zero).

### Quiz: basic

#### 1

uk: Навіщо `OneHotEncoder(handle_unknown="ignore")` у production-pipeline?
en: Why use `OneHotEncoder(handle_unknown="ignore")` in a production pipeline?

- [ ] uk: Щоб пропускати рядки з пропущеними категоріями під час fit
  en: To skip rows with missing categories during fit
- [ ] uk: Щоб автоматично обʼєднувати рідкісні категорії в одну
  en: To merge rare categories into one automatically
- [ ] uk: Щоб кодувати категорії числами замість окремих колонок
  en: To encode categories as numbers instead of separate columns
- [x] uk: Щоб нова категорія на inference не викликала помилку
  en: So an unseen category at inference does not raise an error

why.uk: За замовчуванням невідома категорія на `transform` дає помилку. З `ignore` вона кодується нулями в усіх колонках цієї ознаки, і сервіс продовжує працювати; частоту таких випадків варто моніторити.
why.en: By default an unknown category at `transform` raises an error. With `ignore` it is encoded as zeros in all of that feature's columns and the service keeps working; how often this happens is worth monitoring.

#### 2

uk: У датасеті кожен клієнт має десятки транзакцій, а модель застосовуватимуть до нових клієнтів. Яку схему CV обрати?
en: In a dataset each customer has dozens of transactions, and the model will be used on new customers. Which CV scheme do you pick?

- [ ] uk: `StratifiedKFold` з `shuffle=True` за міткою класу
  en: `StratifiedKFold` with `shuffle=True` on the class label
- [x] uk: `GroupKFold` з групою за `customer_id`
  en: `GroupKFold` grouped by `customer_id`
- [ ] uk: `KFold` з більшою кількістю фолдів для стабільності
  en: `KFold` with more folds for stability
- [ ] uk: `LeaveOneOut`, бо він використовує найбільше даних
  en: `LeaveOneOut`, because it uses the most data

why.uk: Якщо транзакції одного клієнта є і в train, і в validation, модель «впізнає» клієнта, і оцінка завищена. Групове розбиття імітує роботу на нових клієнтах.
why.en: If one customer's transactions are in both train and validation, the model "recognises" the customer and the score is inflated. A grouped split mimics working on new customers.

#### 3

uk: Що робить early stopping у gradient boosting?
en: What does early stopping do in gradient boosting?

- [ ] uk: Зупиняє навчання, коли training loss досягає нуля
  en: Stops training when the training loss reaches zero
- [ ] uk: Обмежує глибину кожного нового дерева в ансамблі
  en: Limits the depth of each new tree in the ensemble
- [x] uk: Припиняє додавати дерева, коли validation не покращується
  en: Stops adding trees once validation stops improving
- [ ] uk: Автоматично зменшує learning rate після кожного дерева
  en: Automatically lowers the learning rate after each tree

why.uk: Boosting додає дерева послідовно, і після певного моменту вони лише підганяють шум. Early stopping стежить за метрикою на validation і зупиняється після N раундів без покращення.
why.en: Boosting adds trees one after another, and past some point they only fit noise. Early stopping watches a validation metric and stops after N rounds without improvement.

#### 4

uk: Ви зменшили `learning_rate` у gradient boosting у 10 разів. Що зазвичай треба змінити разом із цим?
en: You cut the `learning_rate` of gradient boosting tenfold. What usually has to change with it?

- [x] uk: Збільшити кількість дерев, щоб досягти тієї самої якості
  en: Raise the number of trees to reach the same quality
- [ ] uk: Зменшити кількість дерев, бо кожне тепер точніше
  en: Lower the number of trees, since each one is now more accurate
- [ ] uk: Зробити кожне дерево глибшим, інакше модель не навчиться
  en: Make every tree deeper, otherwise the model will not learn
- [ ] uk: Нічого: learning rate впливає лише на швидкість fit
  en: Nothing: the learning rate only affects fit speed

why.uk: Learning rate масштабує внесок кожного дерева, тож з меншим кроком потрібно більше дерев. Часто це дає трохи кращу узагальнювальну здатність ціною довшого навчання.
why.en: The learning rate scales each tree's contribution, so a smaller step needs more trees. It often generalises slightly better at the cost of longer training.

#### 5

uk: Яка відома слабкість вбудованої impurity-based feature importance у деревах?
en: What is a known weakness of the built-in impurity-based feature importance of trees?

- [ ] uk: Її не можна порахувати для моделей з категоріальними ознаками
  en: It cannot be computed for models with categorical features
- [ ] uk: Вона завжди дорівнює нулю для ознак з пропусками
  en: It is always zero for features with missing values
- [ ] uk: Вона потребує повторного навчання моделі для кожної ознаки
  en: It requires retraining the model for every feature
- [x] uk: Вона рахується на train і завищує ознаки з багатьма значеннями
  en: It is computed on train and inflates features with many values

why.uk: Impurity importance відображає, як ознака використовувалась при побудові дерев на train, і систематично завищує неперервні ознаки та ознаки з високою кардинальністю. Permutation importance на відкладених даних показує реальний вплив на якість.
why.en: Impurity importance reflects how a feature was used to build the trees on train and systematically inflates continuous and high-cardinality features. Permutation importance on held-out data shows the real effect on quality.

#### 6

uk: Що вимірює Brier score?
en: What does the Brier score measure?

- [ ] uk: Частку правильно передбачених класів при фіксованому порозі в 0,5
  en: The share of correctly predicted classes at a fixed 0.5 threshold
- [x] uk: Середній квадрат різниці між ймовірністю та фактичним результатом
  en: The mean squared difference between probability and actual outcome
- [ ] uk: Площу під precision-recall кривою, порахованою для позитивного класу
  en: The area under the precision-recall curve computed for the positive class
- [ ] uk: Логарифм відношення шансів між двома класами, усереднений за вибіркою
  en: The log of the odds ratio between the two classes, averaged over samples

why.uk: Brier score — це MSE для ймовірностей: менше значення означає кращі ймовірності. На нього впливають і розділювальна здатність, і калібрування, тому його часто наводять поруч із calibration curve.
why.en: The Brier score is MSE for probabilities: lower means better probabilities. Both discrimination and calibration affect it, which is why it is often reported next to a calibration curve.

#### 7

uk: Як `TimeSeriesSplit(n_splits=3)` без інших параметрів розбиває 12 місяців даних, упорядкованих за часом, з однаковою кількістю рядків щомісяця?
en: How does `TimeSeriesSplit(n_splits=3)` with no other parameters split 12 months of time-ordered data with the same number of rows each month?

- [ ] uk: Train — 3 місяці, що зсуваються вперед, test — наступні 3 місяці
  en: Train is a 3-month window sliding forward, test the next 3 months
- [x] uk: Train росте: місяці 1–3, 1–6, 1–9; test — наступні 3 місяці
  en: Train grows: months 1–3, 1–6, 1–9; test is the next 3 months
- [ ] uk: Test — кожен 3-місячний блок, train — усі інші місяці до і після
  en: Test is each 3-month block, train all other months before and after
- [ ] uk: Train — завжди перші 9 місяців, test — випадкові 3 місяці з них
  en: Train is always the first 9 months, test 3 random months of them

why.uk: Кожен фолд вчиться на всьому, що було раніше, і перевіряється на наступному блоці, тож train розширюється, а validation завжди йде після train, як у production. Ковзне вікно фіксованого розміру дає лише `max_train_size`, а train «до і після» — це звичайний `KFold`, що зазирає в майбутнє.
why.en: Each fold trains on everything earlier and is tested on the next block, so train expands and validation always comes after train, as in production. A fixed-size sliding window needs `max_train_size`, and train "before and after" is plain `KFold`, which peeks into the future.

#### 8

uk: Позитивний клас — 2% даних. Яке значення PR-AUC (average precision) дає випадковий класифікатор?
en: The positive class is 2% of the data. What PR-AUC (average precision) does a random classifier get?

- [x] uk: Приблизно 0,02, тобто частку позитивів
  en: About 0.02, the share of positives
- [ ] uk: Приблизно 0,5, як і ROC-AUC
  en: About 0.5, the same as ROC-AUC
- [ ] uk: Рівно 0, бо precision нульова
  en: Exactly 0, because precision is zero
- [ ] uk: Приблизно 0,98, тобто частку негативів
  en: About 0.98, the share of negatives

why.uk: Precision випадкової моделі на будь-якому порозі дорівнює частці позитивів, тому базовий рівень PR-AUC — 0,02, а ROC-AUC — 0,5. Через це PR-AUC краще показує якість на рідкісному класі.
why.en: A random model's precision at any threshold equals the positive rate, so the PR-AUC baseline is 0.02 while ROC-AUC's is 0.5. This is why PR-AUC shows quality on a rare class more clearly.

#### 9

uk: Що робить `class_weight="balanced"` у `LogisticRegression`?
en: What does `class_weight="balanced"` do in `LogisticRegression`?

- [ ] uk: Дублює приклади рідкісного класу, доки класи не зрівняються
  en: Duplicates rare-class examples until the classes are equal
- [ ] uk: Зсуває поріг рішення з 0,5 до частки рідкісного класу
  en: Moves the decision threshold from 0.5 to the rare-class share
- [x] uk: Зважує внесок кожного класу в loss обернено до його частоти
  en: Weights each class's loss share inversely to its frequency
- [ ] uk: Видаляє частину прикладів частого класу перед навчанням
  en: Drops part of the frequent-class examples before training

why.uk: Помилки на рідкісному класі отримують більшу вагу в loss, без зміни самих даних. Як і resampling, це зсуває ймовірності, тож для коректних ймовірностей потрібне калібрування.
why.en: Errors on the rare class get a larger weight in the loss without changing the data. Like resampling, this shifts the probabilities, so they need calibration if you use them as probabilities.

#### 10

uk: Ознаку `city` з 30 значеннями закодували через `OrdinalEncoder` (0…29) і подали в `LogisticRegression`. У чому проблема?
en: A `city` feature with 30 values is encoded with `OrdinalEncoder` (0…29) and fed to `LogisticRegression`. What is the problem?

- [x] uk: Модель вважає міста впорядкованими і вчить для них одну лінійну вагу
  en: The model treats cities as ordered and learns one linear weight for them
- [ ] uk: `LogisticRegression` не приймає цілих чисел, лише значення з плаваючою комою
  en: `LogisticRegression` does not accept integers, only floating-point values
- [ ] uk: Проблеми немає: для будь-якої моделі ordinal і one-hot рівноцінні
  en: There is no problem: ordinal and one-hot are equal for any model
- [ ] uk: 30 колонок замість однієї роблять модель надто повільною на inference
  en: 30 columns instead of one make the model too slow at inference

why.uk: Лінійна модель трактує код 29 як «більше» за 0, хоча порядок довільний. Для лінійних моделей беруть one-hot або target encoding; дерева з ordinal-кодуванням справляються краще, бо можуть розділяти значення кількома порогами.
why.en: A linear model treats code 29 as "more" than 0, although the order is arbitrary. Linear models need one-hot or target encoding; trees cope better with ordinal codes because they can split values with several thresholds.

#### 11

uk: Чому для gradient boosting на деревах зазвичай не потрібен `StandardScaler`?
en: Why does gradient boosting on trees usually not need a `StandardScaler`?

- [ ] uk: Бібліотеки boosting завжди масштабують ознаки всередині `fit`
  en: Boosting libraries always scale the features inside `fit`
- [ ] uk: Learning rate у boosting автоматично компенсує різні масштаби
  en: The boosting learning rate compensates for different scales on its own
- [x] uk: Розбиття — це пороги, тож монотонне перетворення їх не змінює
  en: Splits are thresholds, so a monotonic transform does not change them
- [ ] uk: Дерева перед пошуком розбиттів самі нормалізують кожну ознаку в [0, 1]
  en: Trees normalise every feature to [0, 1] before searching for splits

why.uk: Дерево питає «`x` < поріг?», і після масштабування той самий поділ дає просто інший поріг. Масштабування важливе для лінійних моделей, kNN і нейромереж.
why.en: A tree asks "`x` < threshold?", and after scaling the same split just has a different threshold. Scaling matters for linear models, kNN and neural networks.

#### 12

uk: Чим CatBoost вирізняється в роботі з категоріальними ознаками?
en: What sets CatBoost apart when handling categorical features?

- [ ] uk: Він вимагає заздалегідь закодувати всі категорії через one-hot
  en: It requires every category to be one-hot encoded in advance
- [x] uk: Він кодує їх ordered target statistics, щоб зменшити leakage
  en: It encodes them with ordered target statistics to reduce leakage
- [ ] uk: Він відкидає категоріальні ознаки з понад 10 унікальними значеннями
  en: It drops categorical features with more than 10 unique values
- [ ] uk: Він перетворює категорії на embeddings через вбудовану нейромережу
  en: It turns categories into embeddings with a built-in neural network

why.uk: CatBoost рахує статистики таргету для кожного рядка лише з рядків, що йдуть перед ним у випадковій перестановці, тож рядок не бачить власного таргету. Це вбудована альтернатива ручному out-of-fold target encoding.
why.en: CatBoost computes target statistics for each row only from rows before it in a random permutation, so a row never sees its own target. This is a built-in alternative to manual out-of-fold target encoding.

#### 13

uk: Що показує calibration curve (reliability diagram)?
en: What does a calibration curve (reliability diagram) show?

- [ ] uk: Як змінюються precision і recall при зсуві порогу від 0 до 1
  en: How precision and recall change as the threshold moves from 0 to 1
- [ ] uk: Як validation loss залежить від кількості дерев у моделі
  en: How validation loss depends on the number of trees in the model
- [ ] uk: Частку true positive проти частки false positive на всіх порогах
  en: The true positive rate against the false positive rate at all thresholds
- [x] uk: Частку позитивів у біні проти середньої передбаченої ймовірності
  en: Share of positives per bin against mean predicted probability

why.uk: Якщо серед прогнозів близько 0,7 позитивні справді 70%, точка лежить на діагоналі. Точки нижче діагоналі означають завищені ймовірності, вище — занижені; ROC-криву і PR-криву описують інші варіанти.
why.en: If 70% of predictions near 0.7 are truly positive, the point lies on the diagonal. Points below the diagonal mean the probabilities are too high, above mean too low; the other options describe ROC and PR curves.

#### 14

uk: Що дають SHAP values для одного прогнозу моделі?
en: What do SHAP values give for a single model prediction?

- [ ] uk: Ймовірність того, що кожна ознака справді причинно впливає на таргет
  en: The probability that each feature truly causes the target
- [ ] uk: Важливість ознак, усереднену по всьому train і однакову для всіх прогнозів
  en: Feature importance averaged over the train set, the same for every prediction
- [x] uk: Внесок кожної ознаки, і в сумі з базовим значенням вони дають прогноз
  en: Each feature's contribution, which adds up with a base value to the prediction
- [ ] uk: Межі довірчого інтервалу прогнозу, пораховані для кожної ознаки окремо
  en: Confidence interval bounds of the prediction, computed per feature

why.uk: SHAP розкладає конкретний прогноз (для boosting — часто в log-odds) на базове значення плюс адитивні внески ознак. Він пояснює модель, а не причинність у даних.
why.en: SHAP splits a specific prediction (for boosting, often in log-odds) into a base value plus additive feature contributions. It explains the model, not causality in the data.

#### 15

uk: Позитивний клас — 3%, датасет невеликий. Чому для CV краще `StratifiedKFold`, ніж звичайний `KFold`?
en: The positive class is 3% and the dataset is small. Why prefer `StratifiedKFold` over plain `KFold` for CV?

- [ ] uk: Він робить oversampling рідкісного класу в кожному фолді
  en: It oversamples the rare class inside every fold
- [x] uk: Він зберігає частку класів у кожному фолді, і оцінки стабільніші
  en: It keeps the class ratio in every fold, so the scores are steadier
- [ ] uk: Він гарантує, що рядки однієї групи не потраплять у різні фолди
  en: It guarantees that rows of one group never land in different folds
- [ ] uk: Він автоматично обирає оптимальний поріг для кожного фолду
  en: It picks the optimal threshold for every fold automatically

why.uk: При випадковому розбитті якийсь фолд може отримати майже жодного позитиву, і метрика на ньому стрибатиме. Стратифікація лише вирівнює частки, даних не змінює; групи розділяє `GroupKFold` (або `StratifiedGroupKFold`).
why.en: With a random split one fold may get almost no positives, and its metric will jump around. Stratification only balances the ratios without changing data; groups are handled by `GroupKFold` (or `StratifiedGroupKFold`).

### Quiz: advanced

#### 1

uk: Модель навчили на даних, вирівняних oversampling до 50/50, а її ймовірності множать на суми, щоб оцінити очікувані втрати в грошах. Що не так?
en: A model was trained on data oversampled to 50/50, and its probabilities are multiplied by amounts to estimate expected losses in money. What is wrong?

- [ ] uk: Нічого, oversampling лише покращує recall, а ймовірності лишаються коректними
  en: Nothing: oversampling only improves recall while probabilities stay correct
- [ ] uk: Потрібно просто підняти поріг до 0,9, і втрати стануть точними
  en: Simply raise the threshold to 0.9, and the losses become accurate
- [x] uk: Ймовірності завищені відносно реальної частки класу; треба калібрувати
  en: Probabilities are inflated relative to the real class rate; calibrate them
- [ ] uk: Ймовірності занижені, тому їх треба помножити на коефіцієнт oversampling
  en: Probabilities are deflated, so multiply them by the oversampling factor

why.uk: Модель вчилась на штучному співвідношенні класів, тому її ймовірності систематично завищені для рідкісного класу. Для грошових розрахунків їх калібрують на validation з реальним розподілом (або обходяться без resampling).
why.en: The model learned on an artificial class ratio, so its probabilities are systematically inflated for the rare class. For money calculations, calibrate them on validation with the real distribution (or avoid resampling).

#### 2

uk: Середній таргет по `merchant_id` порахували на всьому train і додали як ознаку. CV-оцінка чудова, а на новому місяці — набагато гірша. Чому?
en: The target mean per `merchant_id` was computed on the whole train set and added as a feature. The CV score is great, but much worse on a new month. Why?

- [ ] uk: `merchant_id` має забагато значень для gradient boosting
  en: `merchant_id` has too many values for gradient boosting
- [ ] uk: Новий місяць містить більше шуму, ніж train, і з цим нічого не зробиш
  en: The new month is noisier than train, and nothing can be done about it
- [ ] uk: Потрібно було спершу масштабувати ознаку через `StandardScaler`
  en: The feature should have been scaled with `StandardScaler` first
- [x] uk: Leakage: кодування бачило таргет фолдів, на яких рахувалась оцінка
  en: Leakage: the encoding saw the target of the folds being scored

why.uk: Кожен рядок validation-фолду вже «вбудував» власний таргет в ознаку, тож CV завищена. Кодування треба вчити out-of-fold усередині pipeline: `TargetEncoder` у scikit-learn робить cross fitting у `fit_transform`.
why.en: Every row of the validation fold has already baked its own target into the feature, so CV is inflated. The encoding must be learned out-of-fold inside the pipeline: scikit-learn's `TargetEncoder` does cross fitting in `fit_transform`.

#### 3

uk: На test set із 2 тис. рядків boosting має ROC-AUC 0,86, а логістична регресія — 0,85. Як ухвалити рішення?
en: On a 2k-row test set, boosting has a ROC-AUC of 0.86 and logistic regression 0.85. How do you decide?

- [x] uk: Оцінити шум через bootstrap або повторну CV і зважити складність
  en: Estimate the noise with bootstrap or repeated CV and weigh complexity
- [ ] uk: Обрати boosting, бо будь-яка вища метрика означає кращу модель
  en: Pick boosting, since any higher metric means a better model
- [ ] uk: Обрати модель з вищою метрикою на train, бо там більше даних
  en: Pick the model with the higher train metric, since train is larger
- [ ] uk: Повторювати порівняння на test set, поки різниця не стабілізується
  en: Repeat the comparison on the test set until the difference settles

why.uk: На 2 тис. рядках різниця 0,01 легко може бути шумом. Інтервали з bootstrap чи повторної CV показують, чи вона значуща; якщо ні, простіша модель часто краща через latency, інтерпретованість і підтримку.
why.en: On 2k rows a 0.01 difference can easily be noise. Intervals from bootstrap or repeated CV show whether it is meaningful; if not, the simpler model is often better for latency, interpretability and maintenance.

#### 4

uk: Дві сильно корельовані ознаки мають низьку permutation importance, хоча кожна окремо явно корисна. Як це пояснити?
en: Two strongly correlated features both show low permutation importance, although each is clearly useful on its own. How do you explain it?

- [ ] uk: Permutation importance працює лише для лінійних моделей
  en: Permutation importance only works for linear models
- [x] uk: Коли переставляють одну, модель бере ту саму інформацію з іншої
  en: When one is permuted, the model gets the same signal from the other
- [ ] uk: Корельовані ознаки модель ігнорує, тож обидві можна сміливо видалити
  en: The model ignores correlated features, so both of them can safely be dropped
- [ ] uk: Важливість занижена, бо її рахували на validation, а не на train
  en: Importance is low because it was computed on validation rather than train

why.uk: Перестановка однієї ознаки майже не шкодить, поки корельована пара лишається. Такі ознаки групують і переставляють разом або прибирають одну й дивляться, як змінюється якість.
why.en: Permuting one feature barely hurts while its correlated partner stays intact. Group such features and permute them together, or drop one and see how quality changes.

#### 5

uk: LightGBM на 5 тис. рядків сильно перенавчається, хоча `max_depth` уже обмежено. Що найімовірніше варто підкрутити?
en: LightGBM on 5k rows overfits badly even though `max_depth` is already limited. What should you most likely tune?

- [ ] uk: Збільшити `learning_rate`, щоб модель зупинилась раніше
  en: Raise `learning_rate` so the model stops earlier
- [ ] uk: Перейти на one-hot для всіх ознак, щоб дерева були простіші
  en: Switch every feature to one-hot so the trees are simpler
- [x] uk: Зменшити `num_leaves` і збільшити `min_child_samples`
  en: Lower `num_leaves` and raise `min_child_samples`
- [ ] uk: Вимкнути early stopping, бо він заважає регуляризації
  en: Turn off early stopping, because it fights regularization

why.uk: LightGBM росте leaf-wise: розщеплює лист з найбільшим виграшем, тож складність дерева насамперед задає `num_leaves`, а не глибина. На малих даних допомагають менше листів, більший мінімум прикладів у листі, subsampling і регуляризація.
why.en: LightGBM grows leaf-wise: it splits the leaf with the largest gain, so tree complexity is set mainly by `num_leaves`, not depth. On small data, fewer leaves, a larger minimum per leaf, subsampling and regularization help.

#### 6

uk: Для калібрування є лише 400 відкладених рядків. Який метод `CalibratedClassifierCV` обрати і чому?
en: Only 400 held-out rows are available for calibration. Which `CalibratedClassifierCV` method should you choose, and why?

- [x] uk: `sigmoid`: мало параметрів, а `isotonic` на малих даних перенавчиться
  en: `sigmoid`: few parameters, while `isotonic` overfits on small data
- [ ] uk: `isotonic`: він точніший, а розмір вибірки для нього неважливий
  en: `isotonic`: it is more accurate, and sample size does not matter for it
- [ ] uk: Жодного: калібрування можливе лише на всьому train set
  en: Neither: calibration is only possible on the whole train set
- [ ] uk: `sigmoid`, бо `isotonic` працює лише з логістичною регресією
  en: `sigmoid`, because `isotonic` works only with logistic regression

why.uk: Sigmoid (Platt scaling) має два параметри і стабільний на малих вибірках, хоча припускає сигмоїдну форму спотворення. Isotonic гнучкіший, але на кількох сотнях точок легко підганяє шум; документація scikit-learn радить його, коли даних більше.
why.en: Sigmoid (Platt scaling) has two parameters and is stable on small samples, though it assumes a sigmoid-shaped distortion. Isotonic is more flexible but fits noise on a few hundred points; the scikit-learn docs recommend it when more data is available.

#### 7

uk: Таргет — «чи піде клієнт протягом наступних 30 днів». Ви валідуєте через `TimeSeriesSplit` без додаткових параметрів, і оцінка завищена. Чому?
en: The target is "will the customer churn within the next 30 days". You validate with a default `TimeSeriesSplit`, and the score is inflated. Why?

- [ ] uk: `TimeSeriesSplit` перемішує рядки всередині кожного фолду
  en: `TimeSeriesSplit` shuffles the rows inside every fold
- [ ] uk: Фолди мають різний розмір, і середнє зміщене до більших
  en: The folds differ in size, and the mean is biased towards larger ones
- [ ] uk: Для churn потрібен `GroupKFold`, а часовий порядок неважливий
  en: Churn needs `GroupKFold`, and time order does not matter
- [x] uk: Мітки кінця train зазирають у validation; потрібен `gap`
  en: Labels at the end of train peek into validation; add a `gap`

why.uk: Мітка рядка з останнього дня train залежить від подій у наступних 30 днях, які вже належать validation. `gap` не менший за горизонт мітки (у рядках цього періоду) прибирає перекриття.
why.en: The label of a row from the last train day depends on events in the next 30 days, which already belong to validation. A `gap` at least as long as the label horizon (in rows of that period) removes the overlap.

#### 8

uk: SHAP показує, що висока `discount_rate` сильно знижує ризик відтоку. Продакт пропонує всім підняти знижки. Що відповісти?
en: SHAP shows that a high `discount_rate` strongly lowers churn risk. The product manager wants to raise discounts for everyone. What do you answer?

- [ ] uk: SHAP враховує всі ознаки, тож висновок можна сміливо брати як причинний
  en: SHAP accounts for every feature, so the conclusion can be taken as causal
- [x] uk: SHAP пояснює модель, а не причинність: потрібен експеримент
  en: SHAP explains the model, not causality: an experiment is needed
- [ ] uk: Варто, якщо permutation importance для цієї ознаки теж висока
  en: Go ahead if the permutation importance of this feature is also high
- [ ] uk: Не варто, бо SHAP для boosting завжди перебільшує внесок ознак
  en: Do not, because SHAP for boosting always overstates feature effects

why.uk: Знижки могли отримувати саме лояльні клієнти, і модель лише використовує цей звʼязок. Вплив втручання перевіряють A/B-тестом або методами causal inference, а не поясненням моделі.
why.en: Discounts may have gone mostly to loyal customers, and the model just uses that association. The effect of an intervention is checked with an A/B test or causal inference methods, not with a model explanation.

#### 9

uk: XGBoost з early stopping у 5-fold CV зупинявся в середньому на ~400 деревах. Тепер треба перенавчити модель на всьому train, де validation вже немає. Як обрати кількість дерев?
en: XGBoost with early stopping in 5-fold CV stopped at ~400 trees on average. Now you retrain on the whole train set, where no validation is left. How do you choose the number of trees?

- [ ] uk: Лишити early stopping і зупинятись за training loss
  en: Keep early stopping and stop on the training loss
- [ ] uk: Взяти максимум, наприклад 5000, бо даних тепер більше
  en: Take the maximum, say 5000, because there is more data now
- [x] uk: Взяти ~400 із CV, можливо трохи більше на додаткові дані
  en: Take the ~400 from CV, maybe slightly more for the extra data
- [ ] uk: Відкласти частину test set і робити early stopping саме на ній
  en: Set aside part of the test set and early-stop on that part

why.uk: Кількість ітерацій — це гіперпараметр, і CV вже її оцінила; на трохи більшому наборі її часто злегка збільшують. Training loss падає завжди, а early stopping на test перетворює його на validation і робить фінальну оцінку оптимістичною.
why.en: The number of iterations is a hyperparameter that CV has already estimated; on a slightly larger set it is often raised a little. Training loss always falls, and early stopping on the test set turns it into validation and makes the final estimate optimistic.

#### 10

uk: Регулятор вимагає, щоб у кредитній моделі ризик ніколи не знижувався зі зростанням кількості прострочок. Модель — gradient boosting. Як це забезпечити?
en: A regulator requires that a credit model's risk never decreases as the number of late payments grows. The model is gradient boosting. How do you guarantee that?

- [ ] uk: Неможливо: така вимога реалізовна лише в логістичній регресії
  en: Impossible: such a requirement works only in logistic regression
- [ ] uk: Перевірити залежність на SHAP-графіках і задокументувати її
  en: Check the dependence on SHAP plots and document it
- [ ] uk: Прибрати цю ознаку, щоб модель не могла порушити вимогу
  en: Drop this feature so the model cannot break the requirement
- [x] uk: Задати monotonic constraint для ознаки в бібліотеці boosting
  en: Set a monotonic constraint on the feature in the boosting library

why.uk: XGBoost, LightGBM і `HistGradientBoosting` (`monotonic_cst`) підтримують монотонні обмеження, і модель гарантовано їх дотримується. SHAP-графіки лише показують поведінку на наявних даних і нічого не гарантують.
why.en: XGBoost, LightGBM and `HistGradientBoosting` (`monotonic_cst`) support monotonic constraints, and the model is guaranteed to follow them. SHAP plots only show behaviour on the data at hand and guarantee nothing.

## Skill: experiment-tracking

uk: Experiment tracking і model registry
en: Experiment tracking and model registry
requires: classical-ml

### Description

uk: Логування параметрів, метрик, артефактів і версії коду кожного запуску в MLflow, порівняння запусків і hyperparameter search з Optuna. Версіонування даних через DVC, Model Registry з версіями та aliases і model signature для контролю схеми входу. Weights & Biases як hosted-альтернатива з сильною візуалізацією і sweeps, поширена у fine-tuning.
en: Logging parameters, metrics, artifacts and the code version of every run in MLflow, comparing runs and hyperparameter search with Optuna. Data versioning with DVC, a Model Registry with versions and aliases, and a model signature to enforce the input schema. Weights & Biases as a hosted alternative with strong visualisation and sweeps, common in fine-tuning.

### Sources

- [MLflow: Tracking](https://mlflow.org/docs/latest/ml/tracking/)
- [MLflow: Automatic logging](https://mlflow.org/docs/latest/ml/tracking/autolog/)
- [MLflow: Model Registry](https://mlflow.org/docs/latest/ml/model-registry/)
- [DVC: Versioning data and models](https://doc.dvc.org/example-scenarios/versioning-data-and-models/tutorial)
- [Optuna: Tutorial](https://optuna.readthedocs.io/en/stable/tutorial/index.html)
- [Weights & Biases docs](https://docs.wandb.ai/)

### Tasks

- uk: Підняти в docker compose MLflow server з PostgreSQL (backend store) і MinIO (artifact store) і залогувати навчання LightGBM з classical-ml: параметри, AUC по ітераціях і PNG calibration plot; перевірити все в UI.
  en: Run an MLflow server in docker compose with PostgreSQL (backend store) and MinIO (artifact store) and log the LightGBM training from classical-ml: params, AUC per iteration and a calibration-plot PNG; check it all in the UI.
- uk: Залогувати ту саму sklearn-модель через `mlflow.autolog()` і вручну, записати список того, що autolog додав понад ручне логування, і додати теги `git_commit` та `data_sha256` (sha256 файлу даних).
  en: Log the same sklearn model via `mlflow.autolog()` and manually, write down what autolog added beyond manual logging, and add the `git_commit` and `data_sha256` (sha256 of the data file) tags.
- uk: Запустити Optuna study на 50 trials з `MedianPruner`, логувати кожен trial як nested run і відтворити найкращий trial із залогованих параметрів.
  en: Run an Optuna study of 50 trials with a `MedianPruner`, log each trial as a nested run and reproduce the best trial from its logged parameters.
- uk: Версіонувати датасет через DVC (`dvc add`, remote), змінити дані і показати, що `git checkout` разом із `dvc checkout` повертає точну стару версію.
  en: Version a dataset with DVC (`dvc add`, a remote), change the data and show that `git checkout` plus `dvc checkout` restores the exact old version.
- uk: Зареєструвати модель із signature та input example, призначити alias `champion` і завантажити її в окремому скрипті через `models:/<name>@champion`.
  en: Register a model with a signature and an input example, assign the `champion` alias and load it in a separate script via `models:/<name>@champion`.
- uk: Написати скрипт на `MlflowClient`, який порівнює метрики кандидата з поточним `champion` і переносить alias лише при перевазі понад заданий поріг.
  en: Write an `MlflowClient` script that compares a candidate's metrics with the current `champion` and moves the alias only if it wins by more than a set margin.
- uk: Створити безкоштовний акаунт W&B, залогувати той самий експеримент паралельно в MLflow і W&B, запустити W&B sweep на 20 runs і заповнити таблицю MLflow vs W&B: аналіз sweep, self-hosting, ціна для команди з 5 осіб.
  en: Create a free W&B account, log the same experiment to both MLflow and W&B, run a W&B sweep of 20 runs, and fill in an MLflow vs W&B table: sweep analysis, self-hosting, price for a 5-person team.

### Project

uk: Платформа експериментів для моделі відтоку з проєкту classical-ml (або seeded-датасету зі scaffold): (1) кожен запуск логує в MLflow усі параметри конфігу, метрики по стадіях і фінальні (accuracy, ROC AUC), а тегами — git commit і прапорець dirty, версію даних (md5 з `.dvc`-файлу DVC або sha256 файлу без DVC) і середовище (версії Python і ключових пакетів); (2) будь-яку зареєстровану версію моделі можна перенавчити з її залогованих параметрів і версії даних, а звіт відтворення показує відхилення кожної метрики, і всі вони в межах 0,001; (3) Optuna-пошук на 30+ trials з `MedianPruner`, кожен trial — вкладений run, графік parallel coordinates або contour з MLflow UI експортовано в README, а найкращий trial перенавчено з залогованих параметрів; (4) сервінг завантажує модель лише за `models:/<name>@champion`, скрипт promotion переносить alias, лише коли кандидат кращий за champion на заданий margin, і перемикання alias змінює модель, яку віддає сервер, без рестарту чи деплою. Усе працює локально (MLflow на SQLite або в docker compose), без платних сервісів.
en: An experiment platform for the churn model from the classical-ml project (or the scaffold's seeded dataset): (1) every run logs to MLflow all config parameters, per-stage and final metrics (accuracy, ROC AUC), and as tags the git commit and dirty flag, the data version (the md5 from the DVC `.dvc` file, or the file's sha256 without DVC) and the environment (Python and core package versions); (2) any registered model version can be retrained from its logged parameters and data version, and the reproduction report shows each metric's deviation, all within 0.001; (3) an Optuna search of 30+ trials with `MedianPruner`, each trial a nested run, with the parallel-coordinates or contour chart from the MLflow UI exported into the README and the best trial retrained from its logged parameters; (4) serving loads the model only by `models:/<name>@champion`, a promotion script moves the alias only when the candidate beats the champion by a set margin, and switching the alias changes the served model without a restart or a deploy. Everything runs locally (MLflow on SQLite or in docker compose), no paid services.

### Quiz: basic

#### 1

uk: Яка різниця між param і metric у MLflow?
en: What is the difference between a param and a metric in MLflow?

- [ ] uk: Param — це число, metric — рядок, і жодних інших відмінностей немає
  en: A param is a number and a metric a string; nothing else differs
- [ ] uk: Param логується автоматично, metric — лише вручну
  en: A param is logged automatically, a metric only by hand
- [ ] uk: Metric зберігається в artifact store, param — у git
  en: A metric is stored in the artifact store, a param in git
- [x] uk: Param — вхідне налаштування запуску, metric — значення по кроках
  en: A param is a run's input setting, a metric a value over steps

why.uk: Params описують конфігурацію запуску й логуються один раз. Metrics — числові результати, які можна логувати багато разів з `step` (наприклад, loss по епохах) і порівнювати між запусками.
why.en: Params describe a run's configuration and are logged once. Metrics are numeric results that can be logged many times with a `step` (for example, loss per epoch) and compared across runs.

#### 2

uk: Навіщо логувати git commit і версію даних у кожному запуску?
en: Why log the git commit and the data version in every run?

- [x] uk: Щоб відтворити результат і знати, що саме його дало
  en: To reproduce the result and know exactly what produced it
- [ ] uk: Бо без них MLflow не дозволить зареєструвати модель
  en: Because MLflow will not register a model without them
- [ ] uk: Щоб MLflow автоматично відкотив код до цього commit
  en: So MLflow can roll the code back to that commit automatically
- [ ] uk: Щоб зменшити розмір артефактів у сховищі
  en: To reduce the size of artifacts in storage

why.uk: Метрика без коду й даних, що її дали, марна: її неможливо повторити або пояснити регресію. Commit і хеш даних звʼязують результат з точним станом проєкту.
why.en: A metric without the code and data that produced it is useless: you cannot repeat it or explain a regression. The commit and data hash tie the result to an exact project state.

#### 3

uk: Що DVC зберігає в git для датасету, доданого через `dvc add`?
en: What does DVC store in git for a dataset added with `dvc add`?

- [ ] uk: Стиснуту копію даних, щоб git міг показувати построковий diff
  en: A compressed copy of the data so git can show line-level diffs
- [ ] uk: Нічого: DVC повністю замінює git для таких файлів
  en: Nothing: DVC fully replaces git for such files
- [x] uk: Невеликий `.dvc`-файл з хешем, а дані — у кеші та remote
  en: A small `.dvc` file with the hash; data goes to the cache and a remote
- [ ] uk: Дані через Git LFS, який DVC автоматично налаштовує для репозиторію
  en: The data via Git LFS, which DVC configures for the repo automatically

why.uk: Git версіонує лише метафайл з хешем вмісту. Дані лежать у кеші DVC та remote-сховищі (S3, GCS тощо), і `dvc checkout` відновлює версію, що відповідає поточному commit.
why.en: Git versions only the metafile with the content hash. The data sits in the DVC cache and a remote store (S3, GCS and so on), and `dvc checkout` restores the version matching the current commit.

#### 4

uk: Що таке alias на кшталт `@champion` у MLflow Model Registry?
en: What is an alias such as `@champion` in the MLflow Model Registry?

- [ ] uk: Незмінна копія моделі, яку взагалі не можна видалити
  en: An immutable copy of a model that can never be deleted
- [x] uk: Змінне імʼя, що вказує на конкретну версію моделі
  en: A mutable name that points to a specific model version
- [ ] uk: Тег запуску з найкращою метрикою в експерименті
  en: A tag on the run with the best metric in the experiment
- [ ] uk: Окремий serving endpoint, який MLflow розгортає для моделі
  en: A separate serving endpoint that MLflow deploys for the model

why.uk: Alias — це вказівник на версію, який можна перенести на іншу. Сервінг завантажує `models:/<name>@champion`, тож просування або відкат — це зміна alias, а не коду.
why.en: An alias is a pointer to a version that can be moved to another one. Serving loads `models:/<name>@champion`, so promotion or rollback is an alias change, not a code change.

#### 5

uk: Що робить pruner в Optuna, наприклад `MedianPruner`?
en: What does a pruner in Optuna, such as `MedianPruner`, do?

- [ ] uk: Видаляє з простору пошуку параметри з низькою важливістю під час роботи
  en: Removes low-importance parameters from the search space as it goes
- [ ] uk: Обрізає дерева моделі, щоб зменшити overfitting
  en: Prunes the model's trees to reduce overfitting
- [ ] uk: Видаляє з бази найгірші завершені trials, щоб заощадити місце
  en: Deletes the worst finished trials from the database to save space
- [x] uk: Достроково зупиняє trials з гіршими проміжними значеннями
  en: Stops trials early when their intermediate values are worse

why.uk: Trial звітує проміжні значення через `trial.report`, і pruner порівнює їх з іншими trials на тому ж кроці. Безперспективні запуски зупиняються, що економить обчислення.
why.en: A trial reports intermediate values with `trial.report`, and the pruner compares them with other trials at the same step. Unpromising runs are stopped, which saves compute.

#### 6

uk: Куди в MLflow логувати зображення confusion matrix і файл з помилками моделі?
en: Where in MLflow do you log a confusion-matrix image and a file of model errors?

- [ ] uk: У params, щоб вони показувались у таблиці запусків
  en: In params, so they show up in the runs table
- [ ] uk: У metrics, закодувавши їх як послідовність чисел
  en: In metrics, encoded as a sequence of numbers
- [x] uk: В artifacts запуску
  en: In the run's artifacts
- [ ] uk: У description експерименту як base64
  en: In the experiment description as base64

why.uk: Artifacts — це файли запуску (графіки, звіти, моделі), що зберігаються в artifact store. Params і metrics призначені для коротких значень і чисел.
why.en: Artifacts are a run's files (plots, reports, models) kept in the artifact store. Params and metrics are meant for short values and numbers.

#### 7

uk: Як у MLflow повʼязані experiment і run?
en: How are an experiment and a run related in MLflow?

- [x] uk: Experiment групує runs однієї задачі, run — один запуск коду
  en: An experiment groups runs for one task; a run is one code execution
- [ ] uk: Run групує кілька experiments з різними гіперпараметрами й даними
  en: A run groups several experiments with different hyperparameters and data
- [ ] uk: Experiment — це зареєстрована модель, а run — її версія
  en: An experiment is a registered model, and a run is its version
- [ ] uk: Це синоніми: MLflow використовує обидва терміни однаково
  en: They are synonyms: MLflow uses both terms the same way

why.uk: Run зберігає params, metrics, tags і artifacts одного запуску, а experiment обʼєднує runs, які порівнюють між собою. Версії моделей живуть окремо, у Model Registry.
why.en: A run stores the params, metrics, tags and artifacts of one execution, and an experiment groups runs you compare with each other. Model versions live separately, in the Model Registry.

#### 8

uk: Що робить `mlflow.autolog()` перед `model.fit(...)` у scikit-learn?
en: What does `mlflow.autolog()` do before `model.fit(...)` in scikit-learn?

- [ ] uk: Підбирає гіперпараметри моделі й логує лише найкращий варіант
  en: Tunes the model's hyperparameters and logs only the best variant
- [ ] uk: Логує лише системні метрики на кшталт CPU і памʼяті
  en: Logs only system metrics such as CPU and memory
- [ ] uk: Автоматично реєструє модель у Registry з alias `champion`
  en: Registers the model in the Registry with the `champion` alias
- [x] uk: Логує params, training-метрики й модель без ручних викликів
  en: Logs params, training metrics and the model without manual calls

why.uk: Autolog перехоплює виклики підтримуваних бібліотек і сам логує параметри estimator, метрики на train і модель як артефакт. Реєстрацію в Registry й aliases робите ви.
why.en: Autolog hooks into supported libraries and logs the estimator params, training metrics and the model as an artifact. Registering in the Registry and setting aliases is up to you.

#### 9

uk: Навіщо під час hyperparameter search логувати кожен trial як nested run?
en: Why log each trial as a nested run during a hyperparameter search?

- [ ] uk: Бо MLflow не дозволяє більше одного run в experiment без вкладення
  en: Because MLflow allows only one run per experiment without nesting
- [x] uk: Щоб trials однієї пошукової сесії були згруповані під батьківським run
  en: So the trials of one search session are grouped under a parent run
- [ ] uk: Щоб nested runs ділили метрики батьківського run без копіювання
  en: So nested runs share the parent run's metrics without copying them
- [ ] uk: Щоб MLflow сам зупиняв гірші trials, як це робить pruner
  en: So MLflow stops worse trials itself, the way a pruner does

why.uk: `mlflow.start_run(nested=True)` усередині батьківського run створює дочірні runs, і в UI пошук видно як одне ціле, а не сотні розкиданих runs. Зупиняти trials — робота pruner в Optuna.
why.en: `mlflow.start_run(nested=True)` inside a parent run creates child runs, so the UI shows the search as one unit instead of hundreds of scattered runs. Stopping trials is the Optuna pruner's job.

#### 10

uk: Як працює W&B sweep?
en: How does a W&B sweep work?

- [ ] uk: Він перезапускає один run з тими самими параметрами для оцінки шуму
  en: It reruns one run with the same params to measure noise
- [ ] uk: Він обʼєднує кілька projects в один дашборд для порівняння
  en: It merges several projects into one dashboard for comparison
- [ ] uk: Він видаляє runs із гіршими метриками, щоб звільнити storage
  en: It deletes runs with worse metrics to free up storage
- [x] uk: Контролер роздає agents конфіги: grid, random чи bayes
  en: A controller hands agents configs via grid, random or bayes

why.uk: Sweep описують конфігом з простором параметрів, методом пошуку й метрикою; `wandb agent` бере чергову конфігурацію і запускає навчання. Agents можна запускати на кількох машинах паралельно.
why.en: A sweep is defined by a config with the parameter space, a search method and a metric; `wandb agent` takes the next config and runs training. Agents can run on several machines in parallel.

#### 11

uk: Ви вдруге викликали `mlflow.register_model(...)` з тим самим імʼям `churn-model`. Що станеться?
en: You call `mlflow.register_model(...)` a second time with the same name `churn-model`. What happens?

- [ ] uk: Стара версія перезапишеться новою моделлю
  en: The old version is overwritten by the new model
- [ ] uk: MLflow поверне помилку, бо імʼя вже зайняте
  en: MLflow returns an error because the name is taken
- [x] uk: Зʼявиться нова версія 2 тієї самої моделі
  en: A new version 2 of the same model is created
- [ ] uk: Створиться окрема модель `churn-model-2`
  en: A separate model `churn-model-2` is created

why.uk: Registered model — це іменований контейнер, і кожна реєстрація додає наступну версію з посиланням на свій run. Попередні версії лишаються, тож до них можна повернутися.
why.en: A registered model is a named container, and each registration adds the next version linked to its run. Earlier versions stay, so you can go back to them.

#### 12

uk: У Registry є версія моделі, яка погано поводиться в production. Як знайти, на яких даних і з якими параметрами її навчили?
en: A model version in the Registry misbehaves in production. How do you find what data and params it was trained with?

- [ ] uk: Перенавчити модель з поточного коду і порівняти результат
  en: Retrain the model from current code and compare the result
- [x] uk: Відкрити run за `run_id` версії і його params
  en: Open the run behind the version's `run_id` and its params
- [ ] uk: Прочитати params з файлу моделі, бо Registry їх дублює
  en: Read the params from the model file, as the Registry copies them
- [ ] uk: Знайти найновіший run в experiment — він і дав цю модель
  en: Find the newest run in the experiment — it produced this model

why.uk: Версія моделі посилається на run, що її створив, а run зберігає params, metrics, git commit і версію даних, якщо їх залогували. Цей ланцюжок і є lineage; найновіший run може бути зовсім іншим.
why.en: A model version points to the run that created it, and the run holds params, metrics, git commit and data version if they were logged. That chain is the lineage; the newest run may be a different one entirely.

#### 13

uk: Скрипт навчання на PyTorch викликає лише `random.seed(42)`, але результати між запусками різняться. Чому?
en: A PyTorch training script calls only `random.seed(42)`, yet results differ between runs. Why?

- [ ] uk: `random.seed` діє лише в першій епосі, далі його треба викликати знову
  en: `random.seed` works only for the first epoch and must be repeated
- [ ] uk: `random.seed` треба викликати після `import torch`, інакше той його скине
  en: `random.seed` must follow `import torch`, or torch resets it
- [x] uk: NumPy і PyTorch мають власні генератори, і їх треба фіксувати окремо
  en: NumPy and PyTorch have their own generators that need seeding too
- [ ] uk: Seed не впливає на ML: випадковість іде лише від GPU
  en: Seeds do not affect ML: randomness comes only from the GPU

why.uk: Модуль `random`, NumPy і PyTorch мають незалежні генератори, тож фіксують `random.seed`, `np.random.seed` і `torch.manual_seed`. Повного детермінізму на GPU це ще не гарантує, але без цього кроку відтворюваності немає.
why.en: Python's `random`, NumPy and PyTorch have independent generators, so you set `random.seed`, `np.random.seed` and `torch.manual_seed`. That alone does not guarantee full GPU determinism, but without it there is no reproducibility.

#### 14

uk: Як у Python знайти найкращий run експерименту за validation AUC?
en: How do you find an experiment's best run by validation AUC in Python?

- [x] uk: `mlflow.search_runs` з `order_by` за метрикою
  en: `mlflow.search_runs` with `order_by` on the metric
- [ ] uk: Прочитати файли в `mlruns` і порівняти їх вручну
  en: Read the files in `mlruns` and compare them by hand
- [ ] uk: Викликати `mlflow.get_run` для останнього `run_id`
  en: Call `mlflow.get_run` for the latest `run_id`
- [ ] uk: Завантажити кожну модель і порахувати AUC заново
  en: Load every model and compute the AUC again

why.uk: `search_runs` повертає DataFrame runs з підтримкою `filter_string` на кшталт `"metrics.val_auc > 0.8"` і сортування за метриками. Файли `mlruns` — внутрішній формат, а перерахунок AUC дублює вже залоговане.
why.en: `search_runs` returns a DataFrame of runs and supports a `filter_string` such as `"metrics.val_auc > 0.8"` and sorting by metrics. The `mlruns` files are an internal format, and recomputing AUC duplicates what is already logged.

#### 15

uk: Чому в сучасному MLflow Model Registry радять aliases і tags замість stages (`Staging`, `Production`)?
en: Why does the modern MLflow Model Registry recommend aliases and tags over stages (`Staging`, `Production`)?

- [ ] uk: Stages працюють лише з PostgreSQL, а aliases — з будь-якою БД
  en: Stages work only with PostgreSQL, while aliases work with any database
- [ ] uk: Aliases копіюють модель у serving, а stages лише її позначають
  en: Aliases copy the model into serving, while stages only label it
- [ ] uk: Stages не можна змінити після реєстрації версії моделі
  en: Stages cannot be changed after the model version is registered
- [x] uk: Stages — фіксований набір, а aliases задають довільні імена
  en: Stages are a fixed set, while aliases allow any names

why.uk: Stages мали лише кілька жорстко заданих значень і застаріли (deprecated) починаючи з MLflow 2.9. Aliases на кшталт `champion` чи `challenger` і tags дають гнучкий процес просування під потреби команди.
why.en: Stages had only a few hard-coded values and were deprecated starting with MLflow 2.9. Aliases such as `champion` or `challenger` plus tags allow a flexible promotion process that fits the team.

### Quiz: advanced

#### 1

uk: Пʼятеро інженерів логують запуски у локальні теки `mlruns` на своїх ноутбуках. Яка проблема і яке рішення?
en: Five engineers log runs to local `mlruns` folders on their laptops. What is the problem, and what is the fix?

- [ ] uk: Проблеми немає, якщо всі використовують однакову версію й налаштування MLflow
  en: No problem, as long as everyone uses the same MLflow version and settings
- [ ] uk: Запуски займають забагато місця: логувати лише фінальні метрики
  en: Runs take too much space: log only final metrics
- [ ] uk: Кожен має щодня копіювати свою теку в спільний git-репозиторій увечері
  en: Everyone should copy their folder into a shared git repo at the end of each day
- [x] uk: Запуски не можна порівняти: спільний сервер з БД і object storage
  en: Runs cannot be compared: a shared server with a DB and object storage

why.uk: Розкидані локальні запуски не можна порівняти, і вони губляться разом з ноутбуком. Спільний tracking server з БД для метаданих і object storage для артефактів дає одну історію; бінарні артефакти в git — погана ідея.
why.en: Scattered local runs cannot be compared and get lost with the laptop. A shared tracking server with a DB for metadata and object storage for artifacts gives one history; binary artifacts in git are a bad idea.

#### 2

uk: Серед 200 trials найкращий має validation AUC на 0,02 вищий за решту, але на test він посередній. Що найімовірніше?
en: Out of 200 trials the best one has a validation AUC 0.02 above the rest, but on test it is mediocre. What is most likely?

- [x] uk: Вдалий вибір під validation: перевірити CV і різними seeds
  en: Lucky selection on validation: recheck with CV and seeds
- [ ] uk: Test set зіпсований, тож краще оцінювати лише на validation
  en: The test set is broken, so evaluate on validation only
- [ ] uk: Optuna повернула не той trial через помилку у своєму pruner
  en: Optuna returned the wrong trial because of a bug in its pruner
- [ ] uk: Треба запустити ще 1000 trials, щоб знайти стабільніший
  en: Run 1000 more trials to find a more stable one

why.uk: Що більше конфігурацій порівнюють на одному validation, то більша ймовірність, що переможець просто вдало потрапив у шум. CV, повтори з різними seeds і одноразова перевірка на test зменшують цей ефект; ще більше trials його посилюють.
why.en: The more configurations you compare on one validation set, the more likely the winner just got lucky with the noise. CV, repeats with different seeds and a single final test check reduce this; more trials make it worse.

#### 3

uk: Перенавчання з тими самими params і даними дає метрику на 1,5% іншу, ніж у залогованому запуску. Що зробити, щоб запуски стали відтворюваними?
en: Retraining with the same params and data gives a metric 1.5% off the logged run. What makes runs reproducible?

- [ ] uk: Логувати метрики з більшою точністю, щоб бачити реальну різницю
  en: Log metrics with more decimal places to see the real gap
- [ ] uk: Завжди брати середнє між старим і новим запуском
  en: Always take the average of the old and new runs
- [x] uk: Зафіксувати seeds, середовище і всі кроки препроцесингу
  en: Pin seeds, the environment and every preprocessing step
- [ ] uk: Вимкнути autolog, бо він змінює поведінку навчання
  en: Turn off autolog, because it changes training behaviour

why.uk: Розбіжність дають незафіксовані seeds, інші версії бібліотек, недетерміновані операції на GPU або препроцесинг поза запуском. Їх логують і фіксують; для GPU є окремі налаштування детермінізму з ціною швидкості.
why.en: The gap comes from unpinned seeds, different library versions, non-deterministic GPU ops or preprocessing outside the run. Log and pin them; GPUs have separate determinism settings that cost speed.

#### 4

uk: Upstream-команда змінила порядок і тип колонок, і сервінг почав повертати сміття без помилок. Що в MLflow допомогло б зловити це одразу?
en: An upstream team changed column order and types, and serving started returning garbage without errors. What in MLflow would have caught this at once?

- [ ] uk: Тег з іменем власника моделі в Model Registry
  en: A tag with the model owner's name in the Model Registry
- [ ] uk: Логування метрик сервінгу з кроком у одну секунду
  en: Logging serving metrics with a one-second step
- [ ] uk: Опис моделі з переліком колонок у README репозиторію
  en: A model description listing the columns in the repo README
- [x] uk: Model signature, яка перевіряє схему входу на inference
  en: A model signature that validates the input schema at inference

why.uk: Signature, залогована з моделлю, описує назви й типи входів, і pyfunc-модель перевіряє вхід за нею, тож зламана схема дає помилку, а не тихі хибні прогнози. Документація схему не примушує.
why.en: A signature logged with the model describes input names and types, and the pyfunc model validates input against it, so a broken schema raises an error instead of silent wrong predictions. Documentation enforces nothing.

#### 5

uk: Training loop викликає `mlflow.log_metric` на кожному з мільйона кроків, і навчання помітно сповільнилось. Що робити?
en: A training loop calls `mlflow.log_metric` on each of a million steps, and training has slowed down noticeably. What do you do?

- [ ] uk: Логувати метрики в params, бо вони записуються швидше
  en: Log the metrics as params, because those are written faster
- [x] uk: Логувати раз на N кроків, пакетами або асинхронно
  en: Log every N steps, in batches or asynchronously
- [ ] uk: Вимкнути tracking на час навчання і нічого не логувати
  en: Turn tracking off during training and log nothing
- [ ] uk: Перейти з PostgreSQL на SQLite для швидших записів
  en: Move from PostgreSQL to SQLite for faster writes

why.uk: Кожен синхронний виклик — це запит до tracking server, що блокує крок навчання. Агрегація за N кроків, `log_metrics`/`log_batch` або асинхронне логування (`synchronous=False`) прибирають цю затримку, не втрачаючи кривих.
why.en: Each synchronous call is a request to the tracking server that blocks the training step. Aggregating over N steps, `log_metrics`/`log_batch` or async logging (`synchronous=False`) remove the delay without losing the curves.

#### 6

uk: Ви перенесли alias `champion` на нову версію моделі, але сервіс і далі повертає прогнози старої. Що найімовірніше?
en: You moved the `champion` alias to a new model version, but the service still returns the old one's predictions. What is most likely?

- [ ] uk: Перенесення alias набирає чинності лише після рестарту tracking server
  en: An alias move takes effect only after the tracking server restarts
- [ ] uk: Alias можна переносити лише на версію з вищим номером, ніж поточна
  en: An alias can move only to a version with a higher number than the current
- [x] uk: Сервіс резолвив alias лише при старті й тримає завантажену модель
  en: The service resolved the alias only at startup and keeps the loaded model
- [ ] uk: Нова версія не має signature, тож MLflow мовчки віддає стару
  en: The new version has no signature, so MLflow silently serves the old one

why.uk: `models:/<name>@champion` резолвиться у версію під час завантаження, а далі процес працює з моделлю в памʼяті. Потрібне перезавантаження за сигналом, періодична перевірка alias або rollout нових подів.
why.en: `models:/<name>@champion` resolves to a version at load time, and after that the process uses the model in memory. You need a reload on a signal, periodic alias checks or a rollout of new pods.

#### 7

uk: Run логує лише шлях до даних `s3://bucket/train.csv`. Через три місяці модель неможливо відтворити. Чому і як цього уникнути?
en: A run logs only the data path `s3://bucket/train.csv`. Three months later the model cannot be reproduced. Why, and how do you avoid it?

- [ ] uk: S3-шляхи застарівають, тож дані варто класти в artifacts кожного run
  en: S3 paths expire after a while, so data belongs in every run's artifacts
- [x] uk: Файл за шляхом перезаписали; логувати хеш вмісту або версію DVC
  en: The file at that path was overwritten; log a content hash or DVC version
- [ ] uk: MLflow очищає старі params, тож шлях треба дублювати в tags
  en: MLflow purges old params, so the path must be duplicated in tags
- [ ] uk: Потрібно було логувати шлях як metric, бо params не версіонуються
  en: The path should have been a metric, because params are not versioned

why.uk: Шлях — це вказівник на змінний обʼєкт, а не на версію даних. Хеш вмісту, ревізія DVC, versioned object або `mlflow.log_input` з digest датасету привʼязують run до конкретних байтів; копіювати весь датасет у кожен run дорого.
why.en: A path points to a mutable object, not a version of the data. A content hash, a DVC revision, a versioned object or `mlflow.log_input` with the dataset digest ties the run to exact bytes; copying the whole dataset into every run is expensive.

#### 8

uk: Optuna study треба запустити паралельно на чотирьох машинах. Як організувати, щоб trials не дублювались і sampler бачив усі результати?
en: An Optuna study must run in parallel on four machines. How do you set it up so trials do not repeat and the sampler sees all results?

- [ ] uk: Запустити чотири незалежні studies з різними seeds і взяти найкращий результат
  en: Run four independent studies with different seeds and take the best result
- [ ] uk: Поділити простір параметрів на чотири частини й шукати в кожній окремо
  en: Split the parameter space into four parts and search each separately
- [ ] uk: Запустити на кожній машині study в памʼяті й обʼєднати результати наприкінці
  en: Run an in-memory study on each machine and merge the results at the end
- [x] uk: Одна study зі спільним RDB storage, наприклад PostgreSQL, для всіх workers
  en: One study with shared RDB storage such as PostgreSQL for every worker

why.uk: З `storage="postgresql://..."` і `load_if_exists=True` кожен процес бере trials з однієї study, а sampler бачить історію всіх workers. Незалежні studies, обʼєднання наприкінці чи поділ простору втрачають обмін інформацією між пошуками.
why.en: With `storage="postgresql://..."` and `load_if_exists=True` every process pulls trials from one study, and the sampler sees every worker's history. Independent studies, merging at the end or a split space lose information sharing between the searches.

#### 9

uk: Run A із березня має AUC 0,84, run B із травня — 0,81. Між ними оновили validation set. Що можна сказати?
en: Run A from March has AUC 0.84, run B from May has 0.81. The validation set was updated between them. What can you say?

- [ ] uk: Модель B гірша, і зміни, внесені після березня, треба відкотити
  en: Model B is worse, and the changes made after March should be reverted
- [x] uk: Порівняння некоректне: треба оцінити обидві моделі на одному наборі
  en: The comparison is invalid: evaluate both models on the same set
- [ ] uk: Модель B краща, бо новий validation set завжди складніший за старий
  en: Model B is better, because a new validation set is always harder
- [ ] uk: Різниця 0,03 значуща, якщо обидва runs мають однакові params
  en: The 0.03 gap is significant if both runs have the same params

why.uk: Метрики на різних наборах вимірюють різне: зміна могла бути в даних, а не в моделі. Тому версію eval-набору логують у кожному run і порівнюють лише runs з однаковою версією або переоцінюють обидві моделі.
why.en: Metrics on different sets measure different things: the change may be in the data, not the model. So the eval set version is logged in every run, and you compare only runs with the same version or re-evaluate both models.

#### 10

uk: Під час Optuna-пошуку на 500 trials з `mlflow.sklearn.autolog()` artifact store виріс до сотень гігабайтів. Що змінити?
en: During a 500-trial Optuna search with `mlflow.sklearn.autolog()` the artifact store grew to hundreds of gigabytes. What do you change?

- [ ] uk: Перейти на SQLite як backend store, щоб артефакти займали менше
  en: Switch the backend store to SQLite so artifacts take less space
- [ ] uk: Вимкнути MLflow для trials і логувати лише фінальні метрики
  en: Turn off MLflow for trials and log only the final metrics
- [x] uk: `log_models=False` у trials, модель — лише для найкращого
  en: `log_models=False` for trials; log only the best model
- [ ] uk: Стиснути artifact store, бо моделі sklearn добре стискаються
  en: Compress the artifact store, because sklearn models compress well

why.uk: Autolog за замовчуванням зберігає модель кожного `fit`, і 500 копій швидко займають місце. Params і metrics trials лишаються для аналізу, а артефакт моделі потрібен лише переможцю, якого перенавчають і реєструють; backend store артефактів узагалі не зберігає.
why.en: By default autolog saves the model of every `fit`, and 500 copies add up fast. Trial params and metrics stay for analysis, while only the winner, retrained and registered, needs a model artifact; the backend store does not hold artifacts at all.

## Skill: ml-pipelines

uk: ML pipelines і доставка моделей
en: ML pipelines and model delivery
requires: experiment-tracking, docker-ci

### Description

uk: Training pipeline як DAG кроків (ingest, validate, features, train, evaluate, register) у `dvc.yaml`, Prefect або Airflow з idempotent і кешованими кроками та quality gates перед реєстрацією моделі. Batch та online inference, training-serving skew, point-in-time joins у feature store і shadow deployment.
en: A training pipeline as a DAG of steps (ingest, validate, features, train, evaluate, register) in `dvc.yaml`, Prefect or Airflow, with idempotent cached steps and quality gates before model registration. Batch and online inference, training-serving skew, point-in-time joins in a feature store, and shadow deployment.

### Sources

- [Google Cloud: MLOps, continuous delivery and automation pipelines in ML](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning)
- [DVC: Data pipelines](https://doc.dvc.org/start/data-pipelines/data-pipelines)
- [Prefect: Get started](https://docs.prefect.io/v3/get-started)
- [Apache Airflow: DAGs](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html)
- [Feast documentation](https://docs.feast.dev/)
- [Sculley et al.: Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)

### Tasks

- uk: Описати pipeline для LightGBM-моделі на adult з classical-ml у `dvc.yaml` зі стадіями prepare, train, evaluate (deps, outs, params, metrics) і показати, що `dvc repro` перезапускає лише змінені стадії.
  en: Describe a pipeline for the adult LightGBM model from classical-ml in `dvc.yaml` with prepare, train and evaluate stages (deps, outs, params, metrics) and show that `dvc repro` reruns only the changed stages.
- uk: Переписати pipeline із задачі 1 як Prefect flow, додавши task ingest, що читає рядки adult, завантажені в PostgreSQL із синтетичною датою `ingested_at`, за параметром діапазону дат, з `retries=3` (перевірити штучним випадковим збоєм), і запустити через `flow.serve(cron=...)` так, щоб у Prefect UI було 2 успішні запуски за розкладом.
  en: Rewrite the pipeline from Task 1 as a Prefect flow, adding an ingest task that reads adult rows, loaded into PostgreSQL with a synthetic `ingested_at` date, by a date-range parameter, with `retries=3` (test it with an injected random failure), and run it via `flow.serve(cron=...)` until the Prefect UI shows 2 successful scheduled runs.
- uk: Додати крок evaluation gate: реєструвати модель, лише якщо вона краща за champion на фіксованому eval-наборі і жоден сегмент колонки `sex` (або іншої категорії) не просів більше ніж на 2 п.п.; показати два запуски: кращу модель зареєстровано, гіршу заблоковано зі звітом про причину.
  en: Add an evaluation gate step: register the model only if it beats the champion on a fixed eval set and no segment of the `sex` column (or another category) drops by more than 2 pp; show two runs: the better model gets registered, the worse one is blocked with a report of the reason.
- uk: Зібрати Docker-образ batch scoring job, що завантажує модель за alias, оцінює таблицю в PostgreSQL і пише прогнози з `model_version` через upsert, щоб повторний запуск за ту саму дату не дублював рядки.
  en: Build a Docker image for a batch scoring job that loads the model by alias, scores a PostgreSQL table and writes predictions with `model_version` via upsert, so a rerun for the same date creates no duplicate rows.
- uk: Обгорнути модель у FastAPI endpoint, що використовує той самий код препроцесингу, що й навчання, і написати тест: online і batch прогнози для тих самих 100 рядків збігаються.
  en: Wrap the model in a FastAPI endpoint that reuses the exact preprocessing code from training, and write a test that online and batch predictions for the same 100 rows match.
- uk: Згенерувати скриптом таблиці `features(customer_id, ts, value)` і `events(customer_id, event_ts, label)`, де label залежить від майбутнього значення ознаки, зібрати навчальний набір SQL-ом з `ts <= event_ts` і наївним join з останнім значенням і записати AUC моделі для обох (наївний неправдоподібно вищий).
  en: Generate `features(customer_id, ts, value)` and `events(customer_id, event_ts, label)` tables where the label depends on a future feature value, build training sets with an SQL `ts <= event_ts` join and with a naive latest-value join, and record the model AUC for both (the naive one is implausibly higher).

### Project

uk: Наскрізний pipeline перенавчання для моделі adult з classical-ml на рядках adult із синтетичною датою `ingested_at` (таблиця PostgreSQL із завдання 2 або CSV): (1) одна команда або запуск Prefect за розкладом виконує ingest (за діапазоном дат, з retries) → validate → train → evaluate → register, кожен крок кешується за хешем своїх входів, повторний запуск на тих самих даних пропускає всі кроки, і будь-який крок перезапускається окремо; (2) модель реєструється й отримує alias `champion`, лише якщо краща за champion на фіксованому eval-наборі і жоден сегмент `sex` (чи іншої категорії) не падає більш ніж на 2 п.п., інакше pipeline завершується звітом, що називає метрику та сегменти; (3) batch scoring job у Docker завантажує модель за alias і робить upsert прогнозів з `model_version` у PostgreSQL, тож повторний запуск за ту саму дату не додає рядків; (4) тест підтверджує, що навчання, batch job і FastAPI endpoint дають ідентичні ознаки та прогнози для тих самих 100 рядків.
en: An end-to-end retraining pipeline for the adult model from classical-ml, on adult rows with a synthetic `ingested_at` date (the PostgreSQL table from task 2, or a CSV): (1) one command or a scheduled Prefect run executes ingest (by date range, with retries) → validate → train → evaluate → register, every step is cached by a hash of its inputs, a second run on the same data skips every step, and any step can be rerun on its own; (2) the model is registered and gets the `champion` alias only if it beats the champion on a fixed eval set and no `sex` (or other categorical) segment drops by more than 2 pp, otherwise the pipeline ends with a report naming the metric and the segments; (3) a batch scoring job in Docker loads the model by alias and upserts predictions with `model_version` into PostgreSQL, so a rerun for the same date adds no rows; (4) a test confirms that training, the batch job and the FastAPI endpoint produce identical features and predictions for the same 100 rows.

### Quiz: basic

#### 1

uk: Що таке training-serving skew?
en: What is training-serving skew?

- [ ] uk: Різниця в швидкості навчання на CPU-вузлах і на GPU-вузлах кластера
  en: The difference in training speed between CPU and GPU hardware nodes
- [x] uk: Розбіжність між даними чи ознаками на навчанні та в сервінгу
  en: A mismatch between the data or features in training and serving
- [ ] uk: Дисбаланс класів усередині навчального набору між позитивним і негативним класом
  en: Class imbalance within the training set between the positive and negative classes
- [ ] uk: Затримка між завершенням навчання і фактичним деплоєм моделі в production
  en: The delay between finishing training and actually deploying the model to production

why.uk: Skew виникає, коли ознаки в сервінгу рахуються інакше (інший код, інші джерела, інша свіжість), ніж під час навчання. Модель отримує не ті дані, до яких звикла, і якість падає без помилок.
why.en: Skew appears when serving computes features differently (other code, other sources, other freshness) than training did. The model gets data unlike what it learned on, and quality drops without errors.

#### 2

uk: Навіщо робити кроки pipeline idempotent?
en: Why make pipeline steps idempotent?

- [ ] uk: Щоб кроки можна було виконувати паралельно на різних машинах
  en: So steps can run in parallel on different machines
- [ ] uk: Щоб orchestrator не зберігав історію запусків
  en: So the orchestrator does not keep run history
- [ ] uk: Щоб кожен запуск давав нову випадкову версію моделі
  en: So each run produces a new random model version
- [x] uk: Щоб повтор з тими самими входами давав той самий стан
  en: So a rerun with the same inputs leaves the same state

why.uk: Кроки падають і перезапускаються — вручну чи через retries. Idempotent крок (наприклад, upsert за датою замість insert) можна безпечно повторити без дублів у таблицях.
why.en: Steps fail and get rerun, by hand or by retries. An idempotent step (for example, an upsert by date instead of an insert) can be repeated safely without duplicate rows.

#### 3

uk: Коли `dvc repro` перезапускає стадію pipeline?
en: When does `dvc repro` rerun a pipeline stage?

- [x] uk: Коли змінились її deps, params або команда
  en: When its deps, params or command have changed
- [ ] uk: Завжди, бо DVC не кешує результати стадій
  en: Always, because DVC does not cache stage results
- [ ] uk: Лише коли змінився git commit репозиторію
  en: Only when the repository's git commit has changed
- [ ] uk: Коли минуло більше доби з попереднього запуску
  en: When more than a day has passed since the last run

why.uk: DVC зберігає хеші залежностей і виходів у `dvc.lock`. Якщо хеші збігаються, стадія пропускається, а виходи беруться з кешу.
why.en: DVC records the hashes of dependencies and outputs in `dvc.lock`. If the hashes match, the stage is skipped and outputs come from the cache.

#### 4

uk: CRM раз на день запускає кампанію утримання за прогнозом відтоку. Який спосіб inference найдоречніший?
en: A CRM runs a retention campaign once a day based on churn predictions. Which inference mode fits best?

- [ ] uk: Online endpoint, який CRM викликає для кожного клієнта
  en: An online endpoint the CRM calls for every customer
- [ ] uk: Streaming inference на кожну подію клієнта в реальному часі
  en: Streaming inference on every customer event in real time
- [x] uk: Нічний batch scoring з записом прогнозів у таблицю
  en: Nightly batch scoring that writes predictions to a table
- [ ] uk: Inference у браузері користувача під час входу
  en: Inference in the user's browser at login

why.uk: Якщо прогноз потрібен раз на день і вхідні дані відомі заздалегідь, batch простіший, дешевший і легший у моніторингу. Online потрібен, коли рішення залежить від свіжих даних у момент запиту.
why.en: When predictions are needed once a day and the inputs are known in advance, batch is simpler, cheaper and easier to monitor. Online is needed when the decision depends on fresh data at request time.

#### 5

uk: Що означає point-in-time correct join під час збирання навчального набору?
en: What does a point-in-time correct join mean when building a training set?

- [ ] uk: Join за точним збігом часу події та часу оновлення ознаки
  en: A join on an exact match of event time and feature update time
- [x] uk: Для кожної події беруться значення ознак, відомі на той момент
  en: Each event gets the feature values known at that moment
- [ ] uk: Ознаки завжди беруться з найсвіжішого знімка таблиці
  en: Features always come from the freshest snapshot of the table
- [ ] uk: Join виконується в той самий час доби, що й сервінг
  en: The join runs at the same time of day as serving

why.uk: Ознака, оновлена вже після події, містить інформацію з майбутнього, якої в сервінгу не буде. Point-in-time join бере останнє значення до мітки часу події, як роблять feature stores на кшталт Feast.
why.en: A feature updated after the event carries information from the future that serving will not have. A point-in-time join takes the latest value before the event timestamp, as feature stores such as Feast do.

#### 6

uk: Яка роль quality gate у training pipeline?
en: What is the role of a quality gate in a training pipeline?

- [ ] uk: Обмежує доступ до pipeline лише для ML-команди
  en: Restricts pipeline access to the ML team only
- [ ] uk: Зупиняє навчання, коли training loss перестає падати
  en: Stops training when the training loss stops falling
- [ ] uk: Перевіряє стиль коду й типи перед запуском навчання
  en: Checks code style and types before training starts
- [x] uk: Блокує реєстрацію моделі нижче порогів якості
  en: Blocks registering a model below quality thresholds

why.uk: Автоматичне перенавчання без перевірки рано чи пізно випустить гіршу модель. Gate порівнює кандидата з champion і порогами (зокрема по сегментах) і зупиняє просування, якщо він не кращий.
why.en: Automatic retraining without checks will sooner or later ship a worse model. A gate compares the candidate with the champion and thresholds (including per segment) and stops promotion if it is not better.

#### 7

uk: Airflow task обирає партицію даних через `datetime.now()`. Під час backfill за минулий місяць кожен запуск обробляє сьогоднішні дані. Як це виправити?
en: An Airflow task picks the data partition with `datetime.now()`. During a backfill of last month every run processes today's data. How do you fix it?

- [ ] uk: Запускати backfill вручну по одному дню, чекаючи завершення кожного запуску
  en: Run the backfill by hand one day at a time, waiting for each run to finish
- [ ] uk: Поставити `catchup=False`, щоб scheduler пропустив усі старі інтервали
  en: Set `catchup=False` so the scheduler skips all the old intervals
- [x] uk: Брати дату з `data_interval_start` запуску, а не з системного годинника
  en: Take the date from the run's `data_interval_start`, not from the clock
- [ ] uk: Переводити `datetime.now()` в UTC, щоб часові пояси запусків збігались
  en: Convert `datetime.now()` to UTC so the time zones of all runs match

why.uk: Кожен DAG run має власний data interval, і під час backfill він вказує в минуле, а `now()` завжди повертає поточний час. Task, що читає лише партицію свого інтервалу, детермінований і безпечний для перезапуску.
why.en: Each DAG run has its own data interval, which points to the past during a backfill, while `now()` always returns the current time. A task that reads only its interval's partition is deterministic and safe to rerun.

#### 8

uk: DAG із `start_date` рік тому, щоденним розкладом і `catchup=True` вмикають уперше. Що зробить scheduler?
en: A DAG with a `start_date` a year ago, a daily schedule and `catchup=True` is enabled for the first time. What will the scheduler do?

- [x] uk: Створить запуски для всіх пропущених щоденних інтервалів
  en: Create runs for all the missed daily intervals
- [ ] uk: Запустить DAG один раз за весь рік одним великим інтервалом
  en: Run the DAG once over the whole year as one big interval
- [ ] uk: Запустить лише сьогоднішній інтервал, а старі проігнорує
  en: Run only today's interval and ignore the old ones
- [ ] uk: Відмовиться вмикати DAG, бо `start_date` лежить у минулому
  en: Refuse to enable the DAG because `start_date` is in the past

why.uk: З catchup scheduler створює DAG run для кожного ще не виконаного інтервалу від `start_date`, тобто близько 365 запусків. Це безпечно лише тоді, коли tasks idempotent і читають свій інтервал; інакше catchup вимикають або ставлять `start_date` ближче до сьогодні.
why.en: With catchup the scheduler creates a DAG run for every interval not yet run since `start_date`, so about 365 runs. That is safe only if the tasks are idempotent and read their own interval; otherwise disable catchup or move `start_date` closer to today.

#### 9

uk: Task в Airflow повертає DataFrame на 2 ГБ, щоб наступний task отримав його через XCom. Що з цим не так?
en: An Airflow task returns a 2 GB DataFrame so the next task gets it via XCom. What is wrong with this?

- [ ] uk: XCom передає дані лише між tasks на одному worker, а не між різними
  en: XCom only passes data between tasks on the same worker, not across workers
- [ ] uk: XCom приймає лише рядки, тож DataFrame доведеться перетворити на CSV
  en: XCom accepts only strings, so the DataFrame must be converted to CSV
- [ ] uk: XCom видаляє дані після першого читання, тож retry цього task впаде
  en: XCom deletes the data after the first read, so a retry of the task fails
- [x] uk: XCom типово живе в metadata DB; дані — у сховище, а в XCom — шлях
  en: By default XCom sits in the metadata DB; store data, pass only its path

why.uk: Типовий XCom backend зберігає значення в metadata database Airflow і призначений для малих значень на кшталт ID і шляхів. Великі дані пишуть в object storage чи таблицю й передають лише посилання; custom XCom backend може робити це прозоро.
why.en: The default XCom backend stores values in Airflow's metadata database and is meant for small values such as IDs and paths. Large data goes to object storage or a table and only a reference is passed; a custom XCom backend can do this transparently.

#### 10

uk: Що робить `feast materialize` (або `feast materialize-incremental`)?
en: What does `feast materialize` (or `feast materialize-incremental`) do?

- [ ] uk: Будує навчальний набір через point-in-time join з історії ознак
  en: Builds a training set with a point-in-time join over feature history
- [x] uk: Завантажує свіжі значення ознак з offline store в online store
  en: Loads the latest feature values from the offline into the online store
- [ ] uk: Реєструє визначення feature views у registry без копіювання даних
  en: Registers feature view definitions in the registry without copying data
- [ ] uk: Перераховує ознаки із сирих подій і перезаписує ними offline store
  en: Recomputes features from raw events and overwrites the offline store

why.uk: Offline store зберігає історію для навчальних наборів (`get_historical_features`), а online store — останнє значення для кожної entity для швидкого сервінгу. Materialization копіює значення за діапазон часу з offline в online; реєстрація визначень — це `feast apply`.
why.en: The offline store keeps history for training sets (`get_historical_features`), and the online store keeps the latest value per entity for low-latency serving. Materialization copies values for a time range from offline to online; registering definitions is `feast apply`.

#### 11

uk: Навіщо експортувати модель в ONNX перед деплоєм?
en: Why export a model to ONNX before deploying it?

- [ ] uk: Щоб модель автоматично стала точнішою після оптимізації графа
  en: So the model automatically becomes more accurate after graph optimisation
- [ ] uk: Щоб разом з вагами зберегти навчальні дані для перенавчання
  en: To store the training data alongside the weights for retraining
- [x] uk: Щоб запускати її в ONNX Runtime без коду й фреймворку навчання
  en: To run it in ONNX Runtime without the training code and framework
- [ ] uk: Бо MLflow Model Registry приймає лише моделі у форматі ONNX
  en: Because the MLflow Model Registry only accepts models in ONNX format

why.uk: ONNX — нейтральний до фреймворку формат графа: один файл запускається в ONNX Runtime з Python, C++, Java чи C# на різному залізі. Експорт не підвищує точність (у кращому разі збігається з оригіналом у межах числової похибки), а registry приймає багато flavors.
why.en: ONNX is a framework-neutral graph format: one file runs in ONNX Runtime from Python, C++, Java or C# on different hardware. Exporting does not raise accuracy (at best it matches the original within numeric tolerance), and the registry accepts many flavors.

#### 12

uk: Модель scikit-learn збережено через pickle/joblib, а serving-образ має іншу версію scikit-learn. Що може статися і як цього уникнути?
en: A scikit-learn model was saved with pickle/joblib, and the serving image has a different scikit-learn version. What can happen, and how do you avoid it?

- [x] uk: Помилка завантаження або тихо інші прогнози; фіксувати ті самі версії
  en: A load error or silently different outputs; pin the same versions
- [ ] uk: Нічого: pickle зберігає код бібліотеки разом з обʼєктом моделі
  en: Nothing: pickle stores the library code together with the model object
- [ ] uk: Лише повільніший старт, бо модель перекомпілюється під нову версію
  en: Only a slower start, because the model is recompiled for the new version
- [ ] uk: Pickle сам конвертує модель у новий формат під час першого завантаження
  en: Pickle converts the model to the new format on its first load by itself

why.uk: Pickle зберігає лише стан обʼєкта і посилається на класи за шляхом імпорту, тож внутрішня будова іншої версії може не збігтися. scikit-learn попереджає `InconsistentVersionWarning`; рішення — пакувати модель з точними залежностями (lock-файл, MLflow environment, один образ) або брати переносний формат.
why.en: Pickle stores only object state and refers to classes by import path, so the internals of another version may not match. scikit-learn warns with `InconsistentVersionWarning`; the fix is to package the model with its exact dependencies (a lock file, the MLflow environment, one image) or use a portable format.

#### 13

uk: Чим canary rollout нової моделі відрізняється від shadow deployment?
en: How does a canary rollout of a new model differ from a shadow deployment?

- [ ] uk: Canary запускає нову модель лише офлайн на записаному вчорашньому трафіку
  en: A canary runs the new model only offline on yesterday's recorded traffic
- [x] uk: Мала частка користувачів справді отримує відповіді нової моделі
  en: A small share of users really gets the new model's answers
- [ ] uk: Canary одразу отримує 100% трафіку, а стара модель лишається резервом
  en: A canary gets 100% of traffic at once, with the old model kept as backup
- [ ] uk: Різниці немає: це дві назви одного й того самого способу деплою
  en: There is no difference: these are two names for the same deploy method

why.uk: У shadow-режимі відповіді моделі йдуть лише в логи, а в canary, наприклад, 5% трафіку справді обслуговує нова модель, тож видно її вплив на користувачів і бізнес-метрики. Частку збільшують поступово, а при деградації трафік повертають на стару версію.
why.en: In shadow mode the model's answers go only to logs, while in a canary, say, 5% of traffic is really served by the new model, so its effect on users and business metrics is visible. The share grows step by step, and on degradation traffic goes back to the old version.

#### 14

uk: Чим asset-орієнтований підхід Dagster відрізняється від класичного task-орієнтованого DAG?
en: How does Dagster's asset-oriented approach differ from a classic task-oriented DAG?

- [ ] uk: Dagster не має залежностей між кроками, тож усі кроки завжди йдуть паралельно
  en: Dagster has no dependencies between steps, so all steps always run in parallel
- [ ] uk: Asset — це лише інша назва cron-розкладу для одного окремого task
  en: An asset is just another name for the cron schedule of a single task
- [ ] uk: Assets підходять лише для моделей і не можуть описувати таблиці чи файли
  en: Assets work only for models and cannot describe tables or files
- [x] uk: Описують дані (таблиці, моделі) та їхні залежності, а не лише кроки
  en: You declare the data (tables, models) and their dependencies, not just steps

why.uk: Software-defined asset у Dagster — це артефакт даних разом з кодом, що його створює, а граф залежностей будується між assets. Це дає lineage, історію materialization кожного asset і перезапуск лише застарілих, тоді як task DAG знає тільки, яка функція йде після якої.
why.en: A Dagster software-defined asset is a data artifact plus the code that produces it, and the dependency graph is built between assets. That gives lineage, a materialization history per asset and reruns of only stale assets, whereas a task DAG only knows which function runs after which.

#### 15

uk: Що доречно запускати в CI на кожен pull request у репозиторії training pipeline?
en: What is sensible to run in CI on every pull request in a training pipeline repository?

- [ ] uk: Повне навчання на всіх даних, щоб порівняти метрики з champion
  en: Full training on all data to compare the metrics with the champion
- [ ] uk: Лише лінтер і перевірку типів, бо тести з даними для PR надто повільні
  en: Only a linter and type checks, as tests with data are too slow for PRs
- [x] uk: Тести коду ознак, перевірки схеми й smoke-навчання на малій вибірці
  en: Feature code tests, schema checks and a smoke training run on a tiny sample
- [ ] uk: Повний hyperparameter search, щоб перевірити, що типові параметри досі оптимальні
  en: A full hyperparameter search to check that the defaults are still optimal

why.uk: CI на PR має бути швидким і ловити зламаний код: unit-тести трансформацій ознак, перевірки контракту даних і кількахвилинне навчання на малій вибірці показують, що pipeline проходить від початку до кінця. Повне навчання і gate проти champion належать самому pipeline, а не кожному PR.
why.en: PR CI should be fast and catch broken code: unit tests of feature transforms, data contract checks and a few-minute training run on a small sample show the pipeline runs end to end. Full training and the champion gate belong to the pipeline itself, not to every PR.

### Quiz: advanced

#### 1

uk: Офлайн модель показує високу точність, а в production — значно гіршу, хоча модель та сама. Backend-команда переписала препроцесинг на Java. Що найімовірніше і як виправити?
en: Offline the model is highly accurate, in production much worse, although the model is the same. The backend team rewrote preprocessing in Java. What is most likely, and how do you fix it?

- [ ] uk: Data drift: перенавчити модель на свіжих production-даних
  en: Data drift: retrain the model on fresh production data
- [ ] uk: Java повільніша: додати в сервіс кешування прогнозів
  en: Java is slower: add prediction caching to the service
- [x] uk: Training-serving skew: спільний код ознак і тести
  en: Training-serving skew: shared feature code and tests
- [ ] uk: Модель перенавчена: посилити регуляризацію
  en: The model is overfitted: add more regularisation

why.uk: Дві реалізації препроцесингу майже завжди розходяться в деталях (обробка null, округлення, словники категорій). Препроцесинг пакують разом з моделлю або беруть з feature store, а тест порівнює ознаки обох шляхів.
why.en: Two preprocessing implementations almost always diverge in details (null handling, rounding, category vocabularies). Package preprocessing with the model or serve it from a feature store, and test that both paths produce the same features.

#### 2

uk: Pipeline щотижня перенавчає модель і автоматично деплоїть її. Яка комбінація захистів потрібна насамперед?
en: A pipeline retrains the model weekly and deploys it automatically. Which combination of safeguards is needed first?

- [x] uk: Перевірка даних, gate проти champion, поступовий rollout і відкат
  en: Data checks, a champion gate, gradual rollout and rollback
- [ ] uk: Перенавчати щодня, щоб погана модель швидше замінювалась
  en: Retrain daily instead so a bad model gets replaced sooner
- [ ] uk: Ручне затвердження кожного кроку pipeline перед його запуском
  en: Manual approval of every pipeline step before it runs
- [ ] uk: Навчання на всіх історичних даних, щоб зменшити вплив нових
  en: Train on all historical data to dilute the effect of new data

why.uk: Зламані вхідні дані тихо дають погану модель, тому їх перевіряють до навчання, а модель — проти champion перед деплоєм. Поступовий rollout і alias для відкату обмежують шкоду, якщо щось проскочило.
why.en: Broken input data quietly produces a bad model, so data is checked before training and the model is checked against the champion before deploy. A gradual rollout and an alias for rollback limit the damage if something slips through.

#### 3

uk: Крок train триває 4 години. Коли падає наступний крок evaluate, pipeline перезапускається з нуля. Що змінити?
en: The train step takes 4 hours. When the next step, evaluate, fails, the pipeline restarts from scratch. What do you change?

- [ ] uk: Обʼєднати train та evaluate в один крок, щоб менше падало
  en: Merge train and evaluate into one step so it fails less
- [ ] uk: Додати 10 retries на весь pipeline з довгою паузою
  en: Add 10 retries on the whole pipeline with a long pause
- [ ] uk: Скоротити навчання, щоб перезапуск з нуля був дешевшим
  en: Shorten training so restarting from scratch is cheaper
- [x] uk: Кешувати виходи кроків і продовжувати з кроку, що впав
  en: Cache step outputs and resume from the failed step

why.uk: Коли кожен крок пише свої виходи в сховище, а orchestrator або DVC кешує їх за входами, перезапуск виконує лише впалий і наступні кроки. Обʼєднання кроків і retries усього pipeline роблять падіння ще дорожчими.
why.en: When each step writes its outputs to storage and the orchestrator or DVC caches them by inputs, a rerun executes only the failed step and those after it. Merging steps and retrying the whole pipeline make failures even more expensive.

#### 4

uk: Як перевірити нову модель на реальному трафіку, не впливаючи на жодного користувача?
en: How do you test a new model on real traffic without affecting any user?

- [ ] uk: A/B-тест, де половина користувачів одразу отримує нову модель
  en: An A/B test where half the users immediately get the new model
- [x] uk: Shadow deployment: дзеркалити запити й лише логувати відповіді
  en: Shadow deployment: mirror requests, only log its answers
- [ ] uk: Деплой одразу на весь трафік уночі, коли активних користувачів найменше
  en: Deploy straight to all traffic at night, when there are the fewest active users
- [ ] uk: Повторна оцінка на train set з додатковими метриками
  en: A re-evaluation on the train set with extra metrics

why.uk: У shadow-режимі нова модель обробляє ті самі запити, що й поточна, але її відповіді не повертаються користувачам. Це дає порівняння розподілів, latency і помилок без ризику; A/B вже впливає на частину користувачів.
why.en: In shadow mode the new model processes the same requests as the current one, but its answers are not returned to users. This gives a risk-free comparison of distributions, latency and errors; an A/B test already affects some users.

#### 5

uk: `torch.export.export(model, args)` падає на моделі з рядком `if x.sum() > 0:` у `forward`. Чому і що робити?
en: `torch.export.export(model, args)` fails on a model with the line `if x.sum() > 0:` in `forward`. Why, and what do you do?

- [ ] uk: `torch.export` взагалі не підтримує жодних умовних операторів; треба перейти на ONNX
  en: `torch.export` does not support any conditionals at all; switch to ONNX instead
- [x] uk: Гілка залежить від значень тензора; переписати через `torch.cond` або без гілки
  en: The branch depends on tensor values; rewrite it with `torch.cond` or remove it
- [ ] uk: Модель треба спершу перевести в `eval()`, і тоді умова зникне з графа
  en: The model must first be put in `eval()`, and then the condition leaves the graph
- [ ] uk: Помилка спричинена batch size: модель треба експортувати з batch size 1
  en: The error is caused by batch size: the model must be exported with batch size 1

why.uk: `torch.export` захоплює один повний граф без fallback у Python, тому control flow, що залежить від даних, у нього не трасується. Умови на константах чи статичних shapes допустимі, а гілку за значенням тензора переписують через `torch.cond` або тензорні операції на кшталт `torch.where`.
why.en: `torch.export` captures one full graph without falling back to Python, so data-dependent control flow cannot be traced into it. Conditions on constants or static shapes are fine, but a branch on tensor values must become `torch.cond` or tensor ops such as `torch.where`.

#### 6

uk: Дві моделі рекомендацій порівнюють A/B-тестом із розподілом за кожним запитом, тож один користувач бачить обидві. Команда щодня дивиться на p-value і зупиняє тест, щойно він < 0,05. Що виправити?
en: Two recommendation models are compared in an A/B test split per request, so one user sees both. The team checks the p-value daily and stops the test as soon as it is < 0.05. What do you fix?

- [ ] uk: Нічого: розподіл за запитом дає більше спостережень і швидший результат
  en: Nothing: a per-request split gives more observations and a faster result
- [ ] uk: Замінити A/B-тест порівнянням офлайн-метрик обох моделей на test set
  en: Replace the A/B test with a comparison of both models' offline test-set metrics
- [ ] uk: Знизити поріг до 0,01 і далі зупиняти тест при першому значущому результаті
  en: Lower the threshold to 0.01 and keep stopping at the first significant result
- [x] uk: Сталий розподіл за `user_id` і наперед заданий розмір вибірки чи тривалість
  en: A stable split by `user_id` and a sample size or duration fixed in advance

why.uk: Розподіл за запитом змішує вплив обох моделей у поведінці одного користувача й порушує незалежність спостережень. Щоденне підглядання із зупинкою на першому p < 0,05 роздуває частку хибнопозитивних висновків; розмір вибірки фіксують наперед або беруть sequential test, розрахований на підглядання.
why.en: A per-request split mixes both models' effects in one user's behaviour and breaks the independence of observations. Peeking daily and stopping at the first p < 0.05 inflates false positives; fix the sample size in advance or use a sequential test designed for peeking.

#### 7

uk: В антифроді ознаку «кількість транзакцій за останні 10 хвилин» у сервінгу рахує streaming job, а для навчання її відновлюють SQL-запитом з нічних знімків. Метрики в production гірші за офлайн. Що надійніше?
en: In anti-fraud, the feature "transactions in the last 10 minutes" is computed by a streaming job in serving, while for training it is rebuilt with a SQL query from nightly snapshots. Production metrics are worse than offline. What is more reliable?

- [x] uk: Логувати ознаки в момент сервінгу й навчати на цих логах
  en: Log features at serving time and train on those logs
- [ ] uk: Додати до навчального набору більше історії, щоб згладити різницю
  en: Add more history to the training set to smooth out the difference
- [ ] uk: Округлити ознаку до цілих годин в обох шляхах, щоб значення збігались
  en: Round the feature to whole hours in both paths so the values match
- [ ] uk: Перейти на щоденне перенавчання, щоб модель звикла до онлайн-значень
  en: Switch to daily retraining so the model gets used to the online values

why.uk: Дві реалізації з різною свіжістю й подіями, що запізнюються, дають різні значення: модель вчиться на одних, а працює на інших. Логування саме тих ознак, які бачив сервінг («log and wait»), і join з labels прибирають skew ціною очікування, поки логи накопичаться.
why.en: Two implementations with different freshness and late-arriving events produce different values: the model learns on one and serves on the other. Logging the exact features serving saw ("log and wait") and joining them with labels removes the skew, at the cost of waiting for logs to accumulate.

#### 8

uk: Після зміни тарифів поведінка клієнтів різко змінилась. Перенавчання на всіх трьох роках історії майже не покращує модель. Що спробувати?
en: After a pricing change customer behaviour shifted sharply. Retraining on all three years of history barely improves the model. What do you try?

- [ ] uk: Додати ще більше старих даних, щоб модель стала стабільнішою до змін
  en: Add even more old data so the model becomes more stable against change
- [ ] uk: Відкотитися на модель, навчену ще до зміни тарифів, і чекати
  en: Roll back to the model trained before the pricing change and wait
- [x] uk: Свіже вікно або вага свіжих даних, валідація на найновішому періоді
  en: A recent window or recency weights, validated on the newest period
- [ ] uk: Перемішати всі роки й узяти випадковий train/test split для оцінки
  en: Shuffle all the years and take a random train/test split for evaluation

why.uk: Після зміни режиму старі дані описують старе P(Y|X) і тягнуть модель до нього. Sliding window або ваги за свіжістю підлаштовують модель під нову поведінку, а time-based holdout на останньому періоді показує, чи це допомагає; випадковий split змішав би епохи й приховав проблему.
why.en: After a regime change old data describes the old P(Y|X) and pulls the model toward it. A sliding window or recency weights fit the new behaviour, and a time-based holdout on the latest period shows whether it helps; a random split would mix eras and hide the problem.

#### 9

uk: Сервіс має 50 млн користувачів, щодня активні близько 2%, а персоналізація залежить від дій у поточній сесії. Команда пропонує нічний batch scoring усіх користувачів. Яке рішення краще?
en: A service has 50M users, about 2% active daily, and personalisation depends on actions in the current session. The team proposes nightly batch scoring of all users. Which design is better?

- [ ] uk: Batch для всіх: він завжди дешевший за online, бо GPU завантажені повністю
  en: Batch for everyone: it is always cheaper than online since GPUs are fully used
- [x] uk: Online inference з online features: batch марнує compute і не бачить сесії
  en: Online inference with online features: batch wastes compute, misses the session
- [ ] uk: Batch щогодини для всіх користувачів, щоб прогнози були достатньо свіжими
  en: Hourly batch for all users so that the predictions are fresh enough
- [ ] uk: Нічний batch для всіх і кеш, бо lookup швидший за будь-який online-виклик
  en: Nightly batch for all plus a cache, as a lookup beats any online model call

why.uk: Нічний batch оцінює 98% користувачів, які не прийдуть, і його прогнози не враховують дій у поточній сесії. Online inference оцінює лише активних у момент запиту зі свіжими ознаками; поширений і гібрид: заздалегідь пораховані кандидати плюс online re-ranking.
why.en: Nightly batch scores the 98% of users who will not show up, and its predictions cannot reflect actions in the current session. Online inference scores only active users at request time with fresh features; a hybrid of precomputed candidates plus online re-ranking is also common.

#### 10

uk: Canary нової моделі антифроду отримує 5% трафіку, а labels надходять лише через тижні. На чому будувати автоматичне рішення «розширювати чи відкочувати»?
en: A canary of a new anti-fraud model gets 5% of traffic, and labels arrive only weeks later. What do you base the automatic "expand or roll back" decision on?

- [ ] uk: Лише на офлайн-метриці кандидата на test set, порахованій до деплою
  en: Only on the candidate's offline test-set metric computed before deploy
- [ ] uk: На порівнянні canary з учорашніми метриками старої моделі на всьому трафіку
  en: On comparing the canary with yesterday's metrics of the old model on all traffic
- [x] uk: Помилки, latency, скори й частка блокувань проти baseline за той самий час
  en: Errors, latency, scores and block rate vs a baseline over the same window
- [ ] uk: Чекати на labels кілька тижнів, тримаючи canary на 5% увесь цей час
  en: Wait several weeks for labels, keeping the canary at 5% the whole time

why.uk: Без швидких labels canary оцінюють за швидкими сигналами: технічним станом, зсувом розподілу скорів і частки рішень (guardrails), порівнюючи з контрольною когортою за той самий період, щоб вплив часу доби й сезонності взаємно компенсувався. Якість на labels підтверджують пізніше.
why.en: Without fast labels a canary is judged on fast signals: technical health and shifts in score distribution and decision rates (guardrails), compared with a control cohort over the same period so time-of-day and seasonal effects cancel out. Quality on labels is confirmed later.

## Skill: model-monitoring

uk: Моніторинг моделей у production
en: Model monitoring in production
requires: ml-pipelines, sql-postgres

### Description

uk: Логування прогнозів і ознак у PostgreSQL з версією моделі та join з відкладеними labels; data drift, label shift і concept drift. Статистичні тести (KS, chi-squared) і PSI з їхніми пастками, перевірки якості даних, оцінка якості без labels, алерти й тригери перенавчання.
en: Logging predictions and features to PostgreSQL with the model version and joining them with delayed labels; data drift, label shift and concept drift. Statistical tests (KS, chi-squared) and PSI with their pitfalls, data quality checks, performance estimation without labels, alerts and retraining triggers.

### Sources

- [Evidently documentation](https://docs.evidentlyai.com/)
- [NannyML documentation](https://nannyml.readthedocs.io/en/stable/)
- [SciPy: scipy.stats.ks_2samp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html)
- [Rabanser et al.: Failing Loudly, detecting dataset shift](https://arxiv.org/abs/1810.11953)
- [Chip Huyen: Data distribution shifts and monitoring](https://huyenchip.com/2022/02/07/data-distribution-shifts-and-monitoring.html)
- [Google Research: The ML Test Score](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/)

### Tasks

- uk: Спроєктувати таблиці `predictions` (request_id, model_version, features JSONB, score, created_at) і `labels` у PostgreSQL, заповнити їх скриптом 10k прогнозів двох версій за 8 тижнів з labels для 80% і написати SQL, що виводить week, model_version, precision, recall при порозі score 0.5.
  en: Design `predictions` (request_id, model_version, features JSONB, score, created_at) and `labels` tables in PostgreSQL, fill them with a script of 10k predictions from two versions over 8 weeks with labels for 80%, and write SQL that outputs week, model_version, precision, recall at a 0.5 score threshold.
- uk: Реалізувати PSI для числової ознаки (біни за квантилями reference) і для категоріальної, порахувати його для reference проти останнього тижня і тестами перевірити: PSI ≈ 0 для двох вибірок з одного розподілу, PSI > 0.25 при зсуві на 1 std, нульовий бін не дає ділення на нуль.
  en: Implement PSI for a numeric feature (bins from reference quantiles) and for a categorical one, compute it for reference versus the last week, and verify with tests: PSI ≈ 0 for two samples from the same distribution, PSI > 0.25 for a 1-std shift, and an empty bin does not divide by zero.
- uk: Зсунути ознаку на 0,05 std і запустити `ks_2samp` на 1 тис. і на 1 млн рядків; показати, що на великій вибірці p-value мізерний навіть для неістотного зсуву.
  en: Shift a feature by 0.05 std and run `ks_2samp` on 1k and on 1M rows; show that on the large sample the p-value is tiny even for a negligible shift.
- uk: Описати схему Pandera (null rate, діапазони, допустимі категорії) і поставити її як перевірку перед batch scoring, що зупиняє job на зламаних даних.
  en: Define a Pandera schema (null rate, ranges, allowed categories) and put it in front of batch scoring as a check that stops the job on broken data.
- uk: Змоделювати concept drift (змінити правило таргету при незмінному розподілі ознак) і показати, що детектор drift входів його не бачить, а метрика на розміченій вибірці — бачить.
  en: Simulate concept drift (change the target rule while the feature distribution stays the same) and show that an input-drift detector misses it while a metric on a labelled sample catches it.
- uk: Налаштувати щоденний job, що пише метрики drift у PostgreSQL, і правило алерту (наприклад, PSI > 0,25 для однієї з топ-5 ознак три дні поспіль) з відправкою у webhook; на 5 днях синтетичних даних з дрейфом починаючи з 3-го дня показати, що webhook (наприклад, локальний echo-сервер) отримав рівно один алерт.
  en: Set up a daily job that writes drift metrics to PostgreSQL and an alert rule (for example, PSI > 0.25 for one of the top-5 features three days in a row) sent to a webhook; on 5 days of synthetic data with drift from day 3, show that the webhook (e.g. a local echo server) received exactly one alert.

### Project

uk: Сервіс моніторингу для моделі adult з проєкту ml-pipelines (або seeded-генератора зі scaffold), який наповнює скрипт: 10 тис. прогнозів від двох версій моделі за 8 тижнів, labels для 80%: (1) кожен прогноз логується в PostgreSQL з request_id, версією моделі, ознаками (JSONB) і score, а labels, що надходять пізніше, приєднуються за request_id; (2) щоденний job перевіряє якість даних схемою Pandera (зупиняється на зламаних даних), рахує PSI і KS для топ-5 ознак відносно reference і щотижневі precision/recall за порогу 0,5 на розмічених рядках та робить upsert усього в PostgreSQL; (3) звіт (Markdown або дашборд) показує для кожної версії моделі таблицю тиждень | PSI для кожної топ-ознаки | precision | recall, не змішуючи версії в одному ряді; (4) змодельований сценарій на 5 днів із drift від дня 3 надсилає рівно один алерт (PSI > 0,25 для топ-ознаки три дні поспіль) на webhook і один запит на перенавчання, а прогін із concept drift показує, що input drift його пропускає, а метрика на розміченій частині ловить; README містить таблицю по днях і алерти.
en: A monitoring service for the adult model from the ml-pipelines project (or the scaffold's seeded generator), fed by a script with 10k predictions from two model versions over 8 weeks and labels for 80%: (1) every prediction is logged to PostgreSQL with request_id, model version, features (JSONB) and score, and labels arriving later are joined by request_id; (2) a daily job checks data quality with a Pandera schema (stopping on broken data), computes PSI and KS for the top-5 features against the reference and weekly precision/recall at a 0.5 threshold on labelled rows, and upserts all of it into PostgreSQL; (3) a report (Markdown or a dashboard) shows per model version a table week | PSI per top feature | precision | recall, never mixing versions in one series; (4) a simulated 5-day scenario with drift from day 3 sends exactly one alert (PSI > 0.25 on a top feature three days in a row) to a webhook and one retraining request, and a concept-drift run shows input drift missing it while the labelled metric catches it; the README holds the day-by-day table and the alerts.

### Quiz: basic

#### 1

uk: Що таке data drift (covariate shift)?
en: What is data drift (covariate shift)?

- [ ] uk: Зміна звʼязку між ознаками й таргетом
  en: A change in the relationship between features and target
- [ ] uk: Поступова зміна ваг моделі в production
  en: A gradual change of model weights in production
- [x] uk: Зміна розподілу вхідних ознак P(X)
  en: A change in the distribution of input features P(X)
- [ ] uk: Зміна формату даних після оновлення upstream
  en: A change in data format after an upstream update

why.uk: При covariate shift змінюється, які входи надходять, а правило P(Y|X) лишається тим самим. Зміна звʼязку ознак і таргету — це concept drift, а зламаний формат — проблема якості даних.
why.en: Under covariate shift the inputs that arrive change, while the rule P(Y|X) stays the same. A change in the feature-target relationship is concept drift, and a broken format is a data quality problem.

#### 2

uk: Шахраї змінили тактику: ті самі значення ознак тепер частіше означають шахрайство. Як називається цей зсув?
en: Fraudsters changed tactics: the same feature values now more often mean fraud. What is this shift called?

- [x] Concept drift
- [ ] Covariate shift
- [ ] Training-serving skew
- [ ] Label leakage

why.uk: Змінилось P(Y|X): при тих самих входах правильна відповідь інша. Такий зсув часто не видно в розподілах ознак, лише в метриках на нових labels.
why.en: P(Y|X) changed: with the same inputs, the right answer is different. Such a shift is often invisible in feature distributions and only shows up in metrics on new labels.

#### 3

uk: Навіщо зберігати `model_version` разом з кожним прогнозом?
en: Why store `model_version` with every prediction?

- [ ] uk: Щоб модель могла автоматично донавчатися на власних прогнозах
  en: So the model can automatically fine-tune on its own predictions
- [x] uk: Щоб привʼязати метрики й інциденти до конкретної версії
  en: To tie metrics and incidents to a specific version
- [ ] uk: Бо PostgreSQL вимагає версію для JSONB-колонок
  en: Because PostgreSQL requires a version for JSONB columns
- [ ] uk: Щоб зменшити розмір таблиці прогнозів
  en: To reduce the size of the predictions table

why.uk: Після кожного релізу в production працює інша модель. Без версії неможливо порівняти якість версій, знайти, коли почалася деградація, і обґрунтувати відкат.
why.en: After every release a different model runs in production. Without the version you cannot compare versions, find when degradation started or justify a rollback.

#### 4

uk: Labels для кредитної моделі (дефолт) зʼявляються лише через 90 днів. Що моніторити до того?
en: Labels for a credit model (default) arrive only after 90 days. What do you monitor until then?

- [ ] uk: Нічого: без labels моніторинг не має сенсу
  en: Nothing: without labels monitoring is pointless
- [ ] uk: Лише training loss найостаннішого перенавчання моделі в pipeline
  en: Only the training loss of the most recent retraining run in the pipeline
- [ ] uk: Лише latency і кількість помилок 5xx сервісу в production
  en: Only the service's latency and 5xx error count in production
- [x] uk: Drift входів і прогнозів, якість даних, проксі-метрики
  en: Input drift, prediction shifts, data quality, proxies

why.uk: Поки labels немає, ранні сигнали — це зміни у входах і прогнозах, зламані дані та проксі (наприклад, ранні прострочки). Справжні метрики якості рахують, коли labels надійдуть.
why.en: Until labels exist, the early signals are changes in inputs and predictions, broken data and proxies (for example, early missed payments). Real quality metrics are computed once labels arrive.

#### 5

uk: PSI ознаки між reference і поточним тижнем дорівнює 0,32. Що це означає за поширеним емпіричним правилом?
en: A feature's PSI between reference and the current week is 0.32. What does it mean by the common rule of thumb?

- [ ] uk: Зсуву немає, бо значення менше за 0,5
  en: No shift, because the value is below 0.5
- [ ] uk: Модель точно втратила 32% якості
  en: The model has certainly lost 32% of its quality
- [x] uk: Суттєвий зсув розподілу, який варто дослідити
  en: A significant distribution shift worth investigating
- [ ] uk: Помилка розрахунку, бо PSI не буває більше 0,25
  en: A calculation error, since PSI cannot exceed 0.25

why.uk: Поширене правило: менше 0,1 — незначна зміна, 0,1–0,25 — помірна, понад 0,25 — суттєва. PSI описує зміну розподілу, а не втрату якості; вплив на метрики треба перевіряти окремо.
why.en: The common rule: below 0.1 is minor, 0.1 to 0.25 moderate, above 0.25 significant. PSI describes a distribution change, not lost quality; the effect on metrics must be checked separately.

#### 6

uk: Після релізу upstream-сервісу ознака `income` раптом на 40% складається з null. Що це і як мало б спіймати?
en: After an upstream release the `income` feature is suddenly 40% null. What is this, and what should have caught it?

- [x] uk: Проблема якості даних: перевірка null rate перед scoring
  en: A data quality problem: a null-rate check before scoring
- [ ] uk: Concept drift: щотижневе перенавчання моделі за розкладом
  en: Concept drift: scheduled weekly retraining of the model
- [ ] uk: Label shift: моніторинг частки позитивного класу
  en: Label shift: monitoring the positive-class rate
- [ ] uk: Звичайна сезонна зміна: алерт тут не потрібен
  en: Normal seasonal variation: no alert is needed here

why.uk: Різкий стрибок null після релізу — це баг у даних, а не зміна світу. Його ловлять схемні перевірки (null rate, типи, діапазони) і виправляють джерело; перенавчання на зламаних даних лише закріпить помилку.
why.en: A sudden jump in nulls after a release is a data bug, not a change in the world. Schema checks (null rate, types, ranges) catch it and the source gets fixed; retraining on broken data would only bake the error in.

#### 7

uk: У сезон грипу частка позитивних випадків подвоїлась, але симптоми хворих і здорових виглядають так само, як раніше. Який це зсув?
en: In flu season the share of positive cases doubled, but the symptoms of sick and healthy people look the same as before. What shift is this?

- [ ] Concept drift
- [x] Label shift
- [ ] Training-serving skew
- [ ] Data leakage

why.uk: Змінилось P(Y), а P(X|Y) лишилось тим самим — це label shift (prior shift). P(X) теж зсувається як наслідок, але причина в співвідношенні класів, і разом з ним змінюються precision при фіксованому порозі та калібрування.
why.en: P(Y) changed while P(X|Y) stayed the same: this is label shift (prior shift). P(X) shifts as a consequence, but the cause is the class mix, and precision at a fixed threshold and calibration change with it.

#### 8

uk: Яким тестом перевірити drift категоріальної ознаки `country` між reference і поточним тижнем?
en: Which test checks drift of the categorical feature `country` between reference and the current week?

- [ ] uk: Двовибірковий KS-тест на закодованих номерах категорій
  en: A two-sample KS test on the encoded category numbers
- [ ] uk: t-тест Стьюдента для середніх значень двох вибірок
  en: Student's t-test for the means of the two samples
- [ ] uk: Кореляція Пірсона між двома вибірками значень
  en: Pearson correlation between the two samples of values
- [x] uk: Chi-squared тест на частотах категорій
  en: A chi-squared test on category frequencies

why.uk: KS порівнює неперервні розподіли, а на довільних кодах категорій порядок не має сенсу. Chi-squared тест порівнює кількості по кожній категорії у двох періодах; PSI за категоріями — відповідна міра величини зсуву.
why.en: KS compares continuous distributions, and on arbitrary category codes the order means nothing. The chi-squared test compares the counts per category in two periods; PSI over categories is the matching effect-size measure.

#### 9

uk: Ваш код PSI повертає `inf` для однієї з ознак. Яка найімовірніша причина?
en: Your PSI code returns `inf` for one of the features. What is the most likely cause?

- [x] uk: У якомусь біні частка дорівнює нулю; додати малий epsilon
  en: Some bin has a zero share; add a small epsilon
- [ ] uk: Drift такий сильний, що модель уже точно непридатна
  en: The drift is so strong the model is surely unusable
- [ ] uk: PSI не можна рахувати для числових ознак, лише для категорій
  en: PSI cannot be computed for numeric features, only categories
- [ ] uk: Reference і поточна вибірки мають різну кількість рядків
  en: The reference and current samples have different row counts

why.uk: PSI = Σ (cur − ref) · ln(cur / ref), і порожній бін з будь-якого боку дає ln(0) або ділення на нуль. Реалізації обрізають частки знизу малим epsilon або обʼєднують рідкісні біни; різні розміри вибірок не заважають, бо беруться частки.
why.en: PSI = Σ (cur − ref) · ln(cur / ref), and an empty bin on either side gives ln(0) or division by zero. Implementations clip shares to a small epsilon or merge sparse bins; different sample sizes are fine because shares are used.

#### 10

uk: Чому корисно моніторити розподіл прогнозів (скорів) моделі, навіть коли labels ще немає?
en: Why is it useful to monitor the distribution of model predictions (scores) even before labels arrive?

- [ ] uk: Бо зміна розподілу скорів напряму дорівнює зміні accuracy моделі
  en: Because a change in the score distribution equals a change in accuracy
- [ ] uk: Бо після цього drift окремих ознак уже зовсім не треба моніторити
  en: Because then drift of individual features no longer needs monitoring
- [x] uk: Це дешевий сигнал, що відображає зсуви важливих для моделі ознак
  en: It is a cheap signal that reflects shifts in the features the model uses
- [ ] uk: Бо зсув скорів завжди означає concept drift, а не data drift
  en: Because a score shift always means concept drift, not data drift

why.uk: Скори агрегують усі входи з тією вагою, з якою їх використовує модель, тож зсув важливої ознаки там помітний, а шум у неважливих — ні. Але це не accuracy: при concept drift скори можуть лишатися тими самими, а якість падати.
why.en: Scores aggregate all inputs weighted by how the model uses them, so a shift in an important feature shows up there and noise in unimportant ones does not. But this is not accuracy: under concept drift the scores can stay the same while quality falls.

#### 11

uk: Загальний AUC моделі стабільний, але після запуску в новому регіоні скарги звідти зростають. Що показало б проблему?
en: The model's overall AUC is stable, but after launch in a new region complaints from there grow. What would reveal the problem?

- [ ] uk: Порахувати загальний AUC за довший період, щоб зменшити шум
  en: Compute the overall AUC over a longer period to reduce noise
- [ ] uk: Порівняти training loss останнього й попереднього перенавчань
  en: Compare the training loss of the last and previous retraining runs
- [ ] uk: Подивитися на latency і частку помилок 5xx у цьому регіоні
  en: Look at latency and the share of 5xx errors in that region
- [x] uk: Метрики окремо за сегментами, зокрема за регіоном
  en: Metrics computed per segment, including per region

why.uk: Малий сегмент майже не зсуває загальну метрику, тож може сильно деградувати під стабільним агрегатом. Розріз метрик за регіоном, пристроєм, типом клієнта і версією моделі виявляє такі збої.
why.en: A small segment barely moves the aggregate, so it can degrade badly under a stable overall metric. Slicing metrics by region, device, customer type and model version reveals such failures.

#### 12

uk: Чому для drift часто беруть Jensen-Shannon distance замість KL divergence?
en: Why is the Jensen-Shannon distance often used for drift instead of KL divergence?

- [ ] uk: JS рахується без бінінгу, тож не залежить від кількості бінів
  en: JS needs no binning, so it does not depend on the number of bins
- [x] uk: JS симетрична й обмежена, навіть коли в одному розподілі бін порожній
  en: JS is symmetric and bounded, even when one distribution has an empty bin
- [ ] uk: JS повертає p-value, який можна прямо порівняти з порогом 0,05
  en: JS returns a p-value that can be compared directly with the 0.05 threshold
- [ ] uk: JS враховує звʼязок ознаки з таргетом, а KL бачить лише саму ознаку
  en: JS accounts for the feature-target relation, while KL sees only the feature

why.uk: KL(P‖Q) несиметрична і стає нескінченною там, де Q має нульову масу, а P — ні. JS порівнює обидва розподіли з їхньою сумішшю, тому симетрична і обмежена (не більше 1 з логарифмом за основою 2), що спрощує вибір порогів; бінінг важливий для обох.
why.en: KL(P‖Q) is asymmetric and becomes infinite where Q has zero mass and P does not. JS compares both distributions with their mixture, so it is symmetric and bounded (at most 1 with base-2 logs), which makes thresholds easier to set; binning matters for both.

#### 13

uk: Reference для drift — дані за один понеділок, і щовихідних спрацьовує алерт на кількох ознаках. Що змінити?
en: The drift reference is data from one Monday, and every weekend an alert fires on several features. What do you change?

- [x] uk: Взяти reference, що охоплює весь тижневий цикл
  en: Use a reference that covers the full weekly cycle
- [ ] uk: Вимикати моніторинг на вихідні, коли трафіку менше
  en: Turn off monitoring at weekends, when traffic is lower
- [ ] uk: Навчити окрему модель лише на даних вихідних
  en: Train a separate model on weekend data only
- [ ] uk: Підвищити поріг PSI, доки алерти не припиняться
  en: Raise the PSI threshold until the alerts stop

why.uk: Тижнева сезонність — очікувана мінливість, а не drift, а порівняння вихідних з одним понеділком щотижня позначає її як drift. Reference за повний цикл (або порівняння з тим самим днем тижня) прибирає хибні тривоги, не засліплюючи моніторинг; підвищений поріг сховає й справжні зсуви.
why.en: Weekly seasonality is expected variation, not drift, and comparing a weekend with a single Monday flags it every week. A reference over a full cycle (or comparing with the same weekday) removes false alarms without blinding the monitor; a higher threshold would hide real shifts too.

#### 14

uk: Labels відтоку надходять через 30 днів після прогнозу. Дашборд рахує recall за прогнози останніх 7 днів, вважаючи відсутній label «не пішов». Що не так?
en: Churn labels arrive 30 days after a prediction. A dashboard computes recall over the last 7 days' predictions, treating a missing label as "did not churn". What is wrong?

- [ ] uk: Recall узагалі не можна рахувати для бінарної класифікації відтоку
  en: Recall cannot be computed for binary churn classification
- [ ] uk: Сім днів — замало рядків, треба брати останні 24 години
  en: Seven days are too few rows; use the last 24 hours instead
- [x] uk: Незрілі labels стали негативами; брати лише дозрілі когорти
  en: Immature labels count as negatives; use only matured cohorts
- [ ] uk: Відсутні labels треба заповнювати прогнозом самої моделі
  en: Missing labels should be filled with the model's own prediction

why.uk: Для свіжих прогнозів результат ще просто невідомий, тож майбутні клієнти, що підуть, рахуються як негативи, і метрика викривлена. Метрики рахують для кожної когорти прогнозів лише після закриття її вікна labels, а для свіжих когорт дивляться на проксі.
why.en: For recent predictions the outcome is simply not known yet, so future churners are counted as negatives and the metric is distorted. Metrics are computed per prediction cohort only after its label window closes, and fresh cohorts are watched through proxies.

#### 15

uk: Через годину після релізу v7 частка схвалених заявок впала вдвічі, а v6 тиждень працювала стабільно на такому самому трафіку. Що зробити насамперед?
en: An hour after releasing v7 the approval rate halved, while v6 ran stably for a week on the same traffic. What do you do first?

- [ ] uk: Терміново перенавчити v7 на даних за останню годину
  en: Urgently retrain v7 on the last hour of data
- [ ] uk: Підняти поріг алерту, бо це звичайний шум після релізу
  en: Raise the alert threshold, as this is normal post-release noise
- [ ] uk: Чекати на labels, щоб довести, що v7 справді гірша
  en: Wait for labels to prove that v7 is really worse
- [x] uk: Відкотитися на v6 через alias і розслідувати v7
  en: Roll back to v6 via the alias and investigate v7

why.uk: Різка зміна одразу після релізу вказує на сам реліз (баг, skew, зламаний артефакт), а не на зміну світу. Відкат — найшвидший безпечний крок, коли попередня версія відомо добра; перенавчання доречне, коли деградують усі версії на нових даних.
why.en: A sharp change right after a release points to the release itself (a bug, skew, a broken artifact), not to a change in the world. Rollback is the fastest safe step when the previous version is known to be good; retraining fits when all versions degrade on new data.

### Quiz: advanced

#### 1

uk: KS-тест на 2 млн рядків щодня позначає drift майже на всіх ознаках, і команда ігнорує алерти. Як виправити моніторинг?
en: A KS test on 2M rows flags drift on almost every feature daily, and the team ignores the alerts. How do you fix the monitoring?

- [ ] uk: Знизити поріг p-value з 0,05 до 0,01 і залишити решту налаштувань
  en: Lower the p-value threshold from 0.05 to 0.01 and keep all other settings
- [x] uk: Пороги на величину зсуву для ключових ознак, кілька днів поспіль
  en: Effect-size thresholds on key features, sustained over days
- [ ] uk: Автоматично перенавчати модель щоразу, коли статистичний тест показує drift
  en: Retrain the model automatically every time the test reports drift
- [ ] uk: Рахувати тест лише на 1% вибірки, щоб алертів стало значно менше
  en: Run the test on a 1% sample so there are fewer, less noisy alerts

why.uk: На мільйонах рядків тест визнає значущим навіть мізерний зсув, тож p-value відповідає на неправильне питання. Міри величини (PSI, Wasserstein) з порогами, пріоритет важливих ознак і вимога кількох днів поспіль дають алерти, на які варто реагувати.
why.en: On millions of rows a test declares even a tiny shift significant, so the p-value answers the wrong question. Effect-size measures (PSI, Wasserstein) with thresholds, priority for important features and a several-days-in-a-row rule give alerts worth acting on.

#### 2

uk: Drift виявлено на ознаці з низькою важливістю, а метрики на розміченій вибірці стабільні. Яка реакція доречна?
en: Drift is detected on a low-importance feature, and metrics on the labelled sample are stable. What is the appropriate response?

- [ ] uk: Терміново перенавчити й задеплоїти нову модель на свіжих даних
  en: Urgently retrain and deploy a new model on the freshest data
- [ ] uk: Видалити ознаку з моделі, щоб drift-алерт зник
  en: Drop the feature from the model so the drift alert goes away
- [ ] uk: Відкотити модель до попередньої версії
  en: Roll the model back to the previous version
- [x] uk: Зафіксувати і спостерігати, не перенавчаючи автоматично
  en: Record it and keep watching without automatic retraining

why.uk: Не кожен drift шкодить якості: ознака з малою вагою майже не впливає на прогнози. Реакцію пріоритезують за важливістю ознаки та впливом на метрики; перенавчання й відкат без причини додають ризику.
why.en: Not every drift hurts quality: a low-weight feature barely moves predictions. Prioritise the response by feature importance and impact on metrics; retraining or rolling back without cause adds risk.

#### 3

uk: Модель антифроду блокує підозрілі транзакції, тож для них ніколи не буває labels. Чим це загрожує і що робити?
en: An anti-fraud model blocks suspicious transactions, so they never get labels. What is the risk, and what do you do?

- [x] uk: Петля зворотного звʼязку: лишати малу випадкову частку без втручання моделі
  en: A feedback loop: leave a small random share untouched by the model
- [ ] uk: Ризику немає: заблоковані транзакції можна вважати шахрайськими без перевірки
  en: No risk: blocked transactions can be treated as fraud without review
- [ ] uk: Ризик лише для latency: блокування треба робити асинхронно
  en: The risk is only latency: blocking should be done asynchronously
- [ ] uk: Треба навчати модель лише на транзакціях, які вона пропустила
  en: Train the model only on the transactions it let through

why.uk: Labels є лише для того, що модель пропустила, тож метрики і наступні моделі упереджені її ж рішеннями. Невелика контрольна група без втручання (або ручна перевірка випадкових заблокованих) дає неупереджену оцінку ціною частини втрат.
why.en: Labels exist only for what the model let through, so metrics and the next models are biased by its own decisions. A small control group without intervention (or manual review of random blocked cases) gives an unbiased estimate at the cost of some losses.

#### 4

uk: Ви оцінюєте якість без labels методом CBPE з NannyML. Коли ця оцінка ненадійна?
en: You estimate performance without labels using NannyML's CBPE. When is this estimate unreliable?

- [ ] uk: Коли змінився лише розподіл вхідних ознак
  en: When only the input feature distribution has changed
- [ ] uk: Коли модель повертає ймовірності, а не класи
  en: When the model returns probabilities rather than classes
- [ ] uk: Коли reference-період містить більше 10 тис. рядків даних
  en: When the reference period has more than 10k rows of data
- [x] uk: При concept drift або погано відкаліброваних ймовірностях
  en: Under concept drift or with poorly calibrated probabilities

why.uk: CBPE виводить очікувані метрики з ймовірностей моделі, тож припускає, що вони відкалібровані, а P(Y|X) не змінилось. Чистий covariate shift він якраз і покриває; concept drift такий метод не бачить.
why.en: CBPE derives expected metrics from the model's probabilities, so it assumes they are calibrated and that P(Y|X) has not changed. Pure covariate shift is exactly what it handles; concept drift is invisible to such a method.

#### 5

uk: Модель рекомендацій оптимізують і моніторять за CTR як проксі утримання. Після релізу CTR зріс на 8%, а 30-денне утримання впало. Що пішло не так і як моніторити?
en: A recommendation model is optimised and monitored on CTR as a proxy for retention. After a release CTR rose 8%, while 30-day retention fell. What went wrong, and how should you monitor?

- [x] uk: Проксі розійшовся з ціллю; стежити ще й за guardrails і цільовою метрикою
  en: The proxy diverged from the goal; also track guardrails and the target metric
- [ ] uk: CTR зріс, тож модель краща, а падіння утримання — просто випадковий збіг
  en: CTR rose, so the model is better; the retention drop is just a coincidence
- [ ] uk: Перейти з CTR на час на сторінці, бо він завжди корелює з утриманням
  en: Switch from CTR to time on page, as it always correlates with retention
- [ ] uk: Повністю відмовитись від проксі й чекати 30 днів перед кожним рішенням
  en: Drop proxies entirely and wait 30 days before every single decision

why.uk: Проксі корисний, лише поки корелює з ціллю, а його оптимізація може цей звʼязок зламати (clickbait додає кліків, а не цінності). Проксі лишають заради швидкості, але стежать і за guardrails та відкладеною цільовою метрикою й періодично перевіряють, що проксі досі її відстежує.
why.en: A proxy is useful only while it correlates with the goal, and optimising it can break that link (clickbait adds clicks, not value). Keep the proxy for speed, but also watch guardrails and the delayed target metric, and periodically check that the proxy still tracks it.

#### 6

uk: Univariate-тести не бачать drift на жодній ознаці, але змінилось поєднання ознак: стало багато молодих клієнтів з високим доходом. Як виявити такий зсув без labels?
en: Univariate tests show no drift on any feature, but the combination of features changed: there are now many young customers with high income. How do you detect such a shift without labels?

- [ ] uk: Знижувати пороги univariate-тестів, доки вони нарешті не спрацюють
  en: Lower the univariate test thresholds until they finally fire
- [ ] uk: Порахувати PSI для кожної ознаки окремо на значно більшій вибірці даних
  en: Compute PSI for each feature separately on a much bigger sample of data
- [x] uk: Domain classifier між reference і поточними даними: AUC помітно > 0,5 — drift
  en: A domain classifier, reference vs current data: AUC well above 0.5 is drift
- [ ] uk: Ніяк: без labels зміну сумісного розподілу ознак виявити неможливо
  en: There is no way: a joint distribution change cannot be seen without labels

why.uk: Маргінальні тести дивляться на кожну ознаку окремо й пропускають зміни кореляцій. Класифікатор, навчений відрізняти рядки reference від поточних (або помилка PCA-реконструкції, як у NannyML), бачить сумісний розподіл: якщо він їх розрізняє, P(X) змінилось, а його важливі ознаки вказують на причину.
why.en: Marginal tests look at each feature alone and miss changes in correlations. A classifier trained to tell reference rows from current ones (or PCA reconstruction error, as in NannyML) sees the joint distribution: if it can tell them apart, P(X) has changed, and its important features point to the cause.

#### 7

uk: Моніторинг щодня перевіряє 200 ознак, кожну з хибнопозитивною частотою 5%. Чого очікувати і як побудувати алерти?
en: Monitoring tests 200 features daily, each with a 5% false-positive rate. What do you expect, and how do you design the alerts?

- [ ] uk: Близько одного хибного алерту на тиждень, тож нічого міняти не треба
  en: About one false alert a week, so nothing needs to change
- [x] uk: Близько 10 хибних алертів щодня; пейджити за скорами й топ-ознаками
  en: About 10 false alerts a day; page only on scores and top features
- [ ] uk: Хибних алертів не буде, бо кожен тест уже має поріг 5%
  en: There will be no false alerts, as each test already has a 5% threshold
- [ ] uk: Близько 10 хибних алертів щодня; перенавчати модель на кожен
  en: About 10 false alerts a day; retrain the model on each of them

why.uk: 200 × 0,05 = 10 очікуваних хибних спрацювань щодня навіть без жодного drift, і команда швидко вчиться ігнорувати алерти. Пейджать лише за тим, що впливає на рішення (розподіл скорів, ключові ознаки, якість даних, стійкість зсуву), решта йде в дашборд або з поправкою на множинні порівняння.
why.en: 200 × 0.05 = 10 expected false positives a day even with no drift, and the team soon learns to ignore alerts. Page only on what affects decisions (score distribution, key features, data quality, persistence), and send the rest to a dashboard or correct for multiple comparisons.

#### 8

uk: Recall моделі v5 поступово падає три тижні. Ви оцінили попередню v4 на тих самих свіжих розмічених даних — вона так само погана. Що робити?
en: The recall of model v5 has been falling gradually for three weeks. You evaluated the previous v4 on the same fresh labelled data, and it is just as bad. What do you do?

- [ ] uk: Відкотитися на v4, бо попередня версія завжди безпечніша за нову
  en: Roll back to v4, because the previous version is always safer than a new one
- [ ] uk: Нічого не робити, доки падіння recall не перевищить 50%
  en: Do nothing until the recall drop exceeds 50%
- [ ] uk: Зробити drift-алерти чутливішими, щоб раніше помічати таке падіння
  en: Make the drift alerts more sensitive to notice such a drop earlier
- [x] uk: Схоже на concept drift: перенавчити на свіжих даних через gate
  en: Likely concept drift: retrain on fresh data and pass the gate

why.uk: Коли обидві версії однаково деградують на свіжих даних, змінився світ, а не реліз, тож відкат не допоможе. Ліки — перенавчання на свіжих розмічених даних (після перевірки їхньої якості) зі звичайним gate; відкат — для регресій, повʼязаних з релізом.
why.en: When both versions degrade equally on fresh data, the world changed rather than the release, so rollback does not help. The remedy is retraining on recent labelled data (after checking its quality) with the usual gate; rollback is for regressions tied to a release.

#### 9

uk: Частка шахрайства в трафіку впала вдвічі, а P(X|Y) і модель не змінились. Що станеться з precision і recall при тому самому порозі?
en: The fraud share in traffic halved, while P(X|Y) and the model stayed the same. What happens to precision and recall at the same threshold?

- [x] uk: Recall не зміниться, precision впаде
  en: Recall stays the same, precision drops
- [ ] uk: Обидві метрики лишаться без змін
  en: Both metrics stay exactly the same
- [ ] uk: Recall впаде, precision не зміниться
  en: Recall drops, precision stays the same
- [ ] uk: Обидві метрики впадуть приблизно вдвічі
  en: Both metrics drop by about half

why.uk: Recall (TPR) залежить лише від того, як модель оцінює шахрайські випадки, P(X|Y=1), а частка хибнопозитивних — лише від P(X|Y=0). Precision = π·TPR / (π·TPR + (1−π)·FPR) падає разом з часткою шахрайства π, тож та сама модель виглядає гіршою без жодних змін у ній.
why.en: Recall (TPR) depends only on how fraud cases are scored, P(X|Y=1), and the false-positive rate only on P(X|Y=0). Precision = π·TPR / (π·TPR + (1−π)·FPR) falls as the fraud share π falls, so the same model looks worse without any change in it.

#### 10

uk: Дашборд показує recall для 300 сегментів, і щодня кілька з них «падають» на 20%, а наступного дня відновлюються. Що змінити?
en: A dashboard shows recall for 300 segments, and every day a few of them "drop" by 20% and recover the next day. What do you change?

- [ ] uk: Алертити на кожне падіння, бо проблеми в сегментах найважливіші
  en: Alert on every drop, because segment-level problems matter the most
- [ ] uk: Прибрати сегменти й лишити тільки загальну метрику моделі
  en: Remove the segments and keep only the model's overall metric
- [x] uk: Довірчі інтервали, мінімальний розмір сегмента і довше вікно
  en: Confidence intervals, a minimum segment size and a longer window
- [ ] uk: Навчати окрему модель для кожного сегмента, що впав нижче цілі
  en: Train a separate model for each segment that dropped below target

why.uk: У малому сегменті recall рахують за кількома позитивами, тож коливання на 20% часто є шумом, а серед 300 сегментів якісь коливаються щодня. Показують інтервали, алертять лише для сегментів з достатньою кількістю позитивів і на довшому вікні, зберігаючи розрізи для справжніх збоїв.
why.en: In a small segment recall is computed over a handful of positives, so a 20% swing is often noise, and among 300 segments some swing every day. Show intervals and alert only for segments with enough positives over a longer window, while keeping slices for real failures.
