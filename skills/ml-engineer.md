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

- uk: Реалізувати логістичну регресію на тензорах з `requires_grad=True`, викликати `backward()` і звірити градієнт з аналітичною формулою.
  en: Implement logistic regression on tensors with `requires_grad=True`, call `backward()` and check the gradient against the analytic formula.
- uk: Написати власний `Dataset` для табличного CSV і `DataLoader` з `batch_size` та `shuffle`; заміряти час епохи при `num_workers` 0 і 4.
  en: Write a custom `Dataset` for a tabular CSV and a `DataLoader` with `batch_size` and `shuffle`; measure epoch time with `num_workers` 0 and 4.
- uk: Описати MLP як `nn.Module` і написати training loop з `model.train()`/`model.eval()`, валідацією під `torch.no_grad()` та early stopping за validation loss.
  en: Define an MLP as an `nn.Module` and write a training loop with `model.train()`/`model.eval()`, validation under `torch.no_grad()` and early stopping on validation loss.
- uk: Перед повним навчанням перенавчити модель на одному batch майже до нульового loss і записати, які баги ловить така перевірка.
  en: Before full training, overfit the model on a single batch to near-zero loss and write down which bugs this check catches.
- uk: Зберігати checkpoint (`state_dict` моделі й optimizer, епоха) і показати, що відновлене навчання з фіксованими seeds дає ту саму криву loss, що й безперервне.
  en: Save a checkpoint (model and optimizer `state_dict`, epoch) and show that resumed training with fixed seeds gives the same loss curve as an uninterrupted run.
- uk: Увімкнути AMP на GPU (`torch.autocast` з bf16 або fp16 з `GradScaler`) і порівняти час епохи, `torch.cuda.max_memory_allocated()` та фінальну метрику.
  en: Enable AMP on a GPU (`torch.autocast` with bf16, or fp16 with `GradScaler`) and compare epoch time, `torch.cuda.max_memory_allocated()` and the final metric.

### Project

uk: Класифікатор (табличний або текстовий) на PyTorch з відтворюваним навчанням: (1) скрипт навчання з конфігом запускається на CPU і GPU без змін коду; (2) checkpoint щоепохи, і відновлений запуск дає ті самі метрики в межах допуску; (3) метрики на test set порівняні з baseline на scikit-learn у README; (4) функція inference завантажує ваги з `weights_only=True` і покрита тестом на фіксованому вході.
en: A classifier (tabular or text) in PyTorch with reproducible training: (1) the training script runs from a config on CPU and GPU without code changes; (2) a checkpoint is saved every epoch, and a resumed run gives the same metrics within tolerance; (3) test-set metrics are compared with a scikit-learn baseline in the README; (4) the inference function loads weights with `weights_only=True` and is covered by a test on a fixed input.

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

- uk: Зібрати `ColumnTransformer` з гілками для числових (imputer, scaler) і категоріальних ознак (`OneHotEncoder(handle_unknown="ignore")`) і перевірити, що нова категорія на inference не ламає модель.
  en: Build a `ColumnTransformer` with numeric (imputer, scaler) and categorical (`OneHotEncoder(handle_unknown="ignore")`) branches and check that an unseen category at inference does not break the model.
- uk: Навчити `HistGradientBoostingClassifier` і LightGBM або XGBoost з early stopping на validation і порівняти метрику та час навчання з логістичною регресією.
  en: Train `HistGradientBoostingClassifier` and LightGBM or XGBoost with early stopping on validation and compare the metric and training time with logistic regression.
- uk: На даних, де один клієнт має багато рядків, порівняти оцінки `KFold` і `GroupKFold` за `customer_id` і пояснити різницю.
  en: On data where one customer has many rows, compare `KFold` and `GroupKFold` by `customer_id` scores and explain the difference.
- uk: Закодувати ознаку з високою кардинальністю наївним середнім таргету на всьому train і через `TargetEncoder` у pipeline; порівняти CV-оцінки з оцінкою на holdout.
  en: Encode a high-cardinality feature with a naive target mean over the whole train set and with `TargetEncoder` inside the pipeline; compare CV scores with the holdout score.
- uk: Побудувати calibration curve через `CalibrationDisplay` до і після `CalibratedClassifierCV` та порахувати Brier score.
  en: Plot a calibration curve with `CalibrationDisplay` before and after `CalibratedClassifierCV` and compute the Brier score.
- uk: Порахувати permutation importance на validation і порівняти з вбудованою impurity importance; пояснити розбіжність для ознаки, схожої на ID.
  en: Compute permutation importance on validation and compare it with the built-in impurity importance; explain the mismatch for an ID-like feature.

### Project

uk: Модель скорингу (відтік або кредитний ризик) на табличних даних: (1) препроцесинг і модель — один sklearn `Pipeline`, збережений як один артефакт; (2) стратегія CV (групи або час) обґрунтована в README, а оцінка на відкладеному періоді наведена поруч із CV; (3) модель порівняна з логістичною регресією з bootstrap-інтервалом для метрики; (4) ймовірності відкалібровані (Brier score і calibration plot), топ-ознаки пояснені через permutation importance.
en: A scoring model (churn or credit risk) on tabular data: (1) preprocessing and model are one sklearn `Pipeline` saved as one artifact; (2) the CV strategy (groups or time) is justified in the README, and the score on a held-out period is reported next to CV; (3) the model is compared with logistic regression with a bootstrap interval for the metric; (4) probabilities are calibrated (Brier score and calibration plot), and the top features are explained with permutation importance.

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

- uk: Підняти MLflow tracking server з PostgreSQL як backend store і окремим artifact store; залогувати параметри, метрики по епохах і графік як артефакт.
  en: Run an MLflow tracking server with PostgreSQL as the backend store and a separate artifact store; log parameters, per-epoch metrics and a plot as an artifact.
- uk: Увімкнути `mlflow.autolog()` для sklearn-моделі, порівняти з ручним логуванням і додати тегами git commit та хеш датасету.
  en: Turn on `mlflow.autolog()` for an sklearn model, compare it with manual logging and add the git commit and dataset hash as tags.
- uk: Запустити Optuna study на 50 trials з `MedianPruner`, логувати кожен trial як nested run і відтворити найкращий trial із залогованих параметрів.
  en: Run an Optuna study of 50 trials with a `MedianPruner`, log each trial as a nested run and reproduce the best trial from its logged parameters.
- uk: Версіонувати датасет через DVC (`dvc add`, remote), змінити дані і показати, що `git checkout` разом із `dvc checkout` повертає точну стару версію.
  en: Version a dataset with DVC (`dvc add`, a remote), change the data and show that `git checkout` plus `dvc checkout` restores the exact old version.
- uk: Зареєструвати модель із signature та input example, призначити alias `champion` і завантажити її в окремому скрипті через `models:/<name>@champion`.
  en: Register a model with a signature and an input example, assign the `champion` alias and load it in a separate script via `models:/<name>@champion`.
- uk: Написати скрипт на `MlflowClient`, який порівнює метрики кандидата з поточним `champion` і переносить alias лише при перевазі понад заданий поріг.
  en: Write an `MlflowClient` script that compares a candidate's metrics with the current `champion` and moves the alias only if it wins by more than a set margin.
- uk: Залогувати той самий експеримент паралельно в MLflow і Weights & Biases (`wandb.init`, `wandb.log`, артефакти), запустити W&B sweep на 20 runs і порівняти зручність аналізу, self-hosting і вартість для команди.
  en: Log the same experiment to both MLflow and Weights & Biases (`wandb.init`, `wandb.log`, artifacts), run a W&B sweep of 20 runs, and compare ease of analysis, self-hosting and cost for a team.

### Project

uk: Платформа експериментів для командного проєкту: (1) кожен запуск логує параметри, метрики, git commit, версію даних (DVC) і середовище; (2) будь-яку зареєстровану версію моделі можна перенавчити із залогованої інформації з метриками в межах допуску; (3) hyperparameter search на 30+ trials, порівняння в MLflow UI з графіком у README; (4) сервінг завантажує модель лише за alias, і перемикання alias змінює модель без деплою коду.
en: An experiment platform for a team project: (1) every run logs parameters, metrics, the git commit, the data version (DVC) and the environment; (2) any registered model version can be retrained from the logged information with metrics within tolerance; (3) a hyperparameter search of 30+ trials, compared in the MLflow UI with a chart in the README; (4) serving loads the model only by alias, and switching the alias changes the model without a code deploy.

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

- uk: Описати pipeline у `dvc.yaml` зі стадіями prepare, train, evaluate (deps, outs, params, metrics) і показати, що `dvc repro` перезапускає лише змінені стадії.
  en: Describe a pipeline in `dvc.yaml` with prepare, train and evaluate stages (deps, outs, params, metrics) and show that `dvc repro` reruns only the changed stages.
- uk: Переписати той самий pipeline як Prefect flow з tasks, retries на кроці ingest і параметром діапазону дат; запустити за розкладом.
  en: Rewrite the same pipeline as a Prefect flow with tasks, retries on the ingest step and a date-range parameter; run it on a schedule.
- uk: Додати крок evaluation gate: реєструвати модель, лише якщо вона краща за champion на фіксованому eval-наборі і жоден сегмент не просів більше ніж на заданий поріг.
  en: Add an evaluation gate step: register the model only if it beats the champion on a fixed eval set and no segment drops by more than a set threshold.
- uk: Зібрати Docker-образ batch scoring job, що завантажує модель за alias, оцінює таблицю в PostgreSQL і пише прогнози з `model_version` через upsert, щоб повторний запуск за ту саму дату не дублював рядки.
  en: Build a Docker image for a batch scoring job that loads the model by alias, scores a PostgreSQL table and writes predictions with `model_version` via upsert, so a rerun for the same date creates no duplicate rows.
- uk: Обгорнути модель у FastAPI endpoint, що використовує той самий код препроцесингу, що й навчання, і написати тест: online і batch прогнози для тих самих 100 рядків збігаються.
  en: Wrap the model in a FastAPI endpoint that reuses the exact preprocessing code from training, and write a test that online and batch predictions for the same 100 rows match.
- uk: Зібрати навчальний набір через point-in-time join ознак за часом події (Feast або SQL) і показати, як наївний join з останнім значенням ознаки протікає з майбутнього.
  en: Build a training set with a point-in-time join of features by event time (Feast or SQL) and show how a naive join on the latest feature value leaks the future.

### Project

uk: Наскрізний pipeline перенавчання: (1) одна команда або запуск за розкладом виконує ingest → validate → train → evaluate → register, і кожен крок idempotent та перезапускається окремо; (2) модель реєструється лише після проходження gate проти champion, інакше pipeline завершується явним звітом; (3) batch scoring job у Docker пише прогнози з версією моделі в PostgreSQL; (4) тест підтверджує, що препроцесинг навчання й сервінгу дає ідентичні ознаки.
en: An end-to-end retraining pipeline: (1) one command or a scheduled run executes ingest → validate → train → evaluate → register, and every step is idempotent and can be rerun on its own; (2) the model is registered only after passing a gate against the champion, otherwise the pipeline ends with an explicit report; (3) a batch scoring job in Docker writes predictions with the model version to PostgreSQL; (4) a test confirms that training and serving preprocessing produce identical features.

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

- uk: Спроєктувати таблиці `predictions` (request_id, model_version, features JSONB, score, created_at) і `labels` у PostgreSQL та написати SQL, що рахує щотижневі precision і recall для кожної версії моделі після надходження labels.
  en: Design `predictions` (request_id, model_version, features JSONB, score, created_at) and `labels` tables in PostgreSQL and write SQL that computes weekly precision and recall per model version once labels arrive.
- uk: Реалізувати PSI для числової ознаки (біни за квантилями reference) і для категоріальної та порахувати його для reference проти останнього тижня.
  en: Implement PSI for a numeric feature (bins from reference quantiles) and for a categorical one, and compute it for reference versus the last week.
- uk: Зсунути ознаку на 0,05 std і запустити `ks_2samp` на 1 тис. і на 1 млн рядків; показати, що на великій вибірці p-value мізерний навіть для неістотного зсуву.
  en: Shift a feature by 0.05 std and run `ks_2samp` on 1k and on 1M rows; show that on the large sample the p-value is tiny even for a negligible shift.
- uk: Описати схему Pandera (null rate, діапазони, допустимі категорії) і поставити її як перевірку перед batch scoring, що зупиняє job на зламаних даних.
  en: Define a Pandera schema (null rate, ranges, allowed categories) and put it in front of batch scoring as a check that stops the job on broken data.
- uk: Змоделювати concept drift (змінити правило таргету при незмінному розподілі ознак) і показати, що детектор drift входів його не бачить, а метрика на розміченій вибірці — бачить.
  en: Simulate concept drift (change the target rule while the feature distribution stays the same) and show that an input-drift detector misses it while a metric on a labelled sample catches it.
- uk: Налаштувати щоденний job, що пише метрики drift у PostgreSQL, і правило алерту (наприклад, PSI > 0,25 для однієї з топ-5 ознак три дні поспіль) з відправкою у webhook.
  en: Set up a daily job that writes drift metrics to PostgreSQL and an alert rule (for example, PSI > 0.25 for one of the top-5 features three days in a row) sent to a webhook.

### Project

uk: Сервіс моніторингу для моделі з pipeline: (1) кожен прогноз логується з версією моделі та ознаками, а labels приєднуються, щойно надходять; (2) щоденний job рахує drift для топ-ознак, перевірки якості даних і метрики на розміченій частині та зберігає все в PostgreSQL; (3) дашборд або звіт показує тренди окремо для кожної версії моделі; (4) змодельований сценарій drift запускає алерт і перенавчання, що задокументовано в README.
en: A monitoring service for the pipeline's model: (1) every prediction is logged with the model version and features, and labels are joined as they arrive; (2) a daily job computes drift for the top features, data quality checks and metrics on the labelled part and stores everything in PostgreSQL; (3) a dashboard or report shows trends per model version; (4) a simulated drift scenario triggers an alert and retraining, documented in the README.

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
