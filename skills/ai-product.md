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

- uk: Для 5 ідей з беклогу написати коротку оцінку «чи потрібен тут AI»: неAI-альтернатива (правила, пошук, форма), ціна помилки, наявність даних — і обґрунтовано відмовитися від AI хоча б для однієї.
  en: For 5 backlog ideas write a short "does this need AI" assessment: the non-AI alternative (rules, search, a form), the cost of an error, data availability, and justify dropping AI for at least one of them.
- uk: Для однієї фічі скласти матрицю помилок (false positive / false negative) з наслідками для користувача і на її основі вирішити, що оптимізувати — precision чи recall, і чи фіча пропонує, чи діє сама.
  en: For one feature build an error matrix (false positive / false negative) with the consequences for the user, and use it to decide whether to optimise precision or recall and whether the feature suggests or acts on its own.
- uk: Зібрати 50 реальних вхідних прикладів, розмітити очікуваний результат і за 2 дні провести feasibility spike: базовий prompt на двох моделях, pass rate і категорії провалів.
  en: Collect 50 real input examples, label the expected result and run a 2-day feasibility spike: a baseline prompt on two models, the pass rate and failure categories.
- uk: До початку розробки записати критерії успіху з числами (якість на розміченому наборі, p95 latency, стеля вартості задачі) і kill criteria — результат, за якого проєкт зупиняють або змінюють.
  en: Before building, write success criteria with numbers (quality on the labelled set, p95 latency, a ceiling on cost per task) and kill criteria: the result at which the project is stopped or reshaped.
- uk: Провести Wizard-of-Oz тест: людина вручну готує «AI-результат» для 5 користувачів у їхньому реальному процесі, і зафіксувати, чи використали вони результат і що змінили.
  en: Run a Wizard-of-Oz test: a person prepares the "AI output" by hand for 5 users in their real workflow, and record whether they used it and what they changed.
- uk: Написати однесторінковий brief AI-фічі: проблема користувача, неAI-базова лінія, патерн взаємодії, ризики (шкода, приватність, injection), метрики запуску і план поступового rollout, і пройти з ним review.
  en: Write a one-page AI feature brief: the user problem, the non-AI baseline, the interaction pattern, risks (harm, privacy, injection), launch metrics and a staged rollout plan, and take it through a review.

### Project

uk: Discovery-досьє для реальної AI-фічі (наприклад, автокатегоризація витрат або чернетки відповідей у підтримці): (1) порівняння з неAI-базовою лінією (правила або пошук) на тих самих 100+ розмічених прикладах; (2) результати spike на двох і більше моделях з таксономією провалів; (3) критерії успіху та kill criteria з числами для якості, latency і вартості задачі, зафіксовані до розробки; (4) рішення go/no-go з патерном взаємодії (augmentation чи automation), обґрунтованим аналізом ціни помилок.
en: A discovery dossier for a real AI feature (for example, auto-categorising expenses or drafting support replies): (1) a comparison with a non-AI baseline (rules or search) on the same 100+ labelled examples; (2) spike results on two or more models with a failure taxonomy; (3) success and kill criteria with numbers for quality, latency and cost per task, fixed before building; (4) a go/no-go decision with an interaction pattern (augmentation or automation) justified by the error-cost analysis.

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
- uk: Показати джерела в UI: клікабельні посилання-цитати, що відкривають фрагмент джерела з підсвіткою, а відповідь без джерел явно позначати.
  en: Show sources in the UI: clickable citation chips that open the source passage highlighted, and label answers without sources explicitly.
- uk: Для AI-дії над даними користувача (переписування розділу документа або масова категоризація) зробити preview змін у вигляді diff перед застосуванням і undo в один клік зі збереженого знімка.
  en: For an AI action on user data (rewriting a document section or bulk categorisation) add a diff preview of the changes before applying and one-click undo from a stored snapshot.
- uk: Реалізувати стани помилок для 4 випадків: timeout провайдера, refusal, блокування guardrail і «немає відповіді», кожен зі зрозумілим текстом і наступним кроком (повторити, переформулювати, ручний шлях, звʼязок з людиною).
  en: Implement failure states for 4 cases: a provider timeout, a refusal, a guardrail block and "no answer", each with clear copy and a next step (retry, rephrase, a manual path, contact a person).
- uk: Написати текст empty state для AI-фічі: що вона вміє, чого не вміє, і 3 приклади запитів, які добре працюють; провести тест з 5 користувачами і записати, де їхні очікування розійшлися з реальністю.
  en: Write the empty-state copy for an AI feature: what it can do, what it cannot, and 3 example requests that work well; test it with 5 users and record where their expectations diverged from reality.
- uk: Додати потік виправлення: користувач обирає причину з категорій і редагує результат, а система зберігає diff між відповіддю AI і фінальним текстом разом із trace id.
  en: Add a correction flow: the user picks a reason from categories and edits the result, and the system stores the diff between the AI output and the final text along with the trace id.

### Project

uk: Асистент чернеток відповідей у helpdesk-застосунку: (1) відповіді стримляться, Stop скасовує запит до провайдера, а стани завантаження й помилки явні; (2) кожна чернетка показує використані джерела і редагується до відправки, а без явної дії користувача нічого не відправляється; (3) будь-яку застосовану AI-зміну можна скасувати через undo; (4) 4 режими збою (timeout, refusal, guardrail, порожній retrieval) перевірені end-to-end, і жоден не лишає користувача в глухому куті.
en: A reply-draft assistant inside a helpdesk app: (1) answers stream, Stop cancels the provider request, and loading and error states are explicit; (2) every draft shows the sources it used and can be edited before sending, and nothing is sent without an explicit user action; (3) any applied AI change can be reverted with undo; (4) 4 failure modes (timeout, refusal, guardrail, empty retrieval) are tested end to end, and none leaves the user at a dead end.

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

## Skill: ai-product-metrics

uk: Продуктові метрики AI-фіч
en: AI product metrics
requires: ai-product-discovery, online-eval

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
- uk: Описати й відправляти продуктові події `ai_suggestion_shown`, `ai_suggestion_accepted`, `ai_suggestion_edited`, `ai_suggestion_dismissed`, `task_completed` з trace id, назвою фічі та версіями prompt і моделі, і перевірити SQL-запитом, що події зʼєднуються з трасами.
  en: Define and emit the product events `ai_suggestion_shown`, `ai_suggestion_accepted`, `ai_suggestion_edited`, `ai_suggestion_dismissed`, `task_completed` with the trace id, feature name and prompt and model versions, and check with a SQL query that the events join to traces.
- uk: Порахувати acceptance rate і частку правок після прийняття (нормалізована edit distance між AI-текстом і збереженим фінальним) за фічею та сегментом користувачів.
  en: Compute the acceptance rate and the post-acceptance edit share (normalised edit distance between the AI text and the final saved text) per feature and user segment.
- uk: Побудувати в SQL воронку adoption (eligible користувачі → побачили точку входу → спробували → повернулися протягом 7 днів) і тижневу когортну retention користувачів фічі.
  en: Build an adoption funnel in SQL (eligible users → saw the entry point → tried it → came back within 7 days) and weekly cohort retention of the feature's users.
- uk: Порівняти час і частку завершення задач з AI і без нього двома способами — наївно (ті, хто сам увімкнув фічу) і на holdout-групі — і письмово пояснити різницю через self-selection.
  en: Compare task time and completion rate with and without AI in two ways, naively (people who opted in) and on a holdout group, and explain the difference in writing through self-selection.
- uk: Зробити щотижневий scorecard фічі: outcome, драйвери і guardrails (частка скарг, частка заблокованих guardrail відповідей, p95 latency, вартість задачі) з порогами, власниками і алертом при порушенні guardrail.
  en: Build a weekly feature scorecard: outcome, drivers and guardrails (complaint rate, share of guardrail-blocked answers, p95 latency, cost per task) with thresholds, owners and an alert when a guardrail is breached.

### Project

uk: Шар метрик для розгорнутої AI-фічі: (1) схема продуктових подій реалізована у frontend і backend та зʼєднується з трасами за trace id; (2) SQL-моделі для воронки adoption, 4-тижневої когортної retention, acceptance і частки правок; (3) дашборд з outcome-метрикою, драйверами і щонайменше 3 guardrails з порогами; (4) письмовий розбір одного релізу за дашбордом, включно з випадком, коли проксі-метрика (наприклад, acceptance) рухалася протилежно до outcome.
en: A metrics layer for a deployed AI feature: (1) the product event schema is implemented in the frontend and backend and joins to traces by trace id; (2) SQL models for the adoption funnel, 4-week cohort retention, acceptance and edit share; (3) a dashboard with an outcome metric, drivers and at least 3 guardrails with thresholds; (4) a written review of one release using the dashboard, including a case where a proxy metric (for example, acceptance) moved opposite to the outcome.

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

## Skill: ai-unit-economics

uk: Unit economics AI-фіч
en: AI unit economics
requires: llm-cost-latency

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

- uk: Скласти модель вартості однієї задачі: кількість LLM-викликів з retries і tool loops, embeddings і retrieval, vector DB та compute, частка людського review — і визначити 2 головні драйвери вартості.
  en: Build a cost model for one task: the number of LLM calls including retries and tool loops, embeddings and retrieval, the vector DB and compute, the share of human review, and identify the 2 main cost drivers.
- uk: За логами викликів порахувати вартість успішної задачі (усі витрати / успішні задачі) поряд з вартістю виклику і пояснити, звідки різниця.
  en: From call logs compute the cost per successful task (total spend / successful tasks) next to the cost per call and explain where the gap comes from.
- uk: Побудувати розподіл місячних витрат на користувача для одного плану (p50, p90, p99, max) і порахувати частку витрат, яку створює топ 1% користувачів.
  en: Plot the distribution of monthly cost per user for one plan (p50, p90, p99, max) and compute the share of spend generated by the top 1% of users.
- uk: Порахувати gross margin за планами (дохід мінус змінні AI-витрати: inference, retrieval, review) і знайти рівень використання, з якого фіксований seat стає збитковим.
  en: Compute gross margin per plan (revenue minus variable AI costs: inference, retrieval, review) and find the usage level at which a flat seat becomes unprofitable.
- uk: Реалізувати на backend місячні бюджети на користувача: soft limit (попередження на 80%, перехід на меншу модель) і hard limit (блок з пропозицією апгрейду), з інтеграційними тестами.
  en: Implement monthly per-user budgets on the backend: a soft limit (a warning at 80%, a switch to a smaller model) and a hard limit (a block with an upgrade offer), with integration tests.
- uk: Спроєктувати план на credits: перевести фічі в credits за виміряною вартістю, задати ціну credit під цільову маржу і відправляти використання в Stripe meters у test mode.
  en: Design a credits-based plan: map features to credits from measured cost, set a credit price for a target margin and report usage to Stripe meters in test mode.

### Project

uk: Unit economics AI-фічі в SaaS-продукті: (1) модель вартості успішної задачі за реальними логами з розбивкою за компонентами; (2) маржа за планами і розподіл витрат на користувача з точкою беззбитковості; (3) бюджети на користувача і план з soft-деградацією та hard limit, покриті тестами; (4) пропозиція ціноутворення (seat, credits або гібрид) з аналізом чутливості до зміни ціни моделі на +/-50% і втричі вищого використання топ-децилю.
en: Unit economics for an AI feature in a SaaS product: (1) a cost-per-successful-task model from real logs with a breakdown by component; (2) margin per plan and the per-user cost distribution with the break-even point; (3) per-user and per-plan budgets with soft degradation and a hard limit, covered by tests; (4) a pricing proposal (seat, credits or hybrid) with a sensitivity analysis for a +/-50% model price change and 3x usage by the top decile.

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
