# AI Product Engineer

uk: AI Product Engineer
en: AI Product Engineer
order: 13

## Summary

uk: Доводить AI-фічі від ідеї до production з продуктовим мисленням: перевіряє, чи AI взагалі потрібен, проєктує UX для ймовірнісних відповідей і вимірює, чи фіча реально допомагає користувачам. Відповідає за те, щоб фіча мала зрозумілі критерії успіху, чесний інтерфейс, метрики впливу та позитивну unit economics.
en: Takes AI features from idea to production with product judgement: checks whether AI is needed at all, designs UX for probabilistic output and measures whether the feature actually helps users. Owns clear success criteria, an honest interface, impact metrics and positive unit economics for the feature.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 2 | 3 |
| backend-api | 3 | 4 |
| sql-postgres | 2 | 3 |
| llm-basics | 2 | 3 |
| llm-apis | 3 | 4 |
| prompt-engineering | 3 | 4 |
| structured-output | 2 | 3 |
| llm-reliability | 2 | 3 |
| llm-cost-latency | 2 | 3 |
| rag-pipelines | 1 | 2 |
| eval-design | 2 | 3 |
| online-eval | 2 | 3 |
| ai-product-discovery | 3 | 4 |
| ai-ux | 3 | 4 |
| ai-product-metrics | 2 | 4 |
| ai-unit-economics | 2 | 4 |
| llm-observability | 1 | 2 |
| llm-data-privacy | 1 | 2 |
| prompt-injection | 1 | 2 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: ai-product-discovery

uk: AI product discovery
en: AI product discovery
requires: llm-basics

### Description

uk: Рішення, чи потрібен AI для задачі, або вистачить правил, пошуку чи звичайної форми; ціна помилок (false positives проти false negatives) і вибір між augmentation та automation. Обмежені в часі feasibility spikes на реальних даних, Wizard-of-Oz прототипи, критерії успіху та kill criteria, зафіксовані до початку розробки.
en: Deciding whether a task needs AI at all or whether rules, search or a plain form will do; the cost of errors (false positives versus false negatives) and choosing between augmentation and automation. Time-boxed feasibility spikes on real data, Wizard-of-Oz prototypes, and success and kill criteria fixed before building starts.

### Sources

- [Google PAIR Guidebook: User Needs + Defining Success](https://pair.withgoogle.com/chapter/user-needs/)
- [Google: Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml)
- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [What We Learned from a Year of Building with LLMs](https://applied-llms.org/)
- [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)

### Tasks

- uk: Для 5 ідей (з власної роботи або: автокатегоризація витрат, чернетки відповідей підтримки, пошук дублікатів tickets, нормалізація адрес, SQL з природної мови) заповнити таблицю: неAI-альтернатива, ціна помилки, наявність даних, вердикт; хоча б для однієї обґрунтовано відмовитися від AI.
  en: For 5 ideas (your own, or: expense auto-categorisation, support reply drafts, duplicate ticket detection, address normalisation, SQL from natural language) fill a table: non-AI alternative, cost of an error, data availability, verdict; justify dropping AI for at least one.
- uk: Для однієї ідеї з Task 1, лишеної з AI, скласти таблицю 2×2 (FP / FN з наслідками для користувача) і записати рішення одним абзацом: precision чи recall, і чи фіча пропонує, чи діє сама.
  en: For one Task 1 idea kept with AI, build a 2×2 table (FP / FN with user consequences) and write a one-paragraph decision: precision or recall, and suggest or act.
- uk: Для ідеї з Task 2 взяти 50 прикладів (власні дані або набір Bitext customer-support з Hugging Face), розмітити очікуваний результат і за 3–4 години прогнати базовий prompt на двох моделях (дешевій і сильній); вивести pass rate кожної і таблицю категорій провалів з кількістю. (Платний API, < $0.5.)
  en: For the Task 2 idea take 50 examples (your own data or the Bitext customer-support dataset on Hugging Face), label the expected result and in 3–4 hours run a baseline prompt on two models (cheap and strong); print each model's pass rate and a table of failure categories with counts. (Paid API, < $0.5.)
- uk: До початку розробки записати критерії успіху з числами (якість на розміченому наборі, p95 latency, стеля вартості задачі) і kill criteria — результат, за якого проєкт зупиняють або змінюють.
  en: Before building, write success criteria with numbers (quality on the labelled set, p95 latency, a ceiling on cost per task) and kill criteria: the result at which the project is stopped or reshaped.
- uk: Провести Wizard-of-Oz тест з 3–5 колегами чи знайомими: ти вручну готуєш «AI-результат» для фічі з Task 2 на їхніх реальних прикладах і записуєш таблицю: користувач, чи використав результат, що змінив, скільки часу заощадив за його словами.
  en: Run a Wizard-of-Oz test with 3–5 colleagues or friends: you hand-prepare the "AI output" for the Task 2 feature on their real examples and record a table: user, used it or not, what they changed, time saved in their words.
- uk: Написати однесторінковий brief фічі з Task 2 (проблема, неAI-базова лінія, патерн взаємодії, ризики, метрики запуску, план rollout), дати на review колезі або LLM з чеклистом цих 6 розділів і додати в кінець список зауважень і що змінено.
  en: Write a one-page brief for the Task 2 feature (problem, non-AI baseline, interaction pattern, risks, launch metrics, rollout plan), get it reviewed by a colleague or an LLM with a checklist of these 6 sections, and append the comments and what changed.

### Project

uk: Discovery-досьє для однієї AI-фічі, наприклад маршрутизації звернень за категорією на Bitext customer-support dataset (або вашої фічі з власними даними): (1) таблиця порівняння неAI-базової лінії (правила або пошук) і моделі на тих самих 100+ розмічених прикладах: pass rate, precision і recall для кожної мітки; (2) результати spike на двох і більше моделях (дешевій і сильній): pass rate, p95 latency, вартість задачі й таблиця таксономії провалів з кількостями; (3) критерії успіху та kill criteria з числами для якості, latency і вартості задачі, зафіксовані з датою до розробки; (4) рішення go/no-go з патерном взаємодії (augmentation чи automation), обґрунтованим таблицею ціни помилок FP/FN. (Платний API, < $1.)
en: A discovery dossier for one AI feature, for example routing support tickets by category on the Bitext customer-support dataset (or your own feature with its own data): (1) a table comparing a non-AI baseline (rules or search) and the model on the same 100+ labelled examples: pass rate, per-label precision and recall; (2) spike results on two or more models (one cheap, one strong): pass rate, p95 latency, cost per task and a failure taxonomy table with counts; (3) success and kill criteria with numbers for quality, latency and cost per task, fixed with a date before building; (4) a go/no-go decision with an interaction pattern (augmentation or automation) justified by the FP/FN error-cost table. (Paid API, < $1.)

### Quiz: basic

#### 1

uk: Яка ситуація найбільше вказує на те, що LLM тут не потрібна?
en: Which situation most strongly suggests an LLM is not the right tool?

- [ ] uk: Вхід — вільний текст з дуже різними формулюваннями та помилками
  en: The input is free text with widely varying phrasing and typos
- [ ] uk: Користувачі пишуть запити кількома мовами
  en: Users write their requests in several languages
- [x] uk: Рішення повністю описують фіксовані правила, і воно має бути точним
  en: Fixed rules fully describe the decision, and it must be exact
- [ ] uk: Результат — короткий підсумок довгого, слабко структурованого документа
  en: The output is a short summary of a long, loosely structured document

why.uk: Якщо логіку можна точно виразити правилами, код дешевший, швидший, детермінований і легко тестується. LLM виправдана там, де вхід неструктурований і правила не масштабуються.
why.en: If the logic can be expressed exactly as rules, code is cheaper, faster, deterministic and easy to test. An LLM earns its place where input is unstructured and rules do not scale.

#### 2

uk: Що радить правило №1 з Google «Rules of Machine Learning»?
en: What does rule #1 of Google's "Rules of Machine Learning" advise?

- [x] uk: Не боятися запускати продукт без machine learning
  en: Do not be afraid to launch a product without machine learning
- [ ] uk: Не запускати продукт без офлайн-оцінки моделі
  en: Do not launch a product without an offline model evaluation
- [ ] uk: Починати з найпотужнішої моделі, а потім спрощувати
  en: Start with the most powerful model, then simplify
- [ ] uk: Збирати дані щонайменше рік до вибору моделі
  en: Collect data for at least a year before choosing a model

why.uk: Простий евристичний підхід дає продукт, дані та базову лінію, з якою потім порівнюють ML. ML додають, коли евристики перестають справлятися.
why.en: A simple heuristic gets you a product, data and a baseline to compare ML against later. ML is added once the heuristics stop coping.

#### 3

uk: Коли краще обрати augmentation (AI пропонує, людина вирішує), а не automation?
en: When is augmentation (AI suggests, a person decides) a better choice than automation?

- [ ] uk: Коли задача нудна, повторювана, а помилки дешево скасувати
  en: When the task is boring, repetitive and errors are cheap to undo
- [ ] uk: Коли точність моделі на eval перевищує 99%
  en: When the model's accuracy on evals exceeds 99%
- [ ] uk: Коли користувачі не мають експертизи в предметній області
  en: When users have no expertise in the subject area
- [x] uk: Коли помилки дорогі, а людина відповідає за результат
  en: When errors are costly and the person is accountable for the result

why.uk: PAIR радить augmentation для задач з високими ставками, особистою відповідальністю або тих, які людям подобається робити самим. Нудні задачі з дешевими помилками — кандидати на automation.
why.en: PAIR recommends augmentation for high-stakes tasks, tasks with personal responsibility, or tasks people enjoy doing themselves. Boring tasks with cheap errors are candidates for automation.

#### 4

uk: Навіщо фіксувати критерії успіху до того, як побачити результати spike?
en: Why fix success criteria before seeing the spike results?

- [ ] uk: Бо провайдер моделі вимагає їх для доступу до API
  en: Because the model provider requires them for API access
- [x] uk: Щоб результат міряли наперед заданою планкою, а не підганяли її
  en: So results are judged against a bar set in advance, not one bent to fit
- [ ] uk: Бо без них неможливо налаштувати `temperature` і `max_tokens`
  en: Because without them you cannot tune `temperature` and `max_tokens`
- [ ] uk: Бо eval-набір не можна створити після початку розробки
  en: Because an eval set cannot be created once building has started

why.uk: Побачивши результат, команда схильна пояснювати, чому «і так достатньо добре». Заздалегідь задані числа для якості, latency і вартості роблять рішення go/no-go чесним.
why.en: Once the results are in, a team tends to explain why it is "good enough anyway". Numbers set in advance for quality, latency and cost keep the go/no-go decision honest.

#### 5

uk: Який feasibility spike дає найбільш корисний сигнал?
en: Which feasibility spike gives the most useful signal?

- [ ] uk: Демо на трьох найвдаліших прикладах, які заздалегідь обрав автор ідеї
  en: A demo on the three best examples picked in advance by the idea's author
- [ ] uk: Опитування користувачів, чи хотіли б вони AI-фічу
  en: A survey asking users whether they would like an AI feature
- [x] uk: Обмежений у часі тест на реальних прикладах з ручною розміткою
  en: A time-boxed test on real examples with manual labels
- [ ] uk: Повна реалізація фічі з UI, щоб тестувати в контексті
  en: A full build of the feature with UI to test it in context

why.uk: Реальні приклади показують long tail проблем, а розмітка дає число замість враження. Відібрані демо-приклади завищують якість, а повна реалізація занадто дорога для перевірки ідеї.
why.en: Real examples expose the long tail of problems, and labels give a number instead of an impression. Hand-picked demo examples overstate quality, and a full build is too expensive for testing an idea.

#### 6

uk: Фільтр автоматично видаляє листи, які вважає спамом. Яка помилка тут гірша і що це означає для метрики?
en: A filter automatically deletes emails it considers spam. Which error is worse here, and what does that mean for the metric?

- [x] uk: False positive — втрачений важливий лист, тож пріоритет precision
  en: A false positive, a lost important email, so precision comes first
- [ ] uk: False negative — спам лишається у вхідних, тож пріоритет recall
  en: A false negative, spam left in the inbox, so recall comes first
- [ ] uk: Обидві однаково погані, тож достатньо дивитися на accuracy
  en: Both are equally bad, so looking at accuracy is enough
- [ ] uk: Жодна, бо користувач може відновити лист із кошика
  en: Neither, because the user can restore the email from the bin

why.uk: Видалений важливий лист коштує значно дорожче, ніж зайвий спам, тож поріг зсувають у бік precision. PAIR радить явно зважувати ціну кожного типу помилки, а не оптимізувати accuracy наосліп.
why.en: A deleted important email costs far more than an extra spam message, so the threshold shifts towards precision. PAIR advises weighing the cost of each error type explicitly rather than optimising accuracy blindly.

#### 7

uk: Керівник каже: «Додаймо в застосунок AI-чат». З чого почати discovery?
en: A manager says: "Let's add an AI chat to the app." Where should discovery start?

- [ ] uk: З вибору моделі та провайдера, бо від них залежить решта рішень
  en: With choosing the model and provider, since every other decision depends on them
- [x] uk: З роботи, яку робить користувач, і де він на ній застрягає
  en: With the job the user is trying to get done and where they get stuck on it
- [ ] uk: З прототипу чату, щоб користувачі самі показали, для чого він їм
  en: With a chat prototype, so users show for themselves what it is for
- [ ] uk: З аналізу, які AI-фічі вже запустили конкуренти
  en: With an analysis of which AI features competitors have already launched

why.uk: Jobs-to-be-done починає з проблеми користувача, а не з технології: лише знаючи «роботу» і її болючі місця, можна вирішити, чи потрібен AI і в якій формі. Чат як рішення, що шукає проблему, часто дає низьке використання.
why.en: Jobs-to-be-done starts from the user's problem, not the technology: only knowing the "job" and its pain points lets you decide whether AI is needed and in what form. A chat as a solution looking for a problem often ends up barely used.

#### 8

uk: Користувачі шукають договір за його точним номером або назвою контрагента. Що найкраще підійде?
en: Users look up a contract by its exact number or the counterparty's name. What fits best?

- [ ] uk: LLM, яка читає всі договори і відповідає, де потрібний
  en: An LLM that reads all the contracts and answers which one is needed
- [ ] uk: Лише semantic search на embeddings, бо він розуміє зміст
  en: Semantic search on embeddings alone, because it understands meaning
- [ ] uk: RAG-чат, який пояснює знайдений договір своїми словами
  en: A RAG chat that explains the found contract in its own words
- [x] uk: Звичайний пошук за полями з фільтрами і точним збігом
  en: Plain field search with filters and exact matching

why.uk: Для точних ідентифікаторів структурований або keyword-пошук дає детермінований, швидкий і дешевий результат. Embeddings погано розрізняють схожі номери, а LLM тут лише додає вартість і ризик помилки.
why.en: For exact identifiers, structured or keyword search gives a deterministic, fast and cheap result. Embeddings are poor at telling similar numbers apart, and an LLM only adds cost and the risk of error here.

#### 9

uk: Чим Wizard-of-Oz прототип відрізняється від concierge MVP?
en: How does a Wizard-of-Oz prototype differ from a concierge MVP?

- [x] uk: Wizard-of-Oz ховає людину за «системою», а в concierge вона працює відкрито
  en: Wizard-of-Oz hides the person behind a "system"; in concierge they work openly
- [ ] uk: Wizard-of-Oz використовує слабку модель, а concierge — найпотужнішу
  en: Wizard-of-Oz uses a weak model, while concierge uses the most powerful one
- [ ] uk: Wizard-of-Oz тестують лише всередині команди, а concierge — одразу на реальних клієнтах
  en: Wizard-of-Oz is tested only inside the team, while concierge goes straight to real customers
- [ ] uk: Concierge вимагає готового UI, а Wizard-of-Oz обходиться без інтерфейсу
  en: Concierge needs a finished UI, while Wizard-of-Oz needs no interface at all

why.uk: В обох випадках роботу виконує людина. У Wizard-of-Oz вона схована за інтерфейсом, що імітує продукт, тож перевіряють реакцію на «автоматичний» результат; у concierge людина працює з користувачем відкрито.
why.en: In both cases a person does the work. In Wizard-of-Oz they are hidden behind an interface that imitates the product, so you test reactions to an "automatic" result; in concierge the person works with the user openly.

#### 10

uk: Яке формулювання kill criterion найкорисніше для AI-фічі?
en: Which wording of a kill criterion is most useful for an AI feature?

- [ ] uk: «Зупинимо проєкт, якщо користувачам фіча не сподобається»
  en: "We stop the project if users do not like the feature"
- [x] uk: «Якщо за 4 тижні pass rate на наборі нижче 80%, зупиняємо»
  en: "If the pass rate on the set is below 80% after 4 weeks, we stop"
- [ ] uk: «Зупинимо, якщо якість виявиться недостатньою для запуску»
  en: "We stop if quality turns out to be insufficient for launch"
- [ ] uk: «Продовжуємо, доки команда вірить, що якість ще зросте»
  en: "We continue as long as the team believes quality will still improve"

why.uk: Kill criterion має бути числом на конкретному наборі з датою, щоб рішення не залежало від настрою чи вже вкладених зусиль. Розмиті «не сподобається» чи «доки віримо» дозволяють тягнути проєкт безкінечно.
why.en: A kill criterion should be a number on a specific set with a date, so the decision does not depend on mood or sunk effort. Vague wording such as "do not like it" or "as long as we believe" lets a project drag on forever.

#### 11

uk: Для якої задачі помилки AI найприйнятніші без перевірки людиною?
en: For which task are AI errors most acceptable without human review?

- [ ] uk: Розрахунок дозування ліків за вагою пацієнта
  en: Calculating a medication dose from the patient's weight
- [x] uk: Варіанти заголовків статті, з яких автор обирає сам
  en: Headline options from which the author picks one
- [ ] uk: Автоматичне блокування банківських переказів як шахрайських
  en: Automatically blocking bank transfers as fraudulent
- [ ] uk: Заповнення податкової декларації, яку одразу подають
  en: Filling in a tax return that is submitted straight away

why.uk: Толерантність до помилок залежить від ціни помилки і від того, хто її помітить. Невдалий варіант заголовка автор просто пропустить, а в інших випадках помилка має прямі фінансові, юридичні чи медичні наслідки.
why.en: Error tolerance depends on the cost of a mistake and on who will catch it. The author simply skips a weak headline option, while in the other cases a mistake has direct financial, legal or medical consequences.

#### 12

uk: Фіча має відповідати на питання про внутрішні правила знижок, але ці правила ніде не записані: їх знають лише кілька менеджерів. Що це означає для discovery?
en: A feature should answer questions about internal discount rules, but the rules are written down nowhere: only a few managers know them. What does this mean for discovery?

- [ ] uk: Нічого, бо велика модель виведе правила із загальних знань про ринок
  en: Nothing, because a large model will infer the rules from general market knowledge
- [ ] uk: Варто одразу робити fine-tuning, бо він компенсує відсутність документів
  en: You should fine-tune right away, since that makes up for the missing documents
- [ ] uk: Треба обрати модель з довшим context window, щоб вмістити більше даних
  en: You need a model with a longer context window to fit in more data
- [x] uk: Головне обмеження — дані: знання спершу треба зібрати і зафіксувати
  en: Data is the main constraint: the knowledge must be written down first

why.uk: Модель не може знати того, чого немає ні в її training data, ні в доступному контексті. Наявність даних — окремий пункт feasibility: без задокументованих правил будь-яка відповідь буде вигадкою, а fine-tuning теж потребує даних.
why.en: A model cannot know what is in neither its training data nor the context it can access. Data availability is a feasibility item of its own: without documented rules every answer will be made up, and fine-tuning needs data too.

#### 13

uk: Навіщо порівнювати AI-рішення з неAI-базовою лінією на тому самому наборі прикладів?
en: Why compare an AI solution with a non-AI baseline on the same set of examples?

- [ ] uk: Щоб показати стейкхолдерам, що AI завжди перемагає правила
  en: To show stakeholders that AI always beats rules
- [x] uk: Щоб побачити, скільки AI додає порівняно з дешевим рішенням
  en: To see how much quality AI adds over a cheap solution
- [ ] uk: Бо без базової лінії провайдер не дасть production-ліміти
  en: Because without a baseline the provider will not grant production limits
- [ ] uk: Щоб базову лінію потім використати як training data для моделі
  en: So the baseline can later be used as training data for the model

why.uk: Якщо правила чи пошук дають 85%, а LLM — 88%, приріст може не виправдати вартості, latency і непередбачуваності. Базова лінія перетворює «AI працює» на конкретне питання «наскільки краще і чи варто воно того».
why.en: If rules or search reach 85% and an LLM 88%, the gain may not justify the cost, latency and unpredictability. A baseline turns "AI works" into the concrete question "how much better, and is it worth it".

#### 14

uk: Система витягує дані з рахунків. Як виглядає типовий дизайн human-in-the-loop з маршрутизацією за впевненістю?
en: A system extracts data from invoices. What does a typical human-in-the-loop design with confidence-based routing look like?

- [ ] uk: Людина перевіряє кожен рахунок, а модель лише підсвічує поля
  en: A person checks every invoice, and the model only highlights the fields
- [ ] uk: Модель обробляє все сама, а людина дивиться лише на скарги
  en: The model processes everything itself, and a person only looks at complaints
- [x] uk: Упевнені випадки йдуть автоматично, сумнівні — людині
  en: Confident cases go through automatically, doubtful ones go to a person
- [ ] uk: Дві моделі голосують, а людина вирішує лише при нічиїй
  en: Two models vote, and a person decides only on a tie

why.uk: Маршрутизація за впевненістю зосереджує увагу людини там, де модель найімовірніше помиляється, і автоматизує решту. Поріг підбирають на розмічених даних так, щоб частка помилок серед автоматичних випадків була прийнятною.
why.en: Confidence-based routing focuses human attention where the model is most likely wrong and automates the rest. The threshold is tuned on labelled data so the error rate among automatic cases stays acceptable.

#### 15

uk: Навіщо обмежувати feasibility spike у часі, наприклад двома днями?
en: Why time-box a feasibility spike, for example to two days?

- [x] uk: Щоб обмежити вкладення і мати рішення в певну дату
  en: To cap the investment and force a decision by a set date
- [ ] uk: Бо після двох днів якість prompt перестає покращуватися
  en: Because prompt quality stops improving after two days
- [ ] uk: Бо за довший час модель провайдера встигне оновитися
  en: Because over a longer period the provider's model will get updated
- [ ] uk: Щоб команда встигла зробити production-версію до кінця спринту
  en: So the team can ship a production version by the end of the sprint

why.uk: Spike відповідає на питання «чи це взагалі можливо», а не будує продукт. Жорсткий time-box не дає йому перетворитися на безкінечне полірування prompts і змушує ухвалити go/no-go за фактами, які вже є.
why.en: A spike answers "is this possible at all", it does not build the product. A hard time-box keeps it from turning into endless prompt polishing and forces a go/no-go decision on the facts at hand.

### Quiz: advanced

#### 1

uk: Spike показав 78% pass rate при цілі 90% для автоматичних відповідей клієнтам. Стейкхолдери хочуть запускати. Що найрозумніше?
en: The spike showed a 78% pass rate against a 90% target for automatic customer replies. Stakeholders want to launch. What is most sensible?

- [ ] uk: Запустити automation, а помилки виправляти за скаргами клієнтів
  en: Launch the automation and fix errors as customer complaints arrive
- [ ] uk: Знизити ціль до 75%, щоб критерій запуску формально виконувався
  en: Lower the target to 75% so the launch criterion is formally met
- [x] uk: Змінити патерн: чернетки, які людина перевіряє перед відправкою
  en: Change the pattern: drafts a person reviews before sending
- [ ] uk: Відкласти будь-яке рішення до виходу наступного покоління моделей
  en: Postpone any decision until the next model generation ships

why.uk: Для automation 78% замало, але чернетка, правильна у 78% випадків, може суттєво економити час агента. Зміна патерну взаємодії зберігає цінність без ризику; підгонка цілі чи запуск «як є» порушують заздалегідь узгоджені критерії.
why.en: 78% is too low for automation, but a draft that is right 78% of the time can still save an agent real time. Changing the interaction pattern keeps the value without the risk; bending the target or launching as is breaks the criteria agreed in advance.

#### 2

uk: Wizard-of-Oz тест пройшов чудово: усі 5 користувачів щодня використовували результати, які вручну готувала людина. Команда пропонує пропустити feasibility spike і одразу будувати фічу. У чому хиба?
en: A Wizard-of-Oz test went great: all 5 users relied daily on outputs a person prepared by hand. The team proposes to skip the feasibility spike and start building. What is the flaw?

- [ ] uk: Жодної: якщо попит є, якість моделі доведуть до потрібної після запуску
  en: None: if there is demand, model quality can be brought up after launch
- [x] uk: Тест показав попит на якість рівня людини, а не те, що модель її дасть
  en: It showed demand for human-level output, not that a model can reach it
- [ ] uk: Тест виміряв лише швидкість відповіді, тож цінність не перевірено
  en: It only measured response speed, so value was never tested
- [ ] uk: Тест мав використовувати найбільшу модель замість людини з першого дня
  en: It should have used the largest model instead of a person from day one

why.uk: Wizard-of-Oz перевіряє desirability: чи використають люди результат у своєму процесі, якщо він буде достатньо добрим. Чи може модель видати таку якість на реальних даних, відповідає лише spike, тож ці перевірки доповнюють одна одну.
why.en: Wizard-of-Oz tests desirability: whether people will use the output in their workflow if it is good enough. Whether a model can produce that quality on real data is answered only by a spike, so the two checks complement each other.

#### 3

uk: Spike на публічних даних дав чудовий результат через API зовнішнього провайдера. Але в production дані клієнтів не можна передавати цьому провайдеру. Як оцінити feasibility?
en: A spike on public data gave great results through an external provider's API. But in production customer data cannot be sent to that provider. How do you assess feasibility?

- [x] uk: Не доведена: повторити на реальних даних у дозволеному середовищі
  en: Not proven: rerun on real data in an allowed setup
- [ ] uk: Вона доведена, бо публічні дані за структурою схожі на дані клієнтів
  en: It is proven, because the public data is structured like customer data
- [ ] uk: Вона доведена, якщо анонімізувати лише імена клієнтів
  en: It is proven if only the customer names are anonymised
- [ ] uk: Її можна оцінити лише після запуску на частині клієнтів
  en: It can only be assessed after launching to some customers

why.uk: Feasibility — це якість на реальних даних з тією моделлю і в тому середовищі, які дозволені в production. Інша модель (self-hosted чи в іншому регіоні) та інший розподіл даних можуть дати зовсім інший результат.
why.en: Feasibility is quality on real data with the model and environment allowed in production. A different model (self-hosted or in another region) and a different data distribution can give a very different result.

#### 4

uk: Після 6 тижнів якість застрягла на 82%, а для automation потрібно 95%. Kill criteria були записані заздалегідь. Що робити?
en: After 6 weeks quality has plateaued at 82%, and automation needs 95%. Kill criteria were written down in advance. What should you do?

- [ ] uk: Продовжувати правити prompts, поки не вийде 95%
  en: Keep editing prompts until 95% is reached
- [ ] uk: Одразу запустити fine-tuning, бо він надійно закриває розрив такого розміру
  en: Start fine-tuning at once, because it reliably closes a gap of this size
- [ ] uk: Запустити як є з дисклеймером, що AI може помилятися в деяких відповідях
  en: Launch as is, with a disclaimer that the AI can make mistakes in some answers
- [x] uk: Застосувати kill criteria: звузити scope, змінити патерн або зупинити
  en: Apply the kill criteria: narrow the scope, change the pattern or stop

why.uk: Kill criteria існують саме для того, щоб рішення не диктували вже вкладені зусилля. Звуження до підмножини випадків, де якість достатня, або перехід до augmentation часто рятують цінність; дисклеймер не робить 18% помилок прийнятними.
why.en: Kill criteria exist precisely so that sunk effort does not drive the decision. Narrowing to the subset of cases where quality is sufficient, or moving to augmentation, often saves the value; a disclaimer does not make 18% errors acceptable.

#### 5

uk: Команда згенерувала 200 тестових запитів за допомогою LLM, і spike дав 95%. На пілоті з реальними користувачами якість впала до 70%. Яке пояснення найімовірніше і що робити?
en: The team generated 200 test requests with an LLM, and the spike scored 95%. In a pilot with real users quality dropped to 70%. What is the most likely explanation and what should you do?

- [ ] uk: Модель провайдера погіршилася між spike і пілотом, тож треба її замінити
  en: The provider's model degraded between the spike and the pilot, so replace it
- [ ] uk: Реальні користувачі пишуть неправильно, тож треба навчити їх формулювати
  en: Real users write badly, so they need training on how to phrase requests
- [x] uk: Синтетичний набір не відбивав реальний розподіл: зібрати реальні запити
  en: The synthetic set missed the real distribution: collect real requests
- [ ] uk: 200 прикладів замало, тож треба згенерувати ще кілька тисяч так само
  en: 200 examples are too few, so generate a few thousand more the same way

why.uk: LLM генерує типові, граматично чисті запити і рідко відтворює long tail реальних формулювань, контексту й помилок. Eval-набір має спиратися на вибірку реальних входів, а синтетика лише доповнює рідкісні випадки; більше синтетики того самого типу проблему не вирішить.
why.en: An LLM generates typical, grammatically clean requests and rarely reproduces the long tail of real phrasing, context and typos. An eval set should rest on a sample of real inputs, with synthetic data only filling in rare cases; more synthetic data of the same kind will not fix it.

#### 6

uk: Аналіз показав, що 80% звернень у підтримку точно маршрутизують кілька правил за ключовими словами, а решта 20% дуже різноманітні. Яка архітектура найрозумніша?
en: Analysis showed that a few keyword rules route 80% of support requests correctly, and the other 20% are very diverse. Which architecture is most sensible?

- [ ] uk: Замінити правила на LLM для всіх звернень, щоб мати одну систему
  en: Replace the rules with an LLM for all requests to have a single system
- [x] uk: Правила для покритих випадків, LLM для решти, з окремими метриками
  en: Rules for covered cases, an LLM for the rest, separate metrics
- [ ] uk: Лишити тільки правила і дописувати нові, доки не покриють усе
  en: Keep only rules and add new ones until they cover everything
- [ ] uk: Віддавати LLM усе, а правила застосовувати як перевірку її відповіді
  en: Send everything to the LLM and apply the rules as a check on its answer

why.uk: Гібрид зберігає детермінованість, швидкість і нульову вартість правил там, де вони працюють, а LLM бере long tail, на якому правила не масштабуються. Окремі метрики для кожної гілки показують, де саме зʼявляються помилки.
why.en: A hybrid keeps the determinism, speed and near-zero cost of rules where they work, while the LLM takes the long tail where rules do not scale. Separate metrics per branch show exactly where errors come from.

#### 7

uk: Фіча генерує чернетки, які оператор перевіряє перед відправкою. Замір показав, що перевірка займає майже стільки ж часу, скільки ручне написання. Що це означає?
en: A feature produces drafts that an operator reviews before sending. Measurement showed the review takes almost as long as writing by hand. What does this mean?

- [ ] uk: Фіча успішна, бо людина все одно контролює кожну відповідь
  en: The feature is a success, because a person still controls every reply
- [ ] uk: Треба прибрати перевірку, бо вона знищує всю економію часу
  en: The review must be removed, because it wipes out all the time saved
- [ ] uk: Треба навчити операторів перевіряти швидше, не змінюючи фічу
  en: Operators must be trained to review faster without changing the feature
- [x] uk: Цінності ще немає: вибіркова перевірка або кращі чернетки
  en: There is no value yet: review selectively or raise draft quality

why.uk: Human-in-the-loop має сенс, лише коли перевірка дешевша за ручну роботу. Варіанти — маршрутизувати людині тільки ризикові чи сумнівні випадки, полегшити перевірку (diff, підсвітка джерел) або покращити чернетки; просто прибрати перевірку означає неконтрольований ризик.
why.en: Human-in-the-loop only makes sense when review is cheaper than doing the work by hand. Options are routing only risky or doubtful cases to a person, making review easier (a diff, highlighted sources) or improving the drafts; simply removing review means uncontrolled risk.

#### 8

uk: Spike передбачав пріоритет тікета з 92% точністю, використовуючи повну історію тікета. У production пріоритет треба ставити одразу після першого повідомлення клієнта. Чого вартий результат spike?
en: A spike predicted ticket priority with 92% accuracy using the full ticket history. In production priority must be set right after the customer's first message. What is the spike result worth?

- [ ] uk: Він валідний, бо перше повідомлення входить до повної історії
  en: It is valid, because the first message is part of the full history
- [ ] uk: Він валідний з поправкою: очікувати приблизно на 5% меншу точність
  en: It is valid with an adjustment: expect roughly 5% lower accuracy
- [x] uk: Мало: тест мав дані, яких у момент рішення немає; повторити без них
  en: Little: it used data absent at decision time; rerun without it
- [ ] uk: Він доводить feasibility, бо пізніші повідомлення лише уточнюють тему
  en: It proves feasibility, because later messages only refine the topic

why.uk: Це витік інформації: пізніші повідомлення часто прямо містять відповідь (ескалація, реакція агента). Feasibility треба міряти лише на тих даних, які будуть доступні в момент inference, а розмір падіння наперед не вгадати.
why.en: This is information leakage: later messages often contain the answer directly (an escalation, the agent's reaction). Feasibility must be measured only on data available at inference time, and the size of the drop cannot be guessed in advance.

#### 9

uk: Команда хоче зробити «щотижневі AI-інсайти з продажів», але ніхто не може сказати, як виглядає хороший інсайт. Який перший експеримент найкорисніший?
en: The team wants to build "weekly AI sales insights", but nobody can say what a good insight looks like. Which first experiment is most useful?

- [ ] uk: Wizard-of-Oz зі схованим аналітиком, щоб виміряти, чи читають інсайти
  en: A Wizard-of-Oz with a hidden analyst, to measure whether insights get read
- [x] uk: Concierge: аналітик відкрито працює з кількома клієнтами
  en: Concierge: an analyst works openly with a few clients
- [ ] uk: Spike на двох моделях з prompt «знайди цікаві інсайти в даних»
  en: A spike on two models with the prompt "find interesting insights in the data"
- [ ] uk: Опитування, які типи інсайтів клієнти хотіли б отримувати
  en: A survey of which types of insights clients would like to receive

why.uk: Поки невідомо, що таке «добре», немає ні критеріїв для spike, ні змістовного результату для Wizard-of-Oz. Concierge дає прямий діалог з користувачем, і з нього виходять приклади та рубрика, які потім стануть eval-набором.
why.en: Until "good" is defined, there are neither criteria for a spike nor meaningful output for a Wizard-of-Oz. Concierge gives a direct dialogue with the user, and it yields the examples and rubric that later become the eval set.

#### 10

uk: Spike оцінював чернетки відповідей за схожістю на відповіді, які колись написали агенти, і дав високий бал. Але агенти на пілоті переписують більшість чернеток. Що не так з критерієм успіху?
en: A spike scored reply drafts by similarity to replies agents once wrote, and got a high score. But in the pilot agents rewrite most drafts. What is wrong with the success criterion?

- [x] uk: Схожість на еталон — проксі; міряти, чи можна відправити з малими правками
  en: Similarity is a proxy; measure whether a draft ships with small edits
- [ ] uk: Еталонних відповідей було замало, тож треба взяти більше старих листів
  en: There were too few reference replies, so take more old emails
- [ ] uk: Схожість треба було рахувати через embeddings, а не за словами
  en: Similarity should have been computed with embeddings, not by words
- [ ] uk: Агенти просто не довіряють AI, тож критерій правильний, а проблема в навчанні
  en: Agents just distrust AI, so the criterion is right and the issue is training

why.uk: Текст може бути схожим на еталон і водночас мати хибний факт чи тон, а інша, але правильна відповідь отримає низький бал. Критерій успіху має відбивати результат для користувача, наприклад «готово до відправки з мінімальними правками» за рубрикою експертів.
why.en: A text can resemble the reference and still contain a wrong fact or tone, while a different but correct reply scores low. The success criterion should reflect the user outcome, for example "ready to send with minimal edits" judged by experts against a rubric.

## Skill: ai-ux

uk: UX для AI-фіч
en: AI UX
requires: ai-product-discovery

### Description

uk: Патерни взаємодії для ймовірнісних відповідей: streaming і стани очікування, встановлення очікувань (що система вміє і наскільки добре), показ джерел і невизначеності. Редагування, regenerate, undo і легке відхилення результатів, збір детального feedback та стани помилок без глухих кутів.
en: Interaction patterns for probabilistic output: streaming and waiting states, setting expectations (what the system can do and how well), showing sources and uncertainty. Editing, regenerate, undo and easy dismissal of results, capturing granular feedback, and failure states without dead ends.

### Sources

- [Microsoft Research: Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/research/project/guidelines-for-human-ai-interaction/)
- [Google PAIR Guidebook: Explainability + Trust](https://pair.withgoogle.com/chapter/explainability-trust/)
- [Google PAIR Guidebook: Feedback + Control](https://pair.withgoogle.com/chapter/feedback-controls/)
- [Google PAIR Guidebook: Errors + Graceful Failure](https://pair.withgoogle.com/chapter/errors-failing/)
- [Apple Human Interface Guidelines: Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
- [Vercel AI SDK UI: Chatbot](https://ai-sdk.dev/docs/ai-sdk-ui/chatbot)

### Tasks

- uk: Стрімити відповідь з backend у браузер через SSE (або `useChat` з AI SDK) з кнопкою Stop, яка справді перериває запит до провайдера, і показувати окремі стани: очікування, streaming, готово, зупинено, помилка.
  en: Stream the answer from the backend to the browser over SSE (or `useChat` from the AI SDK) with a Stop button that actually aborts the provider request, and show distinct states: waiting, streaming, done, stopped, error.
- uk: Backend повертає відповідь з масивом цитат (`doc_id`, `start`, `end`) по 5 тестових документах (можна фіксований JSON), чипи-цитати відкривають фрагмент з підсвіткою, відповідь з порожнім масивом позначається «без джерел». Готово, коли обидва випадки видно в браузері й покриті компонентним тестом.
  en: The backend returns an answer with a citations array (`doc_id`, `start`, `end`) over 5 test documents (a fixed JSON is fine), chips open the highlighted passage, and an empty array is labelled "no sources". Done when both cases show in the browser and are covered by a component test.
- uk: Для AI-дії над даними користувача (переписування розділу документа або масова категоризація) зробити preview змін у вигляді diff перед застосуванням і undo в один клік зі збереженого знімка.
  en: For an AI action on user data (rewriting a document section or bulk categorisation) add a diff preview of the changes before applying and one-click undo from a stored snapshot.
- uk: Реалізувати стани помилок для 4 випадків (timeout, refusal, guardrail, «немає відповіді») з текстом і кнопкою наступного кроку; кожен викликається тестовим прапорцем backend (`?simulate=timeout` тощо) і перевіряється e2e-тестом Playwright.
  en: Implement failure states for 4 cases (timeout, refusal, guardrail, "no answer") with copy and a next-step button; each is triggered by a backend test flag (`?simulate=timeout` etc.) and checked by a Playwright e2e test.
- uk: Написати empty state (що вміє, чого не вміє, 3 приклади запитів), показати 3–5 колегам чи знайомим, попросити кожного написати перший запит і записати таблицю: запит, чи система впоралась, яке очікування не справдилось.
  en: Write the empty state (can do, cannot do, 3 example requests), show it to 3–5 colleagues or friends, have each write a first request, and record a table: request, handled or not, which expectation was not met.
- uk: Додати потік виправлення: користувач обирає причину з категорій і редагує результат, а система зберігає diff між відповіддю AI і фінальним текстом разом із trace id.
  en: Add a correction flow: the user picks a reason from categories and edits the result, and the system stores the diff between the AI output and the final text along with the trace id.

### Project

uk: Асистент чернеток відповідей у мінімальному helpdesk-вебзастосунку над 20 зверненнями з Bitext customer-support dataset, з джерелами з 5–10 FAQ-документів у JSON-файлі: (1) відповіді стримляться через SSE, Stop скасовує запит до провайдера, а стани waiting, streaming, done, stopped і error явні; (2) кожна чернетка показує використані джерела і редагується до відправки, а без явної дії користувача нічого не відправляється; (3) будь-яку застосовану AI-зміну можна скасувати через undo; (4) 4 режими збою (timeout, refusal, guardrail, порожній retrieval) покриті backend-тестами і Playwright e2e-тестом кожен, і кожен стан збою має кнопку наступного кроку. (Платний API, < $0.1.)
en: A reply-draft assistant inside a minimal helpdesk web app over 20 tickets from the Bitext customer-support dataset, with sources from 5–10 FAQ documents in a JSON file: (1) answers stream over SSE, Stop cancels the provider request, and the waiting, streaming, done, stopped and error states are explicit; (2) every draft shows the sources it used and can be edited before sending, and nothing is sent without an explicit user action; (3) any applied AI change can be reverted with undo; (4) 4 failure modes (timeout, refusal, guardrail, empty retrieval) are covered by backend tests and one Playwright e2e test each, and every failure state has a next-step button. (Paid API, < $0.1.)

### Quiz: basic

#### 1

uk: Що означає настанова HAX «Make clear how well the system can do what it can do»?
en: What does the HAX guideline "Make clear how well the system can do what it can do" mean?

- [ ] uk: Показувати назву і версію моделі біля кожної відповіді
  en: Show the model name and version next to every answer
- [x] uk: Чесно повідомляти, що система помиляється і як часто
  en: Communicate honestly that the system makes mistakes and how often
- [ ] uk: Показувати кількість токенів і вартість кожного запиту
  en: Show the token count and cost of every request
- [ ] uk: Перелічувати всі функції системи на першому екрані онбордингу
  en: List every system capability on the first screen of the onboarding

why.uk: Настанова стосується очікувань щодо якості: користувач має розуміти, що результати можуть бути хибними, щоб правильно калібрувати довіру. Перелік можливостей — це окрема настанова про те, що система вміє.
why.en: The guideline is about expectations of quality: users should understand that results can be wrong so they calibrate their trust correctly. Listing capabilities is a separate guideline about what the system can do.

#### 2

uk: Користувач натиснув Stop під час streaming. Що має зробити backend?
en: The user pressed Stop during streaming. What should the backend do?

- [ ] uk: Дочекатися кінця генерації і просто не показувати решту
  en: Wait for generation to finish and simply not show the rest
- [ ] uk: Лише приховати текст на клієнті, бо весь запит уже оплачено наперед
  en: Only hide the text on the client, since the whole request is prepaid
- [ ] uk: Перезапустити той самий запит з меншим `max_tokens`
  en: Restart the same request with a smaller `max_tokens`
- [x] uk: Перервати запит до провайдера, щоб генерація і оплата зупинились
  en: Abort the provider request so generation and billing stop

why.uk: Якщо стрим до провайдера не перервати, модель генерує далі, і ці output tokens оплачуються. Скасування має пройти від клієнта через backend до upstream-запиту, а часткову відповідь варто позначити як зупинену.
why.en: If the provider stream is not aborted, the model keeps generating and those output tokens are billed. Cancellation must propagate from the client through the backend to the upstream request, and the partial answer should be marked as stopped.

#### 3

uk: Retrieval нічого не знайшов за запитом. Що має показати UI?
en: Retrieval found nothing for the query. What should the UI show?

- [x] uk: Прямо сказати про це і запропонувати наступний крок
  en: Say so plainly and offer a next step
- [ ] uk: Найімовірнішу відповідь моделі з її загальних знань, без джерел
  en: The model's most likely answer from general knowledge, no sources
- [ ] uk: Загальне повідомлення «Щось пішло не так, спробуйте пізніше»
  en: A generic "Something went wrong, try again later" message
- [ ] uk: Порожню бульбашку, щоб не вводити в оману
  en: An empty bubble so as not to mislead

why.uk: Чесне «не знайшов» плюс дія (переформулювати, переглянути розділ, звернутися до людини) зберігає довіру і не лишає глухого кута. Відповідь без джерел підштовхує до галюцинацій, а загальна помилка нічого не пояснює.
why.en: An honest "nothing found" plus an action (rephrase, browse a section, contact a person) keeps trust and avoids a dead end. An answer without sources invites hallucination, and a generic error explains nothing.

#### 4

uk: Як краще показати користувачу невизначеність AI-результату?
en: What is a better way to show users the uncertainty of an AI result?

- [ ] uk: Точний відсоток впевненості, який повернула сама модель
  en: The exact confidence percentage the model itself returned
- [ ] uk: Не показувати жодної невизначеності, щоб не лякати
  en: Show no uncertainty at all, so as not to scare users
- [x] uk: Кілька варіантів або простий рівень, повʼязаний з дією
  en: Several options or a plain level tied to an action
- [ ] uk: Попередження про можливі помилки під кожною відповіддю
  en: A warning about possible mistakes under every answer

why.uk: PAIR радить показувати невизначеність так, щоб вона допомагала вирішити, що робити: N-best варіанти або категорії на кшталт «перевірте це поле». Точні числа рідко відкалібровані, а однакове попередження всюди швидко перестають помічати.
why.en: PAIR advises showing uncertainty in a way that helps decide what to do: N-best options or categories such as "check this field". Precise numbers are rarely calibrated, and the same warning everywhere is soon ignored.

#### 5

uk: Як найкраще встановити очікування в empty state AI-фічі?
en: What is the best way to set expectations in an AI feature's empty state?

- [ ] uk: Довгий юридичний дисклеймер про обмеження відповідальності
  en: A long legal disclaimer about limitation of liability
- [x] uk: Конкретні приклади, що працюють, і явні обмеження
  en: Concrete examples that work and explicit limitations
- [ ] uk: Обіцянка, що асистент відповість на будь-яке питання
  en: A promise that the assistant will answer any question
- [ ] uk: Приховати, що це AI, щоб оцінки були неупередженими
  en: Hide that it is AI so that ratings stay unbiased

why.uk: Приклади показують, що і як питати, а обмеження запобігають розчаруванню і неправильному використанню. Це відповідає першим настановам HAX і розділу PAIR про mental models.
why.en: Examples show what to ask and how, and limitations prevent disappointment and misuse. This matches the first HAX guidelines and the PAIR chapter on mental models.

#### 6

uk: Навіщо давати редагувати AI-чернетку, а не лише прийняти чи відхилити її?
en: Why let users edit an AI draft rather than only accept or reject it?

- [ ] uk: Бо так модель одразу донавчається на правках користувача
  en: Because the model then learns from the user's edits right away
- [ ] uk: Бо відхилення чернетки оплачується провайдером як помилка
  en: Because a rejected draft is billed by the provider as an error
- [ ] uk: Бо без редагування неможливо зберегти результат у БД
  en: Because without editing the result cannot be saved to the DB
- [x] uk: Бо виправити частину дешевше, ніж відкинути все
  en: Because fixing a part is cheaper than discarding it all

why.uk: Чернетка, правильна на 80%, все одно економить час, якщо її легко виправити. Diff між AI-текстом і фінальним — цінний сигнал для аналізу якості, але сам по собі модель нічого не донавчає.
why.en: A draft that is 80% right still saves time if it is easy to fix. The diff between the AI text and the final one is a valuable quality signal, but by itself it does not train the model.

#### 7

uk: Поки відповідь стримиться, користувач прокрутив чат угору, щоб перечитати попереднє повідомлення, але UI щоразу повертає його донизу. Як правильно?
en: While an answer streams, the user scrolls the chat up to reread an earlier message, but the UI keeps pulling them back to the bottom. What is right?

- [ ] uk: Заблокувати прокрутку, доки відповідь не згенерується
  en: Lock scrolling until the answer has finished generating
- [x] uk: Не прокручувати, коли користувач гортає вгору; дати кнопку «донизу»
  en: Stop auto-scroll once the user scrolls up; offer "jump to latest"
- [ ] uk: Вимкнути streaming, щоб сторінка не рухалася під час читання
  en: Turn off streaming so the page does not move during reading
- [ ] uk: Прокручувати ще частіше, щоб користувач не пропустив нового тексту
  en: Scroll even more often so the user misses none of the new text

why.uk: Автопрокрутка доречна, лише поки користувач стежить за кінцем відповіді; щойно він гортає вгору, контроль переходить до нього, а кнопка повертає до нового тексту. Блокування прокрутки чи відмова від streaming жертвують або контролем, або швидкістю.
why.en: Auto-scroll fits only while the user follows the end of the answer; once they scroll up, control passes to them, and a button brings them back to the new text. Locking scrolling or dropping streaming sacrifices either control or speed.

#### 8

uk: AI-агент виконує задачу 2–3 хвилини: шукає дані, викликає tools і пише звіт. Що має бачити користувач під час очікування?
en: An AI agent works on a task for 2–3 minutes: it searches data, calls tools and writes a report. What should the user see while waiting?

- [ ] uk: Спінер без тексту, щоб не відволікати від інших справ
  en: A spinner with no text, so as not to distract from other work
- [ ] uk: Прогрес-бар з відсотками, розрахованими за середнім часом
  en: A progress bar with percentages based on the average duration
- [ ] uk: Повний сирий лог усіх викликів tools у реальному часі
  en: The full raw log of every tool call in real time
- [x] uk: Поточний крок простими словами, Stop і сповіщення про кінець
  en: The current step in plain words, Stop and a done alert

why.uk: Для довгих операцій важливо показати, що система працює і що саме робить, дати змогу скасувати і не тримати людину біля екрана. Спінер нічого не пояснює, відсотки для агента неточні, а сирий лог перевантажує.
why.en: For long operations it matters to show that the system is working and what it is doing, allow cancelling, and not keep the person stuck at the screen. A spinner explains nothing, percentages are inaccurate for an agent, and a raw log overwhelms.

#### 9

uk: Як найкраще збирати явний feedback на AI-відповіді?
en: What is the best way to collect explicit feedback on AI answers?

- [x] uk: 👍/👎, а після 👎 — необовʼязковий вибір причини
  en: 👍/👎, then an optional reason picker after 👎
- [ ] uk: Обовʼязкова форма з оцінкою від 1 до 10 після кожної відповіді
  en: A mandatory form with a 1-to-10 rating after every answer
- [ ] uk: Щомісячне опитування користувачів про якість асистента загалом
  en: A monthly survey of users about the assistant's quality overall
- [ ] uk: Поле для коментаря без кнопок, щоб отримувати лише детальні відгуки
  en: A comment box with no buttons, so only detailed feedback comes in

why.uk: Низький поріг (один клік) дає більше сигналів, а категорії причин роблять 👎 придатним для аналізу. Обовʼязкові форми дратують і зменшують відгук, а опитування не привʼязане до конкретної відповіді і trace.
why.en: A low barrier (one click) yields more signals, and reason categories make a 👎 usable for analysis. Mandatory forms annoy users and reduce responses, and a survey is not tied to a specific answer and trace.

#### 10

uk: Асистент у редакторі пропонує продовження тексту сірим «ghost text» під час набору. Яка вимога до такої пропозиції найважливіша?
en: An editor assistant suggests a continuation as grey "ghost text" while the user types. Which requirement matters most for such a suggestion?

- [ ] uk: Вона блокує набір, доки її не приймуть чи не відхилять
  en: It blocks typing until it is accepted or rejected
- [ ] uk: Вона вставляється сама, а зайве користувач видалить
  en: It is inserted on its own, and the user deletes the rest
- [ ] uk: Вона зʼявляється після кожного символу, щоб не проґавити нагоди
  en: It appears after every keystroke so that no chance is missed
- [x] uk: Її легко ігнорувати: подальший набір чи Esc її прибирає
  en: It is easy to ignore: typing on or Esc clears it

why.uk: Настанова HAX «Support efficient dismissal»: небажану пропозицію AI має бути легко відхилити або проігнорувати. Блокування й автовставка роблять кожну хибну пропозицію дорогою, а пропозиції на кожен символ — шум, що не враховує контекст.
why.en: The HAX guideline "Support efficient dismissal": an unwanted AI suggestion must be easy to dismiss or ignore. Blocking and auto-insertion make every wrong suggestion costly, and suggestions on every keystroke are noise that ignores context.

#### 11

uk: Користувач написав довгий детальний запит, а виклик провайдера впав через timeout. Що найважливіше в цьому стані помилки?
en: A user wrote a long, detailed request, and the provider call failed with a timeout. What matters most in this failure state?

- [x] uk: Зберегти введений текст і дати повторити одним кліком
  en: Keep the typed text and allow a one-click retry
- [ ] uk: Очистити поле, щоб користувач почав з коротшого запиту
  en: Clear the field so the user starts over with a shorter request
- [ ] uk: Показати код помилки провайдера і технічні деталі збою
  en: Show the provider's error code and the technical details
- [ ] uk: Тихо повторювати запит у фоні без обмеження спроб
  en: Silently retry in the background with no limit on attempts

why.uk: Timeout — тимчасовий збій, тож втрачений текст став би покаранням за чужу помилку; збережений ввід і Retry не лишають глухого кута. Технічні коди нічого не кажуть користувачу, а нескінченні тихі повтори ховають проблему і марнують гроші.
why.en: A timeout is a transient failure, so losing the text would punish the user for someone else's error; keeping the input plus Retry avoids a dead end. Technical codes tell the user nothing, and endless silent retries hide the problem and waste money.

#### 12

uk: Поштовий клієнт сам переніс лист у «Низький пріоритет», і користувач не розуміє чому. Що найкраще допоможе довірі до такої дії?
en: An email client moved a message to "Low priority" on its own, and the user does not understand why. What best helps trust in such an action?

- [ ] uk: Повний список ознак моделі з вагою кожної ознаки
  en: The model's full list of features with each one's weight
- [ ] uk: Нічого: пояснення лише відволікають від роботи з поштою
  en: Nothing: explanations only distract from handling email
- [x] uk: Коротке пояснення «чому» і повернення листа одним кліком
  en: A short "why" note and a one-click way to move it back
- [ ] uk: Відсоток впевненості моделі біля кожного перенесеного листа
  en: The model's confidence percentage next to each moved email

why.uk: Настанови HAX радять пояснювати, чому система так вчинила, і давати швидко виправити її помилку. Коротке пояснення зрозумілою мовою («ви не відкриваєте листи цього відправника») корисніше за ваги ознак чи некалібровані відсотки.
why.en: The HAX guidelines advise making clear why the system did what it did and supporting quick correction of its mistakes. A short plain-language reason ("you never open emails from this sender") helps more than feature weights or uncalibrated percentages.

#### 13

uk: Асистент у поштовому клієнті вміє сам виконувати дії. Яку з них варто виконувати лише після явного підтвердження користувача?
en: An assistant in an email client can perform actions itself. Which of them should run only after explicit user confirmation?

- [ ] uk: Позначити лист як прочитаний
  en: Mark an email as read
- [ ] uk: Підсумувати довгий ланцюжок листів у кілька пунктів
  en: Summarise a long email thread in a few bullet points
- [x] uk: Надіслати відповідь зовнішньому клієнту
  en: Send a reply to an external client
- [ ] uk: Запропонувати мітку для нового вхідного листа
  en: Suggest a label for a new incoming email

why.uk: Рівень автономії залежить від ціни помилки і зворотності дії. Надісланий зовнішній лист не відкличеш, тому тут потрібне підтвердження; дрібні оборотні дії й пропозиції можна робити без нього.
why.en: The level of autonomy depends on the cost of an error and on whether the action can be reversed. A sent external email cannot be taken back, so it needs confirmation; small reversible actions and suggestions can go without it.

#### 14

uk: Чат-асистент стримить відповідь по токену в контейнер з `aria-live="assertive"`. Що відчує користувач screen reader?
en: A chat assistant streams its answer token by token into a container with `aria-live="assertive"`. What will a screen reader user experience?

- [ ] uk: Нічого особливого, бо screen readers ігнорують динамічні зміни
  en: Nothing special, because screen readers ignore dynamic changes
- [x] uk: Потік уривків, що постійно перебиває читання й інші оголошення
  en: A stream of fragments that keeps interrupting other speech
- [ ] uk: Ідеальний досвід, бо текст озвучується з тією ж швидкістю, що й генерується
  en: An ideal experience, as the text is read out as fast as it is generated
- [ ] uk: Screen reader прочитає відповідь лише після перезавантаження сторінки
  en: The screen reader will read the answer only after a page reload

why.uk: Кожне оновлення assertive-регіону перериває поточне озвучення, тож людина чує уривки. Краще оголошувати статус («генерую», «готово») у polite-регіоні і давати прочитати готову відповідь цілком або великими частинами.
why.en: Every update to an assertive region interrupts the current speech, so the person hears fragments. It is better to announce status ("generating", "done") in a polite region and let the finished answer be read whole or in large chunks.

#### 15

uk: Чому цитата має вести до конкретного фрагмента джерела, а не лише до всього документа?
en: Why should a citation lead to the specific passage of a source, not just the whole document?

- [ ] uk: Бо посилання на весь документ порушує авторські права
  en: Because linking the whole document breaches copyright
- [ ] uk: Бо фрагмент завантажується швидше за повний документ
  en: Because a passage loads faster than the full document
- [ ] uk: Бо модель не може процитувати документ, довший за context window
  en: Because the model cannot cite a document longer than its context window
- [x] uk: Бо так користувач швидко перевірить, чи джерело справді це каже
  en: So the user can quickly check that the source really says it

why.uk: Цитата потрібна для перевірки: якщо треба шукати потрібне місце в 40-сторінковому PDF, ніхто цього не робитиме, і довіра стає сліпою. Підсвічений фрагмент робить перевірку справою секунд.
why.en: A citation exists for verification: if you have to hunt for the right spot in a 40-page PDF, nobody will, and trust becomes blind. A highlighted passage makes checking a matter of seconds.

### Quiz: advanced

#### 1

uk: AI-агент оновлює категорії у 500 записах CRM за один запит користувача. Який UX найкращий?
en: An AI agent updates categories in 500 CRM records from one user request. Which UX is best?

- [ ] uk: Виконати зміни і надіслати підсумок листом після завершення
  en: Apply the changes and email a summary when finished
- [x] uk: Preview змін, явне підтвердження і undo всієї операції
  en: A preview of changes, explicit confirmation and undo for the batch
- [ ] uk: Попросити модель повторно перевірити всі свої зміни перед записом
  en: Ask the model to double-check all its changes before writing them
- [ ] uk: Обмежити операцію 50 записами, щоб зменшити ризик
  en: Limit the operation to 50 records to reduce the risk

why.uk: Масова зміна даних — дія з великою ціною помилки: користувач має бачити, що зміниться, погодити це і мати змогу відкотити все разом зі збережених попередніх значень. Самоперевірка моделі і ліміт розміру не дають ні контролю, ні відкату.
why.en: A bulk data change carries a high cost of error: the user should see what will change, approve it and be able to revert the whole batch from stored previous values. Model self-checks and a size limit give neither control nor rollback.

#### 2

uk: Після додавання цитат користувачі довіряють відповідям більше, але аудит показав, що 15% цитат не підтверджують твердження. Що робити?
en: After citations were added users trust answers more, but an audit showed 15% of citations do not support the claim. What should you do?

- [ ] uk: Залишити як є, бо довіра й задоволеність зросли
  en: Leave it as is, because trust and satisfaction went up
- [ ] uk: Прибрати цитати з UI, щоб не вводити користувачів в оману
  en: Remove citations from the UI so users are not misled
- [x] uk: Перевіряти цитати проти джерела і прибирати непідтверджені
  en: Check citations against the source and drop unsupported ones
- [ ] uk: Показувати більше цитат, щоб хибні губилися серед правильних
  en: Show more citations so the wrong ones get lost among correct ones

why.uk: Цитати підвищують довіру, тому хибна цитата шкодить більше, ніж її відсутність: вона створює надмірну довіру. Перевірка «чи джерело справді це каже» з метрикою частки непідтверджених цитат прибирає проблему, не втрачаючи прозорості.
why.en: Citations raise trust, so a wrong citation does more harm than none: it creates overtrust. Checking whether the source really says it, with a metric for the share of unsupported citations, fixes the problem without losing transparency.

#### 3

uk: Output guardrail перевіряє відповідь, але під час streaming користувач уже бачить текст, який потім може бути заблоковано. Яке рішення збалансоване?
en: An output guardrail checks the answer, but during streaming the user already sees text that may later be blocked. Which solution is balanced?

- [ ] uk: Завжди буферизувати всю відповідь заради безпеки
  en: Always buffer the full answer: safety beats latency
- [ ] uk: Вимкнути output guardrail для стрімінгових відповідей
  en: Turn off the output guardrail for streamed answers
- [ ] uk: Перевіряти відповідь уже після показу і логувати порушення
  en: Check the answer after it is shown and log violations
- [x] uk: Буфер для ризикових сценаріїв, перевірка частинами для решти
  en: Buffer on high-risk surfaces, check in chunks elsewhere

why.uk: Буферизація дає повний контроль ціною TTFT, а streaming без перевірок показує заборонене. Зазвичай поєднують: ризикові сценарії перевіряють до показу, решту — частинами з можливістю прибрати текст і пояснити це користувачу.
why.en: Buffering gives full control at the cost of TTFT, while streaming without checks shows forbidden content. Teams usually combine both: high-risk surfaces are checked before display, the rest in chunks with the option to retract text and explain it to the user.

#### 4

uk: Фіча автозаповнення форм має 95% acceptance, але аудит знайшов багато помилок у прийнятих полях: люди тиснуть «Прийняти все» не читаючи. Що змінити?
en: A form auto-fill feature has 95% acceptance, but an audit found many errors in accepted fields: people press "Accept all" without reading. What should change?

- [x] uk: Підсвічувати сумнівні поля і вимагати їх підтвердження
  en: Highlight doubtful fields and require confirming them
- [ ] uk: Нічого, бо 95% acceptance означає, що фіча успішна
  en: Nothing, because 95% acceptance means the feature succeeds
- [ ] uk: Прибрати «Прийняти все» і вимагати підтвердження кожного поля
  en: Remove "Accept all" and require confirming every single field
- [ ] uk: Додати підказку, що AI може помилятися, біля кнопки
  en: Add a tooltip next to the button saying the AI can be wrong

why.uk: Це automation bias: висока acceptance без перевірки маскує помилки. Тертя має бути пропорційним ризику: важливі або сумнівні поля потребують уваги, а прості лишаються швидкими. Підтвердження кожного поля вбиває цінність, а підказку ігнорують.
why.en: This is automation bias: high acceptance without review hides errors. Friction should be proportional to risk: important or doubtful fields need attention while simple ones stay fast. Confirming every field kills the value, and a tooltip gets ignored.

#### 5

uk: Чат стримить Markdown-відповіді. Поки таблиця чи блок коду ще надходять, користувач бачить зламану розмітку, а макет стрибає. Яке рішення найкраще?
en: A chat streams Markdown answers. While a table or code block is still arriving, the user sees broken markup and the layout jumps. What is the best fix?

- [ ] uk: Вимкнути streaming для всіх відповідей, де є Markdown
  en: Turn off streaming for every answer that contains Markdown
- [ ] uk: Перерендерювати весь Markdown після кожного токена швидше
  en: Re-render all the Markdown faster after every single token
- [x] uk: Під час рендеру тимчасово закривати незавершений синтаксис
  en: Temporarily close unfinished syntax when rendering partial text
- [ ] uk: Заборонити моделі в prompt використовувати таблиці й код
  en: Tell the model in the prompt never to use tables or code

why.uk: Частковий текст — невалідний Markdown, тож рендерер тимчасово закриває ``` чи рядок таблиці, і блок росте на місці без стрибків. Вимкнення streaming втрачає швидкість, заборона таблиць і коду — корисний формат, а швидший рендер не виправляє зламаної розмітки.
why.en: Partial text is invalid Markdown, so the renderer temporarily closes the ``` or the table row, and the block grows in place without jumps. Turning off streaming loses speed, banning tables and code loses a useful format, and faster rendering does not fix broken markup.

#### 6

uk: Команда запускає агента, який відповідає на листи клієнтів. Як найрозумніше підходити до його автономії?
en: A team is launching an agent that replies to customer emails. What is the most sensible approach to its autonomy?

- [x] uk: Почати з чернеток на підтвердження, автономію давати за даними
  en: Start with drafts for approval, grant autonomy based on data
- [ ] uk: Одразу дати повну автономію, а за помилки вибачатися окремим листом
  en: Give full autonomy at once and apologise for errors in a separate email
- [ ] uk: Назавжди лишити підтвердження кожного листа, бо це найбезпечніше
  en: Keep approval of every email forever, because it is the safest option
- [ ] uk: Дати автономію лише в неробочий час, коли людей немає
  en: Grant autonomy only outside working hours, when no people are around

why.uk: Автономію нарощують поступово: спершу copilot-режим, де видно, як часто чернетки приймають без правок для кожного типу листа. Типи зі стабільно високою якістю переводять в автоматичний режим із лімітами і моніторингом, а ризикові лишаються на підтвердженні.
why.en: Autonomy is grown gradually: first a copilot mode that shows how often drafts are accepted unedited for each email type. Types with consistently high quality move to automatic mode with limits and monitoring, while risky ones stay on approval.

#### 7

uk: UI позначає відповіді як «висока впевненість» або «перевірте». Аудит показав, що серед «високої впевненості» 20% відповідей хибні. Що робити?
en: The UI labels answers as "high confidence" or "please check". An audit showed 20% of "high confidence" answers are wrong. What should you do?

- [ ] uk: Прибрати мітки зовсім, бо невизначеність неможливо показати чесно
  en: Remove the labels entirely, since uncertainty cannot be shown honestly
- [x] uk: Перекалібрувати поріг на розмічених даних і моніторити
  en: Recalibrate the threshold on labelled data and monitor it
- [ ] uk: Попросити модель у prompt бути обережнішою з оцінками впевненості
  en: Ask the model in the prompt to be more careful with its confidence ratings
- [ ] uk: Перейменувати мітку на «середня впевненість», лишивши поріг
  en: Rename the label to "medium confidence" and keep the threshold

why.uk: Мітка впевненості — обіцянка користувачу; якщо вона не відкалібрована, вона породжує надмірну довіру гірше за її відсутність. Поріг підбирають на розміченому наборі під цільову частку помилок і моніторять точність кожної мітки в production, бо розподіл запитів змінюється.
why.en: A confidence label is a promise to the user; if it is not calibrated it breeds overtrust worse than no label. The threshold is tuned on a labelled set to a target error rate, and each label's accuracy is monitored in production because the request mix shifts.

#### 8

uk: Модель стримить structured output у поля форми. Користувачі починають редагувати поле, яке ще генерується, і їхні правки перезаписуються. Яке рішення найкраще?
en: A model streams structured output into form fields. Users start editing a field that is still being generated, and their edits get overwritten. What is the best fix?

- [ ] uk: Вимкнути streaming і показувати форму лише після повної генерації
  en: Turn off streaming and show the form only after full generation
- [ ] uk: Блокувати всю форму до кінця генерації, а потім розблокувати
  en: Lock the whole form until generation ends, then unlock it
- [ ] uk: Зливати правки користувача з потоком моделі посимвольно
  en: Merge the user's edits with the model's stream character by character
- [x] uk: Позначати поле як «генерується» і відкривати після завершення
  en: Mark the field as generating and unlock it once complete

why.uk: Стан кожного поля має бути явним: заповнені поля вже можна редагувати, і модель їх більше не чіпає, а поточне показано як «генерується». Так зберігається виграш streaming, а правки користувача мають пріоритет над моделлю.
why.en: Each field's state should be explicit: completed fields are editable and the model no longer touches them, while the current one is shown as "generating". This keeps the benefit of streaming and gives user edits priority over the model.

#### 9

uk: Фінансовий асистент з імʼям, аватаром і теплим тоном підняв engagement, але дослідження показало, що користувачі виконують його поради без перевірки. Що змінити?
en: A finance assistant with a name, an avatar and a warm tone raised engagement, but research showed users act on its advice without checking. What should change?

- [ ] uk: Нічого, бо engagement — головна метрика успіху асистента
  en: Nothing, because engagement is the assistant's main success metric
- [ ] uk: Додати загальний дисклеймер у футер сторінки
  en: Add a general disclaimer to the page footer
- [ ] uk: Зробити тон ще впевненішим, щоб поради виконувались точніше
  en: Make the tone even more confident so advice is followed more precisely
- [x] uk: Пригасити персону, показувати межі й джерела при рішеннях
  en: Tone down the persona and show limits and sources at decision points

why.uk: Engagement, отриманий через надмірну довіру, у фінансах шкодить користувачу і бізнесу. Допомагає менш людиноподібна подача і калібрування довіри саме там, де людина ухвалює рішення: джерела, обмеження, рекомендація перевірити; футерний дисклеймер ніхто не читає.
why.en: Engagement won through overtrust harms both the user and the business in finance. What helps is a less human-like presentation and calibrating trust exactly where the person makes a decision: sources, limitations, a prompt to verify; nobody reads a footer disclaimer.

#### 10

uk: Кнопка Regenerate замінює відповідь новою. Користувачі скаржаться, що втратили кращий попередній варіант, і натискають Regenerate по 5–6 разів. Що змінити?
en: The Regenerate button replaces the answer with a new one. Users complain they lost a better earlier version, and they press Regenerate 5–6 times. What should change?

- [x] uk: Зберігати версії з перемикачем, а regenerate логувати як сигнал
  en: Keep versions with a switcher; log regenerations as a signal
- [ ] uk: Прибрати Regenerate, бо він лише збільшує витрати на токени
  en: Remove Regenerate, since it only increases token spending
- [ ] uk: Ставити `temperature=0`, щоб кожен regenerate давав ту саму відповідь
  en: Set `temperature=0` so every regeneration gives the same answer
- [ ] uk: Обмежити Regenerate до двох натискань на одну відповідь
  en: Limit Regenerate to two presses per answer

why.uk: Перемикач версій (1/3, 2/3) зберігає контроль користувача і не змушує його вгадувати знову. Часті regenerate — неявний сигнал, що перша відповідь не влучила, тож їх варто аналізувати за типами запитів; однакова відповідь щоразу позбавляє кнопку сенсу.
why.en: A version switcher (1/3, 2/3) keeps the user in control and does not force them to gamble again. Frequent regenerations are an implicit signal the first answer missed, so they are worth analysing by request type; the same answer every time makes the button pointless.

## Skill: ai-product-metrics

uk: Продуктові метрики AI-фіч
en: AI product metrics
requires: ai-product-discovery, online-eval, ai-ux

### Description

uk: Дерево метрик AI-фічі: outcome (task success, зекономлений час), adoption, engagement і retention, проксі якості (acceptance rate, частка правок після прийняття, regenerate, ескалації) та guardrail-метрики (скарги, шкідливі відповіді, latency, вартість). Фреймворк HEART і Goals-Signals-Metrics, схема продуктових подій, повʼязаних з трасами, self-selection bias і Goodhart's law; статистика A/B-тестів — у online-eval.
en: The metric tree of an AI feature: outcome (task success, time saved), adoption, engagement and retention, quality proxies (acceptance rate, post-acceptance edit share, regenerations, escalations) and guardrail metrics (complaints, harmful outputs, latency, cost). The HEART framework and Goals-Signals-Metrics, a product event schema linked to traces, self-selection bias and Goodhart's law; A/B test statistics live in online-eval.

### Sources

- [Google Research: Measuring the User Experience on a Large Scale (HEART)](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/)
- [Productivity Assessment of Neural Code Completion (arXiv 2205.06537)](https://arxiv.org/abs/2205.06537)
- [GitHub: REST API endpoints for Copilot metrics](https://docs.github.com/en/rest/copilot/copilot-metrics)
- [Eugene Yan: Patterns for Building LLM-based Systems & Products](https://eugeneyan.com/writing/llm-patterns/)
- [PostHog: LLM analytics](https://posthog.com/docs/llm-analytics)

### Tasks

- uk: Побудувати дерево метрик для однієї AI-фічі за HEART / Goals-Signals-Metrics: одна outcome-метрика, 2-3 метрики-драйвери і 3 guardrails, для кожної — точне визначення (чисельник, знаменник, вікно).
  en: Build a metric tree for one AI feature with HEART / Goals-Signals-Metrics: one outcome metric, 2-3 driver metrics and 3 guardrails, each with an exact definition (numerator, denominator, window).
- uk: Емітити ці 5 подій з trace id, назвою фічі та версіями prompt і моделі в таблицю PostgreSQL `product_events` з фічі з ai-ux, traces — у таблицю `traces` (або Langfuse). Готово, коли після 20 згенерованих підказок SQL JOIN за trace id знаходить trace для 100% подій. (Платний API, < $0.05.)
  en: Emit the 5 events with trace id, feature name and prompt and model versions into a PostgreSQL `product_events` table from the ai-ux feature, with traces in a `traces` table (or Langfuse). Done when after 20 generated suggestions a SQL JOIN on trace id finds a trace for 100% of events. (Paid API, < $0.05.)
- uk: Згенерувати скриптом синтетичні події для 500 користувачів у сегментах `free` і `pro` за схемою з Task 2 і SQL-запитом вивести таблицю acceptance rate і середньої нормалізованої edit distance за фічею та сегментом.
  en: Generate synthetic events for 500 users in `free` and `pro` segments with the Task 2 schema and output with SQL a table of acceptance rate and mean normalised edit distance per feature and segment.
- uk: На синтетичних даних з Task 3 (дати за 8 тижнів) побудувати SQL-запитами воронку adoption з кількістю й конверсією на кожному кроці і таблицю тижневої когортної retention.
  en: On the Task 3 synthetic data (8 weeks of dates), build with SQL the adoption funnel with counts and conversion per step, and a weekly cohort retention table.
- uk: Згенерувати синтетичні дані, де досвідчені користувачі частіше вмикають AI і й так швидші, а справжній ефект AI — −10% часу; порахувати ефект наївно (opt-in vs решта) і на випадковій holdout-групі і пояснити в 3–5 реченнях, чому наївна оцінка завищена.
  en: Generate synthetic data where experienced users opt in more and are faster anyway, and the true AI effect is −10% task time; compute the effect naively (opted in vs. the rest) and on a random holdout, and explain in 3–5 sentences why the naive estimate is inflated.
- uk: Скрипт (або SQL view + Metabase) виводить щотижневий scorecard з синтетичних даних: outcome, драйвери, guardrails (частка скарг, частка заблокованих відповідей, p95 latency, вартість задачі) з порогом і власником; при порушенні порогу пише алерт (stdout або Slack webhook). Перевірити на тижні з навмисно завищеним p95.
  en: A script (or a SQL view + Metabase) outputs a weekly scorecard from the synthetic data: outcome, drivers, guardrails (complaint rate, blocked share, p95 latency, cost per task), each with a threshold and owner; on a breach it emits an alert (stdout or a Slack webhook). Verify on a week with a deliberately inflated p95.

### Project

uk: Шар метрик для асистента чернеток з проєкту ai-ux, наповнений його реальними подіями і синтетичними подіями 500 користувачів у сегментах `free` і `pro` за 8 тижнів (як у Task 3–4): (1) схема продуктових подій емітується з frontend і backend у таблицю `product_events`, і SQL-перевірка знаходить трасу за trace id для 100% подій; (2) SQL-моделі для воронки adoption, 4-тижневої когортної retention, acceptance і частки правок за сегментами; (3) дашборд (Metabase або notebook) з outcome-метрикою, 2–3 драйверами і щонайменше 3 guardrails, кожна з порогом і власником; (4) письмовий розбір одного змодельованого релізу (нова версія prompt у синтетичних даних) з таблицею метрик дашборду до і після, включно з випадком, коли проксі-метрика (наприклад, acceptance) рухалася протилежно до outcome. (Платний API, < $0.05.)
en: A metrics layer for the ai-ux reply-draft assistant, filled with its real events plus 8 weeks of synthetic events for 500 users in `free` and `pro` segments (as in Tasks 3–4): (1) the product event schema is emitted from the frontend and backend into a `product_events` table, and a SQL check finds a trace by trace id for 100% of events; (2) SQL models for the adoption funnel, 4-week cohort retention, acceptance and edit share by segment; (3) a dashboard (Metabase or a notebook) with an outcome metric, 2–3 drivers and at least 3 guardrails, each with a threshold and an owner; (4) a written review of one simulated release (a new prompt version in the synthetic data) with a before/after table of the dashboard metrics, including a case where a proxy metric (for example, acceptance) moved opposite to the outcome. (Paid API, < $0.05.)

### Quiz: basic

#### 1

uk: Яка з метрик є метрикою adoption для AI-фічі?
en: Which of these is an adoption metric for an AI feature?

- [ ] uk: Частка відповідей, які користувачі оцінили thumbs up
  en: The share of answers that users rated thumbs up
- [ ] uk: p95 latency відповіді асистента на кожен запит від користувача
  en: The p95 latency of the assistant's answer to each user request
- [x] uk: Частка eligible активних користувачів, що хоч раз спробували фічу
  en: Share of eligible active users who tried the feature at least once
- [ ] uk: Середня вартість однієї виконаної задачі
  en: The average cost of one completed task

why.uk: Adoption показує, яка частка тих, кому фіча доступна, почала нею користуватися. Thumbs up — сигнал задоволеності, latency і вартість — guardrails.
why.en: Adoption shows what share of the people who have access to the feature started using it. Thumbs up is a satisfaction signal; latency and cost are guardrails.

#### 2

uk: Яка метрика в дослідженні GitHub Copilot (arXiv 2205.06537) найкраще корелювала з продуктивністю, яку відчували розробники?
en: Which metric in the GitHub Copilot study (arXiv 2205.06537) correlated best with the productivity developers perceived?

- [x] uk: Acceptance rate показаних completions
  en: The acceptance rate of shown completions
- [ ] uk: Частка прийнятого коду, що лишився незмінним
  en: The share of accepted code that stayed unchanged
- [ ] uk: Загальна кількість показаних completions
  en: The total number of completions shown
- [ ] uk: Середня довжина completion у символах
  en: The average completion length in characters

why.uk: Дослідження показало, що acceptance rate прогнозує субʼєктивну продуктивність краще, ніж метрики збереження коду (persistence). Водночас це результат для конкретного продукту, а не універсальний закон.
why.en: The study found that acceptance rate predicts perceived productivity better than code persistence measures. It is, however, a result for one specific product, not a universal law.

#### 3

uk: Чому acceptance rate небезпечно робити єдиною головною метрикою?
en: Why is it risky to make acceptance rate the single headline metric?

- [ ] uk: Бо його неможливо виміряти без A/B-тесту
  en: Because it cannot be measured without an A/B test
- [ ] uk: Бо він завжди низький для LLM-фіч
  en: Because it is always low for LLM features
- [ ] uk: Бо він залежить від ціни токенів для обраної моделі
  en: Because it depends on the provider's token prices for each model
- [x] uk: Бо прийняте можуть потім сильно переписати або видалити
  en: Because accepted output may later be heavily rewritten or deleted

why.uk: Прийняття — лише перший крок: якщо людина потім переписує більшість тексту, цінність мала. Тому acceptance доповнюють часткою правок і outcome-метрикою.
why.en: Acceptance is only the first step: if the person then rewrites most of the text, the value is small. That is why acceptance is paired with an edit share and an outcome metric.

#### 4

uk: Що таке guardrail-метрика в продуктовій аналітиці?
en: What is a guardrail metric in product analytics?

- [ ] uk: Головна метрика успіху, яку команда оптимізує й звітує щоспринту
  en: The main success metric the team optimises and reports each sprint
- [x] uk: Метрика, що не має погіршитися, поки оптимізують головну
  en: A metric that must not get worse while the main one improves
- [ ] uk: Метрика, яку рахують лише за логами та алертами guardrail-моделі
  en: A metric computed only from the guardrail model's logs and alerts
- [ ] uk: Метрика, яку перевіряють лише офлайн на golden set перед релізом
  en: A metric checked only offline on a golden set before each release

why.uk: Guardrail-метрики (скарги, latency, вартість, частка шкідливих відповідей) захищають від покращення однієї цифри ціною інших. Назва збігається з guardrails для LLM, але поняття ширше.
why.en: Guardrail metrics (complaints, latency, cost, share of harmful outputs) protect against improving one number at the expense of others. The name matches LLM guardrails, but the concept is broader.

#### 5

uk: Нормалізована edit distance між AI-чернеткою і відправленим текстом у середньому 0.6. Що це найімовірніше означає?
en: The normalised edit distance between the AI draft and the sent text averages 0.6. What does this most likely mean?

- [ ] uk: Чернетки високої якості, бо користувачі активно їх правлять
  en: The drafts are high quality, as users actively edit them
- [ ] uk: Модель надто повільна, і користувачі пишуть самі
  en: The model is too slow, so users write their own text
- [x] uk: Чернетки потребують великих змін, тож користь від них обмежена
  en: The drafts need big changes, so their benefit is limited
- [ ] uk: Фіча дешева, бо користувачі генерують менше тексту
  en: The feature is cheap, because users generate less text

why.uk: Велика частка змін означає, що значну частину роботи людина робить сама. Варто розібрати, що саме змінюють: факти, тон чи довжину — це вкаже, що покращувати.
why.en: A large share of changes means the person does much of the work themselves. It is worth analysing what exactly changes, facts, tone or length, as that shows what to improve.

#### 6

uk: Користувачі, які увімкнули AI-фічу, мають на 30% вищу retention, ніж ті, хто не увімкнув. Який висновок коректний?
en: Users who turned on the AI feature have 30% higher retention than those who did not. Which conclusion is correct?

- [ ] uk: Фіча підвищує retention на 30%, і це можна одразу закласти в бізнес-план
  en: The feature raises retention by 30%, and this can go straight into the plan
- [x] uk: Причинність не доведена: активніші люди частіше вмикають нові фічі
  en: Causality is not proven: engaged people turn on new features more often
- [ ] uk: Фіча підвищує retention, але ефект трохи менший за 30%
  en: The feature raises retention, but the effect is a bit below 30%
- [ ] uk: Фіча ніяк не впливає на retention, бо така різниця неправдоподібно велика
  en: The feature does not affect retention, because the gap is implausibly large

why.uk: Це self-selection: ті, хто сам обирає нову фічу, і так відрізняються від решти. Причинний ефект оцінюють через рандомізований holdout або A/B-тест.
why.en: This is self-selection: people who choose a new feature themselves already differ from the rest. The causal effect is estimated with a randomised holdout or an A/B test.

#### 7

uk: Команда будує метрики нової AI-фічі за Goals-Signals-Metrics. З чого починають?
en: A team builds metrics for a new AI feature using Goals-Signals-Metrics. Where do they start?

- [ ] uk: Зі списку подій, які вже логуються в аналітиці
  en: With the list of events already logged in analytics
- [x] uk: З того, чого фіча має досягти для користувача
  en: With what the feature should achieve for the user
- [ ] uk: З вибору дашборда і порогів для алертів
  en: With choosing a dashboard and alert thresholds
- [ ] uk: З метрик, які найлегше покращити до релізу
  en: With the metrics that are easiest to improve before release

why.uk: Спочатку формулюють ціль, потім сигнали — поведінку, що показує успіх чи провал, — і лише тоді конкретні метрики. Якщо почати з наявних подій, міряють те, що зручно, а не те, що важливо.
why.en: First you state the goal, then the signals (behaviour that shows success or failure), and only then the concrete metrics. Starting from existing events measures what is convenient rather than what matters.

#### 8

uk: Після зміни prompt частка відповідей чат-асистента, після яких користувач натискає Regenerate, зросла з 5% до 15%. Що це найімовірніше означає?
en: After a prompt change the share of chat assistant answers after which the user clicks Regenerate rose from 5% to 15%. What does this most likely mean?

- [ ] uk: Користувачам подобається порівнювати кілька варіантів відповіді
  en: Users enjoy comparing several versions of each answer they get
- [ ] uk: Engagement зріс, тож новий prompt працює краще
  en: Engagement went up, so the new prompt works better
- [ ] uk: Нічого: regenerate не повʼязаний з якістю відповіді
  en: Nothing: regenerate is unrelated to answer quality
- [x] uk: Перша відповідь частіше не влаштовує: якість, ймовірно, впала
  en: The first answer fails more often: quality likely fell

why.uk: Regenerate — неявний сигнал незадоволеності першою відповіддю. Різкий ріст після зміни prompt — привід розібрати вибірку таких розмов, а не зараховувати додаткові генерації до engagement.
why.en: Regenerate is an implicit signal of dissatisfaction with the first answer. A sharp rise after a prompt change is a reason to review a sample of those conversations, not to count the extra generations as engagement.

#### 9

uk: Яка north-star метрика найкраще підходить для фічі, що пише підсумки зустрічей?
en: Which north-star metric best fits a feature that writes meeting summaries?

- [x] uk: Зустрічі за тиждень, чий підсумок поширили або використали
  en: Weekly meetings whose summary was shared or used
- [ ] uk: Загальна кількість підсумків, згенерованих автоматично за тиждень
  en: Total number of summaries generated automatically each week
- [ ] uk: ROUGE підсумків на тестовому наборі стенограм зустрічей
  en: ROUGE of the summaries on a test set of meeting transcripts
- [ ] uk: Середня довжина підсумку в словах на одну зустріч
  en: Average summary length in words per meeting

why.uk: North star має відображати цінність, яку отримує користувач: підсумок, який ніхто не відкрив, нічого не дав. Кількість генерацій — це активність, ROUGE — офлайн-проксі, а довжина не означає якості.
why.en: A north star should reflect the value the user gets: a summary nobody opened delivered nothing. Generation count is activity, ROUGE is an offline proxy, and length does not mean quality.

#### 10

uk: Яка з метрик — типова vanity metric для AI-асистента?
en: Which of these is a typical vanity metric for an AI assistant?

- [ ] uk: Частка задач, завершених з допомогою асистента за тиждень
  en: Share of tasks completed with the assistant's help per week
- [ ] uk: Retention користувачів фічі на четвертому тижні після старту
  en: Feature user retention in the fourth week after first use
- [x] uk: Сумарна кількість відповідей асистента з моменту запуску
  en: Total number of assistant answers since launch
- [ ] uk: Частка розмов, що закінчилися ескалацією до людини
  en: Share of conversations that ended in escalation to a person

why.uk: Кумулятивний лічильник лише росте, хай що відбувається з якістю, тому гарно виглядає на слайді, але не допомагає ухвалювати рішення. Інші три метрики можуть погіршитися, тому щось показують.
why.en: A cumulative counter only goes up whatever happens to quality, so it looks good on a slide but does not help make decisions. The other three metrics can get worse, so they tell you something.

#### 11

uk: Навіщо додавати версії prompt і моделі до подій `ai_suggestion_accepted` і `ai_suggestion_dismissed`?
en: Why add the prompt and model versions to the `ai_suggestion_accepted` and `ai_suggestion_dismissed` events?

- [ ] uk: Щоб провайдер моделі міг порахувати рахунок за токени
  en: So the model provider can compute the token bill
- [x] uk: Щоб порівнювати acceptance між релізами prompt і моделей
  en: To compare acceptance across prompt and model releases
- [ ] uk: Щоб пізніше відтворити відповідь з ідентичним результатом
  en: To reproduce the answer later with an identical result
- [ ] uk: Щоб аналітика не зберігала персональні дані користувачів
  en: So analytics does not store users' personal data

why.uk: Без версій у подіях не видно, який реліз prompt чи моделі змінив поведінку користувачів, особливо під час поступового rollout. Ідентичне відтворення не гарантоване навіть з тією самою версією.
why.en: Without versions in the events you cannot see which prompt or model release changed user behaviour, especially during a gradual rollout. Identical reproduction is not guaranteed even with the same version.

#### 12

uk: Новий prompt підняв офлайн-оцінку на golden set з 85% до 90%, але task success у продакшені не змінився. Яке пояснення найімовірніше?
en: A new prompt raised the offline score on the golden set from 85% to 90%, but task success in production did not change. What is the most likely explanation?

- [ ] uk: Офлайн-оцінка завжди точніша, тож продакшен-метрику явно порахували з помилкою
  en: Offline scores are always more accurate, so the production metric is miscounted
- [ ] uk: Ефект проявиться в продакшені сам собою через кілька місяців
  en: The effect will show up in production by itself after a few months
- [ ] uk: Golden set завеликий, тому дрібні покращення в ньому губляться
  en: The golden set is too large, so small improvements get lost in it
- [x] uk: Golden set чи офлайн-метрика погано відображають реальні запити й цінність
  en: The golden set or offline metric poorly reflects real queries and value

why.uk: Офлайн-оцінка — це проксі: якщо набір не схожий на продакшен-трафік або метрика оцінює не те, що важливо користувачу, покращення не переноситься. Розрив між офлайн і онлайн — сигнал оновити набір і перевірити саму метрику.
why.en: An offline score is a proxy: if the set does not resemble production traffic or the metric scores something users do not care about, the gain does not carry over. A gap between offline and online is a signal to refresh the set and check the metric itself.

#### 13

uk: Підказки почали показувати лише за високої впевненості моделі, і acceptance rate зріс з 25% до 40%. Що перевірити, перш ніж святкувати?
en: Suggestions are now shown only when the model is highly confident, and acceptance rate rose from 25% to 40%. What should you check before celebrating?

- [x] uk: Чи не впала кількість прийнятих підказок на користувача
  en: Whether the number of accepted suggestions per user fell
- [ ] uk: Чи зросла кількість показаних підказок на одного користувача
  en: Whether the number of suggestions shown per user went up
- [ ] uk: Чи залишилась незмінною середня довжина підказки
  en: Whether the average suggestion length stayed the same
- [ ] uk: Чи стала модель відповідати швидше після зміни
  en: Whether the model started answering faster after the change

why.uk: Acceptance rate — частка від показаних: менший знаменник піднімає її, навіть коли користувач отримує менше допомоги. Тому дивляться і на абсолютну кількість прийнятих підказок, і на outcome.
why.en: Acceptance rate is a share of suggestions shown: a smaller denominator raises it even when the user gets less help. That is why you also look at the absolute number of accepted suggestions and at the outcome.

#### 14

uk: Воронка adoption: 100% eligible → 12% побачили точку входу → 9% спробували → 6% повернулися протягом 7 днів. Де головна проблема?
en: Adoption funnel: 100% eligible → 12% saw the entry point → 9% tried → 6% returned within 7 days. Where is the main problem?

- [ ] uk: У якості відповідей, бо мало хто повертається
  en: In answer quality, since few people come back
- [ ] uk: У latency, бо користувачі не дочікуються відповіді
  en: In latency, since users do not wait for the answer
- [x] uk: У помітності: більшість просто не бачить фічу
  en: In discoverability: most users never see the feature
- [ ] uk: У ціні, бо фіча доступна лише на платному плані
  en: In price, since the feature is only on the paid plan

why.uk: Найбільша втрата — між eligible і «побачили»: 88% користувачів не дійшли до точки входу. З тих, хто побачив, 75% спробували, а з них дві третини повернулися, тож якість не головне вузьке місце.
why.en: The biggest drop is between eligible and "saw": 88% of users never reached the entry point. Of those who saw it, 75% tried it and two thirds of them returned, so quality is not the main bottleneck.

#### 15

uk: До якої категорії HEART належить метрика «частка користувачів, які користуються фічею на 4-му тижні після першого використання»?
en: Which HEART category does "the share of users who use the feature in week 4 after first use" belong to?

- [ ] Engagement
- [ ] Adoption
- [ ] Task success
- [x] Retention

why.uk: Retention у HEART показує, чи повертаються ті, хто вже почав користуватися. Engagement — інтенсивність використання, Adoption — нові користувачі фічі, Task success — ефективність виконання задач.
why.en: Retention in HEART shows whether people who already started using the feature keep coming back. Engagement is intensity of use, Adoption is new users of the feature, Task success is how effectively tasks get done.

### Quiz: advanced

#### 1

uk: Щоб підняти acceptance rate, команда зробила підказки коротшими. Acceptance зріс, а зекономлений час на задачу впав. Який висновок?
en: To raise acceptance rate, the team made suggestions shorter. Acceptance went up, but time saved per task went down. What is the lesson?

- [ ] uk: Повернути довгі підказки, бо acceptance — хибна метрика для такої фічі
  en: Bring back long suggestions, because acceptance is the wrong metric for this feature
- [ ] uk: Залишити зміну, бо acceptance напряму відображає якість
  en: Keep the change, because acceptance directly reflects quality
- [ ] uk: Перестати вимірювати time saved, бо він надто шумний
  en: Stop measuring time saved, because it is too noisy
- [x] uk: Проксі оптимізували окремо від outcome: дивитися на обидва разом
  en: The proxy was optimised apart from the outcome: track both together

why.uk: Це Goodhart's law: коли проксі стає ціллю, його можна покращити без реальної користі. Acceptance лишається корисним драйвером, але рішення приймають за outcome-метрикою, з якою проксі має рухатися в один бік.
why.en: This is Goodhart's law: once a proxy becomes a target, it can improve without real benefit. Acceptance stays a useful driver, but decisions are made on the outcome metric, which the proxy should move together with.

#### 2

uk: Після запуску WAU AI-фічі різко зросли, а потім впали. Яка метрика найкраще покаже, чи фіча має довгострокову цінність?
en: After launch the feature's WAU spiked and then fell. Which metric best shows whether the feature has lasting value?

- [x] uk: Чи виходить когортна retention на плато після кількох тижнів
  en: Whether cohort retention flattens into a plateau after a few weeks
- [ ] uk: Сумарна кількість запитів до фічі з дня запуску від усіх користувачів
  en: The total number of feature requests since launch day, across all users
- [ ] uk: Частка thumbs up у перший тиждень після запуску
  en: The thumbs-up share in the first week after launch
- [ ] uk: Пікове значення WAU, досягнуте після анонсу та запускової кампанії
  en: The peak WAU value reached after the announcement and launch campaign

why.uk: Сплеск після анонсу — це цікавість. Якщо частка кожної когорти, що продовжує користуватися фічею, стабілізується на ненульовому рівні, фіча стала звичкою; якщо падає до нуля — ні.
why.en: A spike after an announcement is curiosity. If the share of each cohort that keeps using the feature stabilises at a non-zero level, the feature has become a habit; if it falls to zero, it has not.

#### 3

uk: Яку outcome-метрику обрати для фічі, що пише чернетки відповідей агентам підтримки?
en: Which outcome metric should you pick for a feature that drafts replies for support agents?

- [ ] uk: Кількість чернеток, згенерованих за день для всіх агентів і черг
  en: The number of drafts generated per day across all agents and queues
- [ ] uk: Частка чернеток, які агенти оцінили thumbs up
  en: The share of drafts that agents rated thumbs up
- [x] uk: Час вирішення і reopen rate тікетів з чернетками та без
  en: Resolution time and reopen rate for tickets with vs without drafts
- [ ] uk: Середня кількість токенів на одну згенеровану чернетку за день
  en: The average number of tokens spent per generated draft per day

why.uk: Outcome має відображати мету бізнесу і користувача: швидше вирішувати тікети без втрати якості. Кількість чернеток — активність, thumbs up — задоволеність, токени — вартість.
why.en: The outcome should reflect the business and user goal: resolve tickets faster without losing quality. Draft count is activity, thumbs up is satisfaction, tokens are cost.

#### 4

uk: Чат-асистент не має явного сигналу «задачу виконано». Як виміряти task success?
en: A chat assistant has no explicit "task done" signal. How do you measure task success?

- [ ] uk: Вважати успішними розмови довші за 10 ходів, бо engagement високий
  en: Count conversations longer than 10 turns as success, because engagement is high
- [ ] uk: Брати середню тривалість сесії як повноцінну заміну явного сигналу task success
  en: Use average session length as a substitute for an explicit task-success signal
- [x] uk: Через подальшу дію (процес завершено, без ескалації) плюс розмітку вибірки
  en: Via the downstream action (workflow done, no escalation) plus a labelled sample
- [ ] uk: Питати оцінку після кожного повідомлення, а її відсутність вважати успіхом
  en: Ask for a rating after every message and treat a missing rating as success

why.uk: Довга розмова може означати і цінність, і те, що асистент не справляється. Надійніше визначити успіх через подальшу поведінку і калібрувати його розміткою вибірки розмов людьми або judge.
why.en: A long conversation can mean value or that the assistant is struggling. It is more reliable to define success by downstream behaviour and calibrate it by having people or a judge label a sample of conversations.

#### 5

uk: AI-фіча пише чернетки документів у спільному workspace команди. A/B-тест рандомізує окремих користувачів. Яка проблема і як її вирішити?
en: An AI feature drafts documents in a team's shared workspace. The A/B test randomises individual users. What is the problem and how do you fix it?

- [ ] uk: Вибірка замала; треба рандомізувати окремі запити
  en: The sample is too small; randomise individual requests instead
- [ ] uk: Проблеми немає: рандомізація за користувачем завжди коректна
  en: There is no problem: randomising by user is always correct
- [x] uk: Контроль бачить AI-тексти колег; рандомізувати за workspace
  en: Control sees teammates' AI docs; randomise by workspace
- [ ] uk: Це novelty effect; треба лише подовжити тест до місяця
  en: It is a novelty effect; just extend the test to a month

why.uk: Коли групи впливають одна на одну (interference), контроль «заражений» і різниця між варіантами занижена. Рандомізація кластерами (workspace, команда) прибирає це ціною меншої кількості незалежних одиниць і ширших довірчих інтервалів.
why.en: When groups affect each other (interference), the control is "contaminated" and the difference between variants is understated. Cluster randomisation (workspace, team) removes this at the cost of fewer independent units and wider confidence intervals.

#### 6

uk: Кожен A/B-тест AI-фіч триває 2 тижні й показує невеликий виграш, а за рік бізнес-метрика майже не змінилася. Що допоможе виміряти сукупний ефект?
en: Every A/B test of AI features runs 2 weeks and shows a small win, yet over a year the business metric barely moved. What helps measure the cumulative effect?

- [x] uk: Довгий holdout: мала група без нових AI-фіч
  en: A long holdout: a small group with no new AI features
- [ ] uk: Сумувати виграші всіх тестів за рік і звітувати суму
  en: Sum the wins of all the year's tests and report the total
- [ ] uk: Запускати тести частіше, щоб накопичити більше виграшів
  en: Run tests more often to accumulate more wins
- [ ] uk: Перейти на офлайн-оцінку, бо вона стабільніша за A/B
  en: Switch to offline eval, since it is more stable than A/B tests

why.uk: Короткі тести переоцінюють ефекти (novelty, winner's curse), а виграші окремих тестів не обовʼязково додаються. Глобальний holdout протягом кварталів порівнює накопичений продукт з базовим; ціна — частина користувачів довше живе без покращень.
why.en: Short tests overestimate effects (novelty, winner's curse), and the wins of separate tests do not necessarily add up. A global holdout over quarters compares the accumulated product with the baseline; the cost is that some users go longer without improvements.

#### 7

uk: Після оновлення бота підтримки deflection (розмови без передачі людині) зріс з 30% до 45%, CSAT опитаних не змінився, а частка повторних звернень протягом 7 днів зросла вдвічі. Як оцінити реліз?
en: After a support bot update, deflection (conversations not handed to a person) rose from 30% to 45%, surveyed CSAT did not change, and the share of repeat contacts within 7 days doubled. How do you assess the release?

- [ ] uk: Успіх: deflection — головна метрика, а CSAT стабільний
  en: A success: deflection is the main metric and CSAT is stable
- [ ] uk: Нейтрально: повторні звернення не стосуються бота
  en: Neutral: repeat contacts have nothing to do with the bot
- [ ] uk: Успіх, якщо зекономлені години агентів перевищують витрати на inference
  en: A success if the agent hours saved exceed the inference spend
- [x] uk: Частина «deflected» здалася; міряти вирішення без повторного звернення
  en: Some "deflected" users gave up; count no-repeat resolutions

why.uk: Розмова без передачі людині не означає, що проблему вирішено: людина могла здатися і звернутися знову іншим каналом, а CSAT бачить лише тих, хто відповів на опитування. Надійніша outcome-метрика — вирішення без повторного звернення за вікно, а deflection лишається драйвером.
why.en: A conversation without a handoff does not mean the problem was solved: the person may have given up and come back through another channel, and CSAT only sees those who answered the survey. A more reliable outcome metric is resolution without a repeat contact within a window, with deflection kept as a driver.

#### 8

uk: Команда хоче ухвалювати рішення про реліз лише за офлайн-метрикою, без A/B-тестів. Як перевірити, чи їй можна довіряти?
en: The team wants to make release decisions on an offline metric alone, without A/B tests. How do you check whether it can be trusted?

- [ ] uk: Переконатися, що офлайн-метрика має малу дисперсію між запусками
  en: Confirm the offline metric has low variance between runs
- [x] uk: Чи її зміни на минулих релізах передбачали зміни outcome онлайн
  en: Whether its past release deltas predicted online outcome deltas
- [ ] uk: Порахувати її на більшому golden set, щоб звузити інтервал
  en: Compute it on a larger golden set to narrow the interval
- [ ] uk: Узгодити її визначення з продакт-менеджером і зафіксувати поріг
  en: Agree its definition with the product manager and fix a threshold

why.uk: Стабільність і точність не означають валідності: метрика може стабільно міряти не те. Якщо на історичних релізах напрям і величина офлайн-змін узгоджувалися з онлайн-outcome, нею можна відсіювати кандидатів, а великі зміни все одно перевіряють онлайн.
why.en: Stability and precision do not mean validity: a metric can stably measure the wrong thing. If on past releases the direction and size of offline changes matched the online outcome, it can be used to screen candidates, while big changes are still checked online.

#### 9

uk: Після релізу загальний task success впав з 78% до 74%, хоча всередині кожного інтенту він зріс. Водночас нова точка входу привела багато складних запитів. Який висновок?
en: After a release overall task success fell from 78% to 74%, although it rose within every intent. At the same time a new entry point brought many hard requests. What is the conclusion?

- [x] uk: Зсув суміші інтентів; оцінювати за інтентами чи з поправкою
  en: The intent mix shifted; evaluate per intent or adjust for the mix
- [ ] uk: Реліз погіршив якість, бо загальна метрика важливіша за сегменти
  en: The release hurt quality, because the overall metric outranks segments
- [ ] uk: Дані зібрано з помилкою, бо так математично неможливо
  en: The data is wrong, since this is mathematically impossible
- [ ] uk: Треба відкотити нову точку входу, бо вона знижує success
  en: Roll back the new entry point, because it lowers success

why.uk: Це парадокс Сімпсона: частка складних запитів зросла, тож середнє впало, хоча кожен сегмент покращився. Тому метрики сегментують за інтентом і окремо стежать за складом трафіку.
why.en: This is Simpson's paradox: the share of hard requests grew, so the average fell even though every segment improved. That is why metrics are segmented by intent and the traffic mix is tracked separately.

#### 10

uk: Частку правок після прийняття для prompt A виміряли через 30 секунд після прийняття (5%), а для prompt B — у момент збереження документа (50%). Який висновок?
en: The post-acceptance edit share was measured 30 seconds after acceptance for prompt A (5%) and at document save for prompt B (50%). What is the conclusion?

- [ ] uk: Prompt B значно гірший, тож треба повернутися до A
  en: Prompt B is much worse, so switch back to A
- [ ] uk: Усереднити два значення, щоб отримати загальну частку правок
  en: Average the two values to get an overall edit share
- [x] uk: Числа непорівнянні: виміряти обидва в одному фіксованому вікні
  en: The numbers are not comparable: measure both in one fixed window
- [ ] uk: Prompt A кращий, бо ранній замір точніше показує якість AI
  en: Prompt A is better, as an early measurement shows AI quality more precisely

why.uk: Частка правок сильно залежить від вікна: за 30 секунд людина ще не перечитала текст, а до збереження встигає змінити більше, зокрема й не через AI. Дослідження Copilot теж міряло persistence через 30, 120, 300 і 600 секунд, тому вікно обирають під фічу і фіксують для всіх версій.
why.en: Edit share depends heavily on the window: within 30 seconds the person has not reread the text, while by save time they have changed more, including edits unrelated to the AI. The Copilot study likewise measured persistence after 30, 120, 300 and 600 seconds, so the window is chosen per feature and kept fixed across versions.

## Skill: ai-unit-economics

uk: Unit economics AI-фіч
en: AI unit economics
requires: llm-cost-latency, agent-architecture

### Description

uk: Вартість задачі, активного користувача і акаунта з урахуванням retries, tool loops, retrieval, інфраструктури та людського review; gross margin AI-фічі і розподіл витрат між користувачами. Моделі ціноутворення (seat, usage або credits, outcome-based, гібрид), бюджетні ліміти на користувача і план з поступовою деградацією, прогноз витрат при зміні цін і навантаження.
en: Cost per task, per active user and per account including retries, tool loops, retrieval, infrastructure and human review; the gross margin of an AI feature and how spend is distributed across users. Pricing models (seat, usage or credits, outcome-based, hybrid), budget caps per user and plan with graceful degradation, and forecasting spend as prices and load change.

### Sources

- [a16z: The New Business of AI (and How It's Different From Traditional Software)](https://a16z.com/the-new-business-of-ai-and-how-its-different-from-traditional-software/)
- [OpenAI: API pricing](https://developers.openai.com/api/docs/pricing)
- [Anthropic: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Anthropic: Usage and Cost API](https://platform.claude.com/docs/en/manage-claude/usage-cost-api)
- [Stripe: Usage-based billing](https://docs.stripe.com/billing/subscriptions/usage-based)
- [LiteLLM: Budgets and rate limits for users](https://docs.litellm.ai/docs/proxy/users)

### Tasks

- uk: Для support-агента з agent-architecture скласти таблицю (spreadsheet чи Python) вартості однієї задачі за поточними цінами провайдера: LLM-виклики з retries і tool loops, embeddings і retrieval, vector DB і compute, людський review (припущення: 10% задач по 3 хв); вивести вартість задачі і 2 головні драйвери з їхньою часткою.
  en: For the agent-architecture support agent, build a cost table (spreadsheet or Python) at current provider prices: LLM calls with retries and tool loops, embeddings and retrieval, vector DB and compute, human review (assume 10% of tasks at 3 min); output cost per task and the 2 main drivers with their share.
- uk: За логами eval-прогону агента (15 сценаріїв × 5 runs з agent-architecture, Task 6) порахувати вартість успішної задачі поряд з вартістю виклику і пояснити різницю 2–3 реченнями.
  en: From the agent eval run logs (15 scenarios × 5 runs from agent-architecture Task 6), compute cost per successful task next to cost per call and explain the gap in 2–3 sentences.
- uk: Згенерувати синтетичне місячне використання 1000 користувачів (lognormal кількість задач) з вартістю задачі з Task 1, побудувати гістограму, вивести p50, p90, p99, max і частку витрат топ 1%.
  en: Generate synthetic monthly usage for 1000 users (lognormal task counts) with the Task 1 cost per task, plot a histogram, and print p50, p90, p99, max and the top-1% share of spend.
- uk: Задати 2 плани ($20 і $50 seat на місяць), на даних з Task 3 порахувати gross margin кожного і вивести кількість задач на місяць, з якої користувач стає збитковим.
  en: Define 2 plans ($20 and $50 monthly seat), compute each plan's gross margin on the Task 3 data, and print the monthly task count at which a user becomes unprofitable.
- uk: Реалізувати на backend місячні бюджети на користувача: soft limit (попередження на 80%, перехід на меншу модель) і hard limit (блок з пропозицією апгрейду), з інтеграційними тестами.
  en: Implement monthly per-user budgets on the backend: a soft limit (a warning at 80%, a switch to a smaller model) and a hard limit (a block with an upgrade offer), with integration tests.
- uk: Таблиця «фіча → credits» за виміряною вартістю, ціна credit під маржу 70%, використання відправляється в Stripe meters у test mode (потрібен безкоштовний акаунт Stripe). Готово, коли після 10 тестових задач meter event summary тестового клієнта збігається з очікуваною сумою.
  en: A "feature → credits" table from measured cost, a credit price for a 70% margin, and usage reported to Stripe meters in test mode (a free Stripe account is needed). Done when after 10 test tasks the test customer's meter event summary matches the expected total.

### Project

uk: Unit economics support-агента з agent-architecture як фічі SaaS-продукту: (1) модель вартості успішної задачі за логами його eval-прогонів (agent-architecture Task 6 або прогони L3-проєкту) з розбивкою за компонентами (LLM-виклики з retries, retrieval, інфраструктура, human review) і двома головними драйверами з їхньою часткою; (2) на 1000 синтетичних користувачів (Task 3) таблиця маржі для планів $20 і $50, розподіл витрат на користувача (p50, p90, p99, max, частка топ-1%) і кількість задач на місяць, з якої користувач стає збитковим; (3) місячні бюджети на користувача і план із soft limit (попередження, менша модель) і hard limit (блок із пропозицією апгрейду), покриті тестами; (4) пропозиція ціноутворення (seat, credits або гібрид) з таблицею маржі за планами при зміні ціни моделі на +/-50% і втричі вищому використанні топ-децилю.
en: Unit economics for the agent-architecture support agent as a SaaS feature: (1) a cost-per-successful-task model from its eval run logs (agent-architecture Task 6 or the L3 project runs) with a breakdown by component (LLM calls with retries, retrieval, infrastructure, human review) and the top 2 drivers with their share; (2) on 1,000 synthetic users (Task 3), a margin table for the $20 and $50 plans, the per-user cost distribution (p50, p90, p99, max, top-1% share) and the monthly task count at which a user becomes unprofitable; (3) monthly per-user and per-plan budgets with a soft limit (a warning, a smaller model) and a hard limit (a block with an upgrade offer), covered by tests; (4) a pricing proposal (seat, credits or hybrid) with a table of margin per plan for a +/-50% model price change and 3x usage by the top decile.

### Quiz: basic

#### 1

uk: Чому вартість успішної задачі корисніша за вартість одного виклику?
en: Why is cost per successful task more useful than cost per call?

- [ ] uk: Бо провайдери рахують оплату за задачі, а не за виклики
  en: Because providers bill per completed task, not per API call
- [ ] uk: Бо вартість виклику однакова для всіх моделей
  en: Because the cost per call is the same for every model
- [x] uk: Бо вона враховує retries, кілька викликів і невдалі спроби
  en: Because it includes retries, multiple calls and failed attempts
- [ ] uk: Бо невдалі задачі провайдер не тарифікує
  en: Because the provider does not bill failed tasks

why.uk: Одна задача користувача може містити кілька викликів, tool loops і повтори, а невдалі спроби теж коштують грошей. Вартість на успішний результат показує, скільки реально коштує цінність для користувача.
why.en: One user task can involve several calls, tool loops and retries, and failed attempts also cost money. Cost per successful result shows what delivering value to the user really costs.

#### 2

uk: Чому gross margin AI-продуктів часто нижча, ніж у класичного SaaS?
en: Why is the gross margin of AI products often lower than that of classic SaaS?

- [x] uk: Кожен запит має змінну вартість inference, яка росте з навантаженням
  en: Every use carries a variable inference cost that grows with load
- [ ] uk: AI-продукти не можна продавати за регулярною підпискою
  en: AI products cannot be sold on a recurring subscription
- [ ] uk: Зарплати AI-інженерів напряму входять у собівартість кожного окремого запиту
  en: AI engineers' salaries are directly part of the cost of every single request
- [ ] uk: Зберігання даних для AI дорожче за compute
  en: Storing data for AI costs more than compute

why.uk: У класичному SaaS додатковий користувач майже нічого не коштує, а в AI-фічі кожен запит — це inference (COGS). a16z також вказує на людський review і підтримку моделей як джерела нижчої маржі.
why.en: In classic SaaS an extra user costs almost nothing, while in an AI feature every request means inference (COGS). a16z also points to human review and model upkeep as sources of lower margins.

#### 3

uk: Який головний ризик фіксованої ціни за seat для AI-фічі?
en: What is the main risk of a flat per-seat price for an AI feature?

- [ ] uk: Клієнти не розуміють, за що платять
  en: Customers do not understand what they pay for
- [ ] uk: Провайдери забороняють перепродаж за seat
  en: Providers forbid reselling per seat
- [ ] uk: Неможливо коректно порахувати витрати на одного користувача
  en: It is impossible to correctly compute the cost per user
- [x] uk: Активні користувачі можуть коштувати більше, ніж платять
  en: Heavy users can cost more than they pay

why.uk: Витрати на AI сильно нерівномірні: невелика частка користувачів створює більшість витрат. При фіксованій ціні маржа залежить від цього розподілу, тому seat часто поєднують з лімітами або credits.
why.en: AI spend is very uneven: a small share of users generates most of the cost. With a flat price the margin depends on that distribution, so seats are often combined with limits or credits.

#### 4

uk: Що має бути правдою, щоб outcome-based pricing (оплата за вирішений тікет) працював?
en: What must be true for outcome-based pricing (paying per resolved ticket) to work?

- [ ] uk: Модель має вирішувати щонайменше 99% тікетів
  en: The model must resolve at least 99% of tickets
- [x] uk: Результат можна виміряти і приписати саме AI
  en: The outcome is measurable and attributable to the AI
- [ ] uk: Вартість inference має бути нульовою для невдалих спроб
  en: Inference must cost nothing for failed attempts
- [ ] uk: Клієнт має сам обирати модель для кожного окремого тікета
  en: The customer must pick the model used for each ticket

why.uk: Оплата за результат вимагає чіткого визначення «вирішено», якому довіряють обидві сторони, і доказу, що це зробив AI. Невдалі спроби все одно коштують вам inference, і цей ризик закладають у ціну.
why.en: Paying for outcomes needs a clear definition of "resolved" that both sides trust, and proof that the AI did it. Failed attempts still cost you inference, and that risk is built into the price.

#### 5

uk: Користувач використав 80% місячного AI-бюджету. Яка поведінка soft limit розумна?
en: A user has used 80% of their monthly AI budget. Which soft-limit behaviour is sensible?

- [ ] uk: Мовчки заблокувати всі AI-функції
  en: Silently block all AI features
- [ ] uk: Нічого не робити, поки не буде досягнуто 100%
  en: Do nothing until 100% is reached
- [ ] uk: Автоматично списати оплату за додатковий пакет
  en: Automatically charge for an extra package
- [x] uk: Попередити і перейти на дешевший режим
  en: Warn the user and switch to a cheaper mode

why.uk: Soft limit попереджає і зменшує витрати (менша модель, черга замість realtime), не ламаючи роботу. Hard limit блокує з поясненням і варіантом апгрейду; мовчазний блок і несподівані списання руйнують довіру.
why.en: A soft limit warns and reduces spend (a smaller model, a queue instead of realtime) without breaking work. A hard limit blocks with an explanation and an upgrade option; silent blocks and surprise charges destroy trust.

#### 6

uk: Що, крім токенів LLM, входить у змінну собівартість AI-фічі?
en: Besides LLM tokens, what belongs in the variable cost of an AI feature?

- [ ] uk: Нічого: рахунок провайдера покриває всі ці витрати
  en: Nothing: the provider's invoice covers every cost
- [x] uk: Embeddings, vector DB, GPU-хостинг і людський review
  en: Embeddings, the vector DB, GPU hosting and human review
- [ ] uk: Лише output tokens, бо input tokens дешеві
  en: Only output tokens, because input tokens are cheap
- [ ] uk: Зарплати команди, яка пише prompts
  en: The salaries of the team that writes the prompts

why.uk: Змінні витрати зростають з кожною задачею: retrieval, зберігання векторів, власний inference, ручна перевірка частини відповідей. Зарплати команди — операційні витрати, а не собівартість задачі.
why.en: Variable costs grow with every task: retrieval, vector storage, self-hosted inference, manual review of some answers. Team salaries are operating expenses, not the cost of a task.

#### 7

uk: Витрати на AI — $20 000 на місяць: $14 000 inference і $6 000 retrieval та людський review; обидві частини ростуть лінійно з трафіком. Наступного кварталу трафік подвоїться, а ціна моделі впаде вдвічі. Який прогноз місячних витрат?
en: AI spend is $20,000 a month: $14,000 on inference and $6,000 on retrieval and human review; both parts grow linearly with traffic. Next quarter traffic doubles and the model price halves. What is the monthly spend forecast?

- [ ] uk: $20 000
  en: $20,000
- [ ] uk: $40 000
  en: $40,000
- [x] uk: $26 000
  en: $26,000
- [ ] uk: $13 000
  en: $13,000

why.uk: Inference: 14 000 × 2 × 0.5 = $14 000; retrieval і review: 6 000 × 2 = $12 000; разом $26 000. $20 000 виходить, якщо знижку ціни моделі застосувати до всіх витрат, $40 000 — якщо її забути, а $13 000 — якщо забути ріст трафіку.
why.en: Inference: 14,000 × 2 × 0.5 = $14,000; retrieval and review: 6,000 × 2 = $12,000; $26,000 in total. $20,000 comes from applying the model price cut to all costs, $40,000 from forgetting it, and $13,000 from forgetting the traffic growth.

#### 8

uk: Seat коштує $30 на місяць. Середній користувач витрачає $9 на inference і $3 на retrieval та людський review. Яка gross margin цього плану?
en: A seat costs $30 a month. The average user spends $9 on inference and $3 on retrieval and human review. What is the plan's gross margin?

- [ ] 70%
- [ ] 30%
- [x] 60%
- [ ] 40%

why.uk: Gross margin = (дохід − змінні витрати) / дохід = (30 − 12) / 30 = 60%. 70% виходить, якщо забути retrieval і review, а 40% — це частка витрат, а не маржа.
why.en: Gross margin = (revenue − variable costs) / revenue = (30 − 12) / 30 = 60%. 70% comes from forgetting retrieval and review, and 40% is the cost share, not the margin.

#### 9

uk: Умовні ціни: $1 за 1M input-токенів і $5 за 1M output-токенів. Фіча A: 20 000 input і 200 output на запит. Фіча B: 1000 input і 5000 output. Яка дорожча за запит?
en: Hypothetical prices: $1 per 1M input tokens and $5 per 1M output tokens. Feature A: 20,000 input and 200 output per request. Feature B: 1,000 input and 5,000 output. Which costs more per request?

- [ ] uk: A, бо вона використовує більше токенів загалом
  en: A, because it uses more tokens in total
- [x] uk: B, бо output-токени тут у 5 разів дорожчі за input
  en: B, because output tokens cost 5x more than input here
- [ ] uk: Однаково, бо обидві вкладаються в те саме контекстне вікно
  en: The same, because both fit in the same context window
- [ ] uk: A, бо довгий input сповільнює і здорожчує генерацію
  en: A, because a long input slows down and raises generation cost

why.uk: A: 20 000 × $1/1M + 200 × $5/1M = $0.021. B: 1000 × $1/1M + 5000 × $5/1M = $0.026. B дорожча, хоча токенів у ній більш ніж утричі менше: фічі з довгим output часто дорожчі за ті, що лише читають.
why.en: A: 20,000 × $1/1M + 200 × $5/1M = $0.021. B: 1,000 × $1/1M + 5,000 × $5/1M = $0.026. B costs more despite having less than a third as many tokens: features with long outputs are often pricier than those that mostly read.

#### 10

uk: Який головний недолік чистої usage-based ціни для B2B-клієнта?
en: What is the main downside of pure usage-based pricing for a B2B customer?

- [ ] uk: Постачальник втрачає маржу на інтенсивних користувачах
  en: The vendor loses margin on heavy users
- [ ] uk: Її неможливо реалізувати через Stripe чи інший білінг
  en: It cannot be implemented with Stripe or other billing
- [ ] uk: Клієнт платить за seats, якими ніхто не користується
  en: The customer pays for seats that nobody uses
- [x] uk: Рахунок важко передбачити і закласти в бюджет
  en: The bill is hard to predict and to budget for

why.uk: Usage-ціна привʼязує дохід до витрат, тож маржа на важких користувачах захищена, але клієнт не знає суми наперед. Тому додають бюджети, алерти, prepaid credits або гібрид із базовою підпискою.
why.en: Usage pricing ties revenue to cost, so margin on heavy users is protected, but the customer does not know the amount in advance. That is why budgets, alerts, prepaid credits or a hybrid with a base subscription are added.

#### 11

uk: B2B-продукт отримує від провайдера лише загальний рахунок за LLM. На яке питання не відповісти без тегу `tenant_id` на кожному виклику?
en: A B2B product gets only a total LLM bill from the provider. Which question can you not answer without a `tenant_id` tag on every call?

- [ ] uk: Скільки компанія загалом витратила на LLM за місяць
  en: How much the company spent on LLMs in total this month
- [ ] uk: Яка середня вартість одного виклику моделі
  en: What the average cost of one model call is
- [x] uk: Які акаунти збиткові за ціною свого плану
  en: Which accounts lose money at their plan's price
- [ ] uk: Як змінилася вартість після зниження ціни моделі
  en: How cost changed after the model price cut

why.uk: Загальну суму і середню вартість виклику дає сам рахунок, а маржу акаунта — лише витрати, привʼязані до tenant. Тег на кожному виклику (у логах, metadata чи окремих API keys) дає змогу знайти збиткових клієнтів і переглянути їхній план.
why.en: The bill itself gives the total and the average call cost, but account margin needs spend tied to the tenant. A tag on every call (in logs, metadata or separate API keys) lets you find unprofitable customers and revisit their plan.

#### 12

uk: На плані діє rate limit 20 запитів на хвилину на користувача. Чи тримає це його місячні витрати на розумному рівні?
en: A plan has a rate limit of 20 requests per minute per user. Does this keep their monthly spend at a reasonable level?

- [x] uk: Ні: ліміт стримує сплески, а місячний обсяг обмежує квота
  en: No: it limits bursts, while a quota caps the monthly volume
- [ ] uk: Так: rate limit автоматично задає і місячну стелю всіх витрат
  en: Yes: a rate limit automatically sets a monthly spend ceiling
- [ ] uk: Так, якщо провайдер моделі має власні rate limits
  en: Yes, if the model provider has its own rate limits
- [ ] uk: Ні, бо rate limits діють лише на рівні організації
  en: No, because rate limits only apply at the organisation level

why.uk: 20 запитів на хвилину — це до ~860 000 запитів на місяць для скрипта, що працює безперервно. Rate limit захищає capacity від сплесків, а витрати обмежує місячна квота або бюджет у грошах чи credits.
why.en: 20 requests per minute is up to ~860,000 requests a month for a script running non-stop. A rate limit protects capacity from bursts, while spend is capped by a monthly quota or a budget in money or credits.

#### 13

uk: Inference коштує $0.05 на відповідь. 10% відповідей перевіряє людина, і одна перевірка коштує $2. Яка повна змінна вартість відповіді?
en: Inference costs $0.05 per answer. A person reviews 10% of answers, and one review costs $2. What is the full variable cost per answer?

- [ ] $0.05
- [ ] $2.05
- [ ] $0.07
- [x] $0.25

why.uk: 0.05 + 0.10 × 2 = $0.25: review додає $0.20, тобто вчетверо більше за inference. У фічах з human-in-the-loop саме частка review часто є головним драйвером вартості, а не токени.
why.en: 0.05 + 0.10 × 2 = $0.25: review adds $0.20, four times the inference cost. In human-in-the-loop features the review share is often the main cost driver, not tokens.

#### 14

uk: Чому AI-продукти часто продають credits, а не прямо токени?
en: Why do AI products often sell credits rather than raw tokens?

- [ ] uk: Бо провайдери моделей забороняють перепродавати токени
  en: Because model providers forbid reselling tokens
- [x] uk: Дії зрозумілі клієнту, а ціну дії задають за її вартістю
  en: Actions are clear to users and priced by their own cost
- [ ] uk: Бо credits не потребують обліку використання на backend
  en: Because credits need no usage metering on the backend
- [ ] uk: Бо з credits вартість inference для компанії стає фіксованою
  en: Because credits make the company's inference cost fixed

why.uk: Токени незрозумілі клієнту й привʼязують ціну до конкретної моделі. Credits переводять дії (звіт, зображення, запуск агента) в одиницю, ціну якої задають за виміряною вартістю і цільовою маржею, а модель під ними можна змінити; облік використання все одно потрібен.
why.en: Tokens mean little to customers and tie the price to a specific model. Credits turn actions (a report, an image, an agent run) into a unit priced from measured cost and target margin, and the model underneath can change; usage metering is still needed.

#### 15

uk: Власний GPU-кластер коштує фіксовано $10 000 на місяць. Як зміниться вартість одного запиту, якщо трафік впаде з 5M до 1M запитів на місяць?
en: A self-hosted GPU cluster costs a fixed $10,000 a month. How does the cost per request change if traffic falls from 5M to 1M requests a month?

- [x] uk: Зросте впʼятеро: з $0.002 до $0.01
  en: It rises fivefold: from $0.002 to $0.01
- [ ] uk: Не зміниться, бо ціна години GPU та сама
  en: It stays the same, since the GPU hourly price is unchanged
- [ ] uk: Впаде впʼятеро, бо кластер менш завантажений
  en: It falls fivefold, since the cluster is less loaded
- [ ] uk: Зросте, але менш ніж удвічі завдяки batching
  en: It rises, but less than twofold thanks to batching

why.uk: Фіксовану вартість ділять на кількість запитів: $10 000 / 5M = $0.002, $10 000 / 1M = $0.01. На відміну від API з оплатою за токени, у self-hosted вартість запиту залежить від завантаження.
why.en: The fixed cost is divided by the number of requests: $10,000 / 5M = $0.002, $10,000 / 1M = $0.01. Unlike a pay-per-token API, the cost per request of self-hosting depends on utilisation.

### Quiz: advanced

#### 1

uk: На фіксованому плані топ 1% користувачів створює 40% витрат на AI. Що найрозумніше?
en: On a flat plan the top 1% of users generate 40% of AI spend. What is most sensible?

- [ ] uk: Підняти ціну плану для всіх користувачів, щоб покрити зростання витрат
  en: Raise the plan price for every user to cover the growing cost
- [x] uk: Ввести fair-use ліміти або вищий tier для інтенсивного використання
  en: Introduce fair-use limits or a higher tier for heavy usage
- [ ] uk: Заблокувати акаунти топ 1% як зловживання
  en: Block the top 1% accounts as abuse
- [ ] uk: Нічого не міняти, бо середня маржа по всіх користувачах позитивна
  en: Change nothing, because the average margin across all users is positive

why.uk: Підвищення ціни для всіх карає звичайних користувачів, а блок втрачає найактивніших клієнтів. Ліміти чи окремий tier привʼязують ціну до використання; середня маржа приховує, що хвіст може рости й зʼїсти прибуток.
why.en: Raising the price for everyone punishes ordinary users, and blocking loses the most engaged customers. Limits or a separate tier tie price to usage; an average margin hides that the tail can grow and eat the profit.

#### 2

uk: Нова агентна фіча в середньому робить 4 виклики на задачу, але p99 — 40 викликів. Ви хочете продавати її за фіксованою ціною за задачу. Що зробити?
en: A new agent feature averages 4 calls per task, but p99 is 40 calls. You want to sell it at a flat price per task. What should you do?

- [ ] uk: Встановити ціну за середнім значенням, бо хвіст дуже рідкісний
  en: Set the price from the average, because the tail is very rare
- [ ] uk: Встановити ціну за максимальною вартістю задачі
  en: Set the price from the maximum cost of a task
- [x] uk: Обмежити кроки на задачу і рахувати ціну за хвостом з лімітом
  en: Cap steps per task and price on the capped tail
- [ ] uk: Відмовитися від фіксованої ціни на користь оплати за кожен токен
  en: Drop the flat price in favour of billing per token

why.uk: Довгий хвіст робить маржу непередбачуваною: кілька задач по 40 викликів зʼїдають прибуток від десятків звичайних. Ліміт кроків обмежує хвіст, і тоді ціну можна обґрунтувати розподілом, а не середнім чи максимумом.
why.en: A long tail makes margin unpredictable: a few 40-call tasks eat the profit from dozens of normal ones. A step cap bounds the tail, and then the price can be based on the distribution rather than the mean or the maximum.

#### 3

uk: Як надійно забезпечити місячні бюджети на користувача?
en: How do you reliably enforce monthly per-user budgets?

- [ ] uk: Покладатися на місячний ліміт витрат організації в кабінеті провайдера
  en: Rely on the organisation's monthly spend limit in the provider console
- [ ] uk: Перевіряти бюджети нічним batch job і надсилати листи
  en: Check budgets in a nightly batch job and send emails
- [ ] uk: Просити модель відповідати коротше, коли бюджет закінчується
  en: Ask the model to answer more briefly when the budget runs low
- [x] uk: Перевірка до запиту за лічильником фактичного usage
  en: A pre-request check against a live usage counter

why.uk: Ліміт організації не розрізняє користувачів, а нічна перевірка реагує надто пізно. Лічильник, що оновлюється з usage кожної відповіді і перевіряється до запиту, зупиняє перевитрату вчасно, а звірка з Usage API провайдера ловить розбіжності.
why.en: An organisation-level limit does not tell users apart, and a nightly check reacts too late. A counter updated from each response's usage and checked before the request stops overspend in time, and reconciling with the provider's usage API catches discrepancies.

#### 4

uk: Безкоштовний tier дає необмежений доступ до AI-фічі на великій моделі, і витрати на нього ростуть швидше за конверсію. Яке рішення найкраще?
en: The free tier gives unlimited access to the AI feature on a large model, and its cost grows faster than conversion. Which decision is best?

- [x] uk: Жорсткі ліміти на дешевшій моделі з контролем конверсії
  en: Tight caps on a cheaper model, tracked against conversion
- [ ] uk: Повністю прибрати AI з безкоштовного tier
  en: Remove AI from the free tier entirely
- [ ] uk: Залишити як є, бо безкоштовний tier — це все одно витрати на маркетинг
  en: Leave it as is, because the free tier is a marketing expense anyway
- [ ] uk: Перевести безкоштовних користувачів на Batch API
  en: Move free users onto a Batch API

why.uk: Безкоштовний tier — це витрати на залучення, тож їх порівнюють з конверсією в платних. Ліміти і дешевша модель зберігають «смак» фічі, а повне прибирання може вбити конверсію; Batch API не підходить для інтерактивних запитів.
why.en: A free tier is an acquisition cost, so it is compared with conversion to paid. Caps and a cheaper model keep a "taste" of the feature, while removing it entirely can kill conversion; a Batch API does not suit interactive requests.

#### 5

uk: API коштує $0.004 за запит, трафік — 6M запитів на місяць ($24 000). Один self-hosted кластер коштує $20 000 на місяць і за рівномірного навантаження обслуговує 10M запитів. У робочі години пік утричі вищий за середнє. Що вигідніше?
en: The API costs $0.004 per request, and traffic is 6M requests a month ($24,000). One self-hosted cluster costs $20,000 a month and serves 10M requests under even load. In working hours the peak is three times the average. Which is cheaper?

- [ ] uk: Self-hosted: $20 000 менше за $24 000
  en: Self-hosted: $20,000 is less than $24,000
- [ ] uk: Self-hosted, бо за 10M запитів кластер дешевший за API
  en: Self-hosted, since at 10M requests the cluster beats the API
- [ ] uk: Однаково, бо різниця в межах похибки прогнозу
  en: About the same, since the gap is within forecast error
- [x] uk: API: під пік треба 2 кластери, тобто $40 000
  en: The API: peaks need 2 clusters, i.e. $40,000

why.uk: Пік 3 × 6M — це темп 18M запитів на місяць, а один кластер тягне 10M, тож потрібні два: $40 000 проти $24 000 за API, ще без інженерів на підтримку. Порівняння за середнім навантаженням ігнорує, що capacity купують під пік.
why.en: A peak of 3 × 6M is a rate of 18M requests a month, and one cluster handles 10M, so you need two: $40,000 versus $24,000 for the API, before counting engineers to run it. Comparing at average load ignores that capacity is bought for the peak.

#### 6

uk: Агент робить 10 кроків. Перший запит має 5000 input-токенів, і кожен крок додає до контексту 2000 токенів виводу інструментів. Скільки input-токенів разом надсилається за 10 кроків (без caching)?
en: An agent takes 10 steps. The first request has 5,000 input tokens, and each step adds 2,000 tokens of tool output to the context. How many input tokens are sent in total over the 10 steps (no caching)?

- [ ] uk: 50 000
  en: 50,000
- [x] uk: 140 000
  en: 140,000
- [ ] uk: 230 000
  en: 230,000
- [ ] uk: 23 000
  en: 23,000

why.uk: Крок k надсилає 5000 + 2000 × (k − 1) токенів, тож сума — 50 000 + 2000 × 45 = 140 000. 50 000 ігнорує ріст контексту, а 230 000 рахує кожен крок за розміром останнього; тому обрізання виводу інструментів, caching стабільного префікса і ліміт кроків помітно знижують вартість.
why.en: Step k sends 5,000 + 2,000 × (k − 1) tokens, so the total is 50,000 + 2,000 × 45 = 140,000. 50,000 ignores context growth, and 230,000 prices every step at the size of the last; that is why trimming tool output, caching the stable prefix and a step cap cut cost noticeably.

#### 7

uk: Ви берете $1 за вирішений тікет. Одна спроба AI (вдала чи ні) коштує вам $0.30. За якої частки вирішених тікетів ви виходите в нуль?
en: You charge $1 per resolved ticket. One AI attempt (successful or not) costs you $0.30. At what resolution rate do you break even?

- [ ] 70%
- [ ] 3%
- [x] 30%
- [ ] 50%

why.uk: Вартість одного вирішення = $0.30 / частка вирішених, і вона дорівнює ціні $1 при 30%. Нижче маржа відʼємна: в outcome-based pricing ризик невдалих спроб несе постачальник, тому ціну ставлять із запасом і стежать за часткою вирішених за сегментами клієнтів.
why.en: Cost per resolution = $0.30 / resolution rate, which equals the $1 price at 30%. Below that the margin is negative: in outcome-based pricing the vendor carries the risk of failed attempts, so the price includes a buffer and the resolution rate is tracked per customer segment.

#### 8

uk: У перший місяць після запуску gross margin AI-плану була 70%, а через пів року — 45%, хоча ціна плану, модель і тарифи провайдера не змінювалися. Що найімовірніше?
en: In the first month after launch the AI plan's gross margin was 70%, and six months later it is 45%, although the plan price, the model and the provider's rates did not change. What is most likely?

- [x] uk: Утримані користувачі з часом користуються фічею більше
  en: Retained users use the feature more over time
- [ ] uk: Відтік залишив лише найменш активних користувачів
  en: Churn left only the least active users behind
- [ ] uk: Нові користувачі в середньому значно менш активні за перших
  en: New users are on average much less active than early ones
- [ ] uk: Gross margin завжди падає через амортизацію серверів і GPU
  en: Gross margin always falls because of server and GPU depreciation

why.uk: Маржу на старті рахують за людьми, що лише пробують фічу. Ті, хто залишився, вбудовують її в робочі процеси й генерують більше запитів, а найактивніші ще й рідше йдуть; тому маржу прогнозують за когортами використання, а не за першим місяцем.
why.en: Launch margin is computed over people who are only trying the feature. Those who stay build it into their workflows and send more requests, and the most active ones churn less; so margin is forecast from usage cohorts, not from the first month.

#### 9

uk: B2B-клієнт хоче передбачуваний рахунок, а ваші витрати на AI сильно залежать від використання. Яка модель ціни найкраще балансує обидва інтереси?
en: A B2B customer wants a predictable bill, while your AI costs depend heavily on usage. Which pricing model balances both interests best?

- [ ] uk: Чистий seat без лімітів, бо його найлегше продати
  en: A pure seat with no limits, since it is the easiest to sell
- [ ] uk: Чиста оплата за токени за прайсом провайдера плюс націнка
  en: Pure per-token billing at the provider's price plus a markup
- [ ] uk: Outcome-based для всіх фіч, бо клієнт платить лише за цінність
  en: Outcome-based for every feature, since the customer pays only for value
- [x] uk: Підписка з включеними credits і прозорим overage понад них
  en: A subscription with included credits and clear overage beyond them

why.uk: Гібрид дає клієнту фіксовану базу для бюджету, а постачальнику — оплату хвоста використання через overage. Чистий seat віддає маржу на милість важких користувачів, токени клієнту важко прогнозувати, а outcome-based вимагає вимірюваного результату, який є не в кожної фічі.
why.en: A hybrid gives the customer a fixed base to budget for and the vendor payment for the usage tail through overage. A pure seat leaves margin at the mercy of heavy users, tokens are hard for the customer to forecast, and outcome-based needs a measurable result that not every feature has.

#### 10

uk: Велика модель коштує $0.01 за відповідь, мала — $0.001. Router відправляє 80% запитів на малу модель, але 30% її відповідей користувачі перегенеровують на великій. Яка економія порівняно з «усе на великій» (вартість router не враховуємо)?
en: The large model costs $0.01 per answer, the small one $0.001. A router sends 80% of requests to the small model, but users regenerate 30% of its answers on the large one. What is the saving compared with "everything on the large model" (ignoring router cost)?

- [ ] 72%
- [x] 48%
- [ ] 80%
- [ ] 24%

why.uk: На 100 запитів: 80 × $0.001 + 20 × $0.01 + 24 перегенерації × $0.01 = $0.52 проти $1.00, тобто економія 48%, а не 72% з наївного розрахунку. Перегенерації ще й коштують часу користувача, тож routing оцінюють за вартістю успішної задачі та якістю, а не за ціною першого виклику.
why.en: Per 100 requests: 80 × $0.001 + 20 × $0.01 + 24 regenerations × $0.01 = $0.52 versus $1.00, a 48% saving rather than the naive 72%. Regenerations also cost the user's time, so routing is judged by cost per successful task and quality, not by the price of the first call.
