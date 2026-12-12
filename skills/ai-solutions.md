# AI Solutions Engineer / Architect

uk: AI Solutions Engineer / Architect
en: AI Solutions Engineer / Architect
order: 14

## Summary

uk: Працює із замовниками: зʼясовує бізнес-задачу, кваліфікує use cases і проєктує AI-рішення від POC до production на корпоративній інфраструктурі. Відповідає за обґрунтовану архітектуру, інтеграцію з SSO, даними й мережею замовника, реалістичні оцінки та відповідність регулюванню (EU AI Act, внутрішні політики).
en: Works with customers: uncovers the business problem, qualifies use cases and designs AI solutions from POC to production on enterprise infrastructure. Owns a justified architecture, integration with the customer's SSO, data and network, realistic estimates and compliance with regulation (EU AI Act, internal policies).

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| backend-api | 2 | 3 |
| api-design | 2 | 3 |
| messaging-event-driven | 2 | 3 |
| llm-basics | 3 | 4 |
| llm-apis | 3 | 4 |
| prompt-engineering | 2 | 3 |
| tool-calling | 2 | 3 |
| rag-pipelines | 2 | 3 |
| agent-architecture | 2 | 3 |
| eval-design | 2 | 3 |
| llm-cost-latency | 2 | 3 |
| llm-data-privacy | 2 | 3 |
| prompt-injection | 2 | 3 |
| ai-unit-economics | 1 | 2 |
| requirements-scoping | 3 | 4 |
| ai-solution-architecture | 3 | 4 |
| enterprise-integration | 3 | 4 |
| ai-governance | 2 | 4 |
| ai-system-design | 3 | 4 |
| python | 2 | 3 |
| llm-observability | 2 | 3 |
| llm-reliability | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: requirements-scoping

uk: Скоупінг вимог і дизайн POC
en: Requirements scoping and POC design
requires: llm-basics

### Description

uk: Discovery-воркшопи із замовником: карта стейкхолдерів (власник процесу, користувачі, IT і security, юристи та DPO, власники даних), as-is процес з обсягами та baseline, пріоритизація use cases за цінністю й реалізовністю. Дизайн POC зі scope, out-of-scope, припущеннями, залежностями та критеріями приймання, які погоджує замовник, і різниця між POC, pilot і production. Оцінки діапазонами (three-point estimation), RAID log і change control проти scope creep.
en: Discovery workshops with the customer: a stakeholder map (process owner, users, IT and security, legal and the DPO, data owners), the as-is process with volumes and a baseline, and prioritising use cases by value and feasibility. Designing a POC with scope, out-of-scope, assumptions, dependencies and acceptance criteria the customer signs off, and the difference between a POC, a pilot and production. Estimates as ranges (three-point estimation), a RAID log and change control against scope creep.

### Sources

- [Microsoft Engineering Playbook: Envisioning and problem formulation](https://microsoft.github.io/code-with-engineering-playbook/ml-and-ai-projects/envisioning-and-problem-formulation/)
- [Microsoft Engineering Playbook: Feasibility studies](https://microsoft.github.io/code-with-engineering-playbook/ml-and-ai-projects/feasibility-studies/)
- [Microsoft Cloud Adoption Framework: AI strategy](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/ai/strategy)
- [Microsoft Cloud Adoption Framework: AI plan](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/ai/plan)
- [Google Cloud: Generative AI or traditional AI](https://cloud.google.com/docs/ai-ml/generative-ai/generative-ai-or-traditional-ai)

### Tasks

- uk: Для вигаданої логістичної компанії (~40 000 рахунків постачальників на місяць) підготувати план 90-хвилинного discovery-воркшопу з блоками за часом, що разом дають 90 хв, банк з ≥ 5 питань для кожної з пʼяти груп стейкхолдерів і RACI-таблицю з ≥ 8 активностями × 5 ролей.
  en: For a fictional logistics company (~40,000 supplier invoices a month), prepare a 90-minute discovery workshop plan with timed blocks adding up to 90 minutes, a question bank of ≥ 5 questions for each of the five stakeholder groups, and a RACI table of ≥ 8 activities × 5 roles.
- uk: Описати as-is процес для одного use case замовника (наприклад, обробка вхідних рахунків постачальників): кроки, ролі, обсяги на місяць, поточний час обробки та частку помилок, і позначити кроки, які змінює AI.
  en: Describe the as-is process for one customer use case (for example, processing incoming supplier invoices): steps, roles, monthly volumes, current handling time and error rate, and mark the steps that AI changes.
- uk: Для 6 кандидатів у use cases тієї ж компанії порахувати цінність у EUR/рік (обсяг × зекономлений час × вартість години) і реалізовність як суму трьох оцінок 1–5 (доступ до даних, обсяг інтеграцій, ризик: чутливість даних і наслідки помилки), розмістити їх на матриці 2x2 і в одному абзаці обґрунтувати вибір для POC.
  en: For 6 candidate use cases at the same company, compute value in EUR/year (volume × time saved × cost of an hour) and feasibility as the sum of three 1–5 scores (data access, integration effort, risk: data sensitivity and cost of an error), place them on a 2x2 matrix and justify the POC choice in one paragraph.
- uk: Скласти чекліст готовності даних для обраного use case: джерела та власники, спосіб доступу і потрібні погодження, обсяг вибірки для POC, обмеження щодо PII та residency, реальний строк отримання доступу.
  en: Write a data readiness checklist for the chosen use case: sources and owners, access method and the approvals needed, the sample size available for the POC, PII and residency constraints, and the realistic lead time for access.
- uk: Написати scope-документ POC у форматі statement of work: мета, in/out of scope, припущення, залежності від замовника з датами, числові критерії приймання на тестовому наборі від замовника і блок для підпису.
  en: Write a POC scope document in statement-of-work style: the goal, in/out of scope, assumptions, customer dependencies with dates, numeric acceptance criteria on a customer-provided test set, and a sign-off block.
- uk: Розбити POC і production на ≥ 8 пунктів робіт кожен, для кожного дати O/M/P в днях, порахувати PERT (O + 4M + P) / 6 і σ = (P − O) / 6, подати підсумок як E ± 2σ; вести RAID log (Risks, Assumptions, Issues, Dependencies) з ≥ 8 записів, кожен з власником.
  en: Break the POC and production into ≥ 8 work items each, give O/M/P in days for every item, compute PERT (O + 4M + P) / 6 and σ = (P − O) / 6, and present the total as E ± 2σ. Keep a RAID log (Risks, Assumptions, Issues, Dependencies) of ≥ 8 entries, each with an owner.

### Project

uk: Повний pre-sales пакет для вигаданої логістичної компанії з Tasks 1–6, яка хоче автоматизувати прийом замовлень з email: (1) нотатки discovery з картою стейкхолдерів (5 груп) і as-is процесом з місячними обсягами, часом обробки та часткою помилок як baseline; (2) матриця пріоритизації з 5+ use cases з цінністю в EUR/рік і оцінками feasibility та обґрунтуванням вибору в одному абзаці; (3) SOW для POC з in/out of scope, залежностями від замовника з датами та числовими критеріями приймання (наприклад, line F1 ≥ 0.9) на тестовому наборі з 50+ розмічених email із замовленнями, який ви пишете як погоджений із замовником; (4) оцінка POC і production діапазонами PERT (E ± 2σ) з RAID log з 8+ записів із власниками, а також робоче демо POC, яке проганяє цей тестовий набір і друкує кожну метрику приймання (точність номера PO, точність дати доставки, line F1, order exact match) з pass/fail і загальним вердиктом. (Платний API, < $1.)
en: A full pre-sales package for the fictional logistics company from Tasks 1–6, which wants to automate order intake from email: (1) discovery notes with a stakeholder map (5 groups) and the as-is process with monthly volumes, handling time and error rate as the baseline; (2) a prioritisation matrix of 5+ use cases with value in EUR/year and feasibility scores, and a one-paragraph justification of the choice; (3) a POC SOW with in/out of scope, customer dependencies with dates and numeric acceptance criteria (for example, line F1 ≥ 0.9) on a test set of 50+ labelled order emails that you write as the set agreed with the customer; (4) PERT range estimates (E ± 2σ) for the POC and for production with a RAID log of 8+ entries with owners, plus a working POC demo that runs that test set and prints each acceptance metric (PO number accuracy, delivery date accuracy, line F1, order exact match) with pass/fail and the overall verdict. (Paid API, < $1.)

### Quiz: basic

#### 1

uk: Хто має погодити критерії приймання POC?
en: Who should sign off the acceptance criteria of a POC?

- [ ] uk: Інженер, який будує POC, бо він знає обмеження моделі
  en: The engineer building the POC, as they know the model's limits
- [ ] uk: Провайдер моделі на основі своїх публічних benchmarks
  en: The model provider, based on its public benchmarks
- [x] uk: Бізнес-власник із боку замовника, ще до старту POC
  en: The customer's business owner, before the POC starts
- [ ] uk: Ніхто: POC дослідницький, критерії визначають після демо
  en: Nobody: a POC is exploratory, criteria are set after the demo

why.uk: Критерії приймання — це домовленість із замовником про те, що вважати успіхом. Якщо їх не погодити заздалегідь, результат POC оцінюватимуть за враженням від демо, і рішення про наступний етап стане суперечкою.
why.en: Acceptance criteria are an agreement with the customer about what counts as success. If they are not agreed in advance, the POC is judged by how the demo felt, and the decision about the next stage turns into an argument.

#### 2

uk: Чим POC відрізняється від pilot?
en: How does a POC differ from a pilot?

- [ ] uk: POC працює з реальними користувачами в production, pilot — лише на синтетичних даних
  en: A POC runs with real users in production, a pilot only on synthetic data
- [ ] uk: Pilot — це урізаний POC без інтеграцій, щоб заощадити бюджет
  en: A pilot is a cut-down POC without integrations, to save budget
- [ ] uk: Це той самий етап, назва залежить лише від контракту
  en: They are the same stage; the name depends only on the contract
- [x] uk: POC доводить, що це можливо, pilot — у реальній роботі користувачів
  en: A POC proves it can work; a pilot runs in real users' work

why.uk: POC відповідає на питання «чи це взагалі працює на даних замовника», зазвичай у пісочниці. Pilot перевіряє, чи рішення приносить користь у справжньому процесі з інтеграціями, і лише після нього планують повний rollout.
why.en: A POC answers "does this work at all on the customer's data", usually in a sandbox. A pilot checks whether the solution delivers value in the real process with integrations, and only after it is the full rollout planned.

#### 3

uk: Для задачі оцінки three-point: optimistic = 4, most likely = 6, pessimistic = 14 днів. Яка оцінка PERT?
en: A three-point estimate for a task: optimistic = 4, most likely = 6, pessimistic = 14 days. What is the PERT estimate?

- [ ] uk: 6 днів
  en: 6 days
- [x] uk: 7 днів
  en: 7 days
- [ ] uk: 8 днів
  en: 8 days
- [ ] uk: 14 днів
  en: 14 days

why.uk: PERT = (O + 4M + P) / 6 = (4 + 24 + 14) / 6 = 7. Довгий песимістичний «хвіст» зсуває очікуване значення вище за most likely, тому одна цифра «6 днів» була б занадто оптимістичною.
why.en: PERT = (O + 4M + P) / 6 = (4 + 24 + 14) / 6 = 7. The long pessimistic tail pushes the expected value above the most likely one, so a single "6 days" would be too optimistic.

#### 4

uk: «POC не може стартувати, доки IT-команда замовника не відкриє доступ до архіву в SharePoint». До якої категорії RAID log це належить?
en: "The POC cannot start until the customer's IT team opens access to the SharePoint archive." Which RAID log category is this?

- [ ] uk: Assumption — припущення
  en: Assumption
- [ ] uk: Issue — проблема, що вже сталася
  en: Issue, a problem that has already happened
- [x] uk: Dependency — залежність
  en: Dependency
- [ ] uk: Risk — можлива подія
  en: Risk, a possible event

why.uk: Це робота іншої сторони, без якої ваша робота не почнеться, тобто залежність. Її записують із власником і датою; якщо дату зірвуть, вона породжує issue, а ймовірність зриву можна окремо внести як risk.
why.en: This is work by another party without which your work cannot start, i.e. a dependency. It is recorded with an owner and a date; if the date slips it creates an issue, and the chance of slipping can be logged separately as a risk.

#### 5

uk: Навіщо на discovery фіксувати baseline поточного процесу (обсяг, час обробки, частку помилок)?
en: Why record the current process baseline (volume, handling time, error rate) during discovery?

- [x] uk: Без нього результат POC не перекласти в бізнес-цінність
  en: Without it the POC result cannot be turned into business value
- [ ] uk: Модель бере ці цифри як few-shot приклади для prompt
  en: The model reads these numbers as few-shot prompt examples
- [ ] uk: Цього вимагає EU AI Act для кожної AI-системи
  en: The EU AI Act requires it for every AI system
- [ ] uk: Тоді на POC можна обійтися без тестового набору
  en: It lets the POC do without a test set

why.uk: Цінність рішення — це різниця між «було» і «стало»: зекономлені години, менше помилок, швидша обробка. Без baseline немає з чим порівнювати, і business case тримається на припущеннях.
why.en: The value of a solution is the difference between before and after: hours saved, fewer errors, faster handling. Without a baseline there is nothing to compare with, and the business case rests on assumptions.

#### 6

uk: Посеред POC замовник просить додати другий тип документів. Як правильно зреагувати?
en: Mid-POC the customer asks to add a second document type. What is the right response?

- [ ] uk: Тихо вмістити в ті самі строки заради прихильності
  en: Quietly absorb it within the same dates to keep goodwill
- [ ] uk: Принципово відмовляти в будь-яких змінах до кінця POC
  en: Refuse any change until the POC is over, on principle
- [ ] uk: Відкласти початковий use case і перейти на новий
  en: Drop the original use case and switch to the new one
- [x] uk: Оформити change request із впливом на строки й критерії
  en: Raise a change request with its effect on dates and criteria

why.uk: Change control робить ціну зміни видимою: замовник сам вирішує, чи варто зсунути строки або критерії. Тихе розширення scope руйнує оцінку, а жорстка відмова ігнорує нову інформацію про потреби.
why.en: Change control makes the cost of a change visible: the customer decides whether moving dates or criteria is worth it. Quietly growing the scope breaks the estimate, while a flat refusal ignores new information about needs.

#### 7

uk: Замовник каже: «Хочемо додати AI у підтримку клієнтів». Що треба зробити першим, щоб із цього вийшла задача для POC?
en: The customer says: "We want to add AI to customer support." What should be done first to turn this into a POC task?

- [x] uk: Звузити до одного кроку процесу з метрикою, яку можна виміряти
  en: Narrow it to one process step with a metric that can be measured
- [ ] uk: Обрати модель і провайдера, бо від них залежить, що взагалі можливо
  en: Pick the model and provider, since they define what is possible at all
- [ ] uk: Зібрати побажання всіх відділів і закласти їх у перший POC
  en: Collect every department's wishes and put them all into the first POC
- [ ] uk: Одразу показати демо загального чат-бота на публічних даних
  en: Show a demo of a general chatbot on public data right away

why.uk: «Додати AI» — це не задача, а напрям. Задачею вона стає, коли є конкретний крок (наприклад, класифікація вхідних звернень за 12 категоріями), вхід, вихід і метрика успіху; модель обирають уже під неї.
why.en: "Add AI" is a direction, not a task. It becomes a task once there is a specific step (for example, classifying incoming tickets into 12 categories), an input, an output and a success metric; the model is chosen to fit that.

#### 8

uk: Який тестовий набір найкраще підходить для критеріїв приймання POC з витягування полів із рахунків?
en: Which test set fits best for the acceptance criteria of a POC that extracts fields from invoices?

- [ ] uk: 50 найчистіших рахунків, які замовник надіслав для першого знайомства
  en: The 50 cleanest invoices the customer sent as a first introduction
- [ ] uk: Рахунки, на яких команда налаштовувала prompt протягом усього POC
  en: The invoices the team tuned the prompt on throughout the POC
- [ ] uk: Синтетичні рахунки, згенеровані LLM за шаблоном замовника
  en: Synthetic invoices that an LLM generated from the customer's own template
- [x] uk: Випадкова вибірка з реального потоку, розмічена експертами замовника
  en: A random sample of the real flow, labelled by the customer's experts

why.uk: Набір для приймання має відображати реальний потік (скани, різні постачальники, браковані документи) і бути зафіксованим до початку роботи. Набір, на якому налаштовували prompt, завищує результат, а чисті приклади приховують складні випадки.
why.en: An acceptance set must reflect the real flow (scans, different suppliers, defective documents) and be frozen before work starts. A set the prompt was tuned on inflates the result, and clean examples hide the hard cases.

#### 9

uk: Як найкраще будувати фінальне демо POC для спонсора?
en: What is the best way to build the final POC demo for the sponsor?

- [ ] uk: Показати 5 найвдаліших прикладів, щоб не відволікати спонсора від суті
  en: Show the 5 best examples so the sponsor is not distracted from the point
- [x] uk: Показати метрики на погодженому наборі, разом із типовими помилками
  en: Show the metrics on the agreed set, along with the typical failures
- [ ] uk: Дати спонсору вільно вводити запити, а метрики не показувати
  en: Let the sponsor type free-form queries and skip the metrics
- [ ] uk: Записати відео заздалегідь, щоб уникнути збоїв моделі наживо
  en: Pre-record a video to avoid live model failures

why.uk: Демо на відібраних прикладах створює очікування, яких production не виправдає, і потім це бʼє по довірі. Метрики на погодженому наборі й чесний розбір типових помилок дають спонсору підставу для рішення про pilot.
why.en: A demo on hand-picked examples sets expectations production will not meet, which later damages trust. Metrics on the agreed set and an honest look at typical failures give the sponsor a basis for the pilot decision.

#### 10

uk: Use case — аналіз скарг клієнтів, у яких є імена, телефони й номери договорів. Кого з боку замовника обовʼязково залучити ще на discovery?
en: The use case is analysing customer complaints that contain names, phone numbers and contract numbers. Whom on the customer side must you involve already at discovery?

- [ ] uk: Лише власника процесу, бо саме він відповідає за кінцевий результат
  en: Only the process owner, since they alone own the final outcome
- [ ] uk: Відділ маркетингу, щоб підготувати анонс рішення
  en: The marketing team, to prepare the solution's announcement
- [x] uk: DPO та юристів, бо персональні дані потребують правової підстави
  en: The DPO and legal, as personal data need a legal basis
- [ ] uk: Нікого додатково: персональні дані стануть важливими лише в production
  en: Nobody extra: personal data only start to matter in production

why.uk: Персональні дані обробляються вже на POC, тож потрібні законна підстава, мінімізація та погодження передачі провайдеру моделі. Якщо DPO зʼявиться лише перед production, проєкт може зупинитися на вже готовому рішенні.
why.en: Personal data are processed already in the POC, so a legal basis, minimisation and approval of the transfer to the model provider are needed. If the DPO appears only before production, the project can stall with the solution already built.

#### 11

uk: Навіщо в scope-документі POC окремий розділ out-of-scope?
en: Why does a POC scope document need a separate out-of-scope section?

- [x] uk: Щоб явно зафіксувати очікування, яких POC не виконуватиме
  en: To state explicitly the expectations the POC will not meet
- [ ] uk: Щоб зберегти список ідей для наступних продажів замовнику
  en: To keep a list of ideas for future sales to the customer
- [ ] uk: Цього вимагає EU AI Act для кожного AI-проєкту в компанії
  en: The EU AI Act requires it for every AI project in a company
- [ ] uk: Щоб виконавець міг відмовитися від будь-якої додаткової роботи
  en: So the vendor can refuse any additional work at all

why.uk: Те, про що не сказали, кожна сторона домислює по-своєму: замовник чекає інтеграцію з ERP чи підтримку всіх мов, а команда — ні. Явний out-of-scope знімає ці розбіжності до старту і спрощує change control.
why.en: What is left unsaid, each side fills in its own way: the customer expects an ERP integration or every language, while the team does not. An explicit out-of-scope removes these gaps before the start and makes change control easier.

#### 12

uk: 3 000 документів на місяць, AI заощаджує 4 хвилини на кожному, година працівника коштує €50. Яка оцінка цінності на місяць?
en: 3,000 documents a month, AI saves 4 minutes on each, and an employee hour costs €50. What is the estimated value per month?

- [ ] uk: €2 500
  en: €2,500
- [ ] uk: €6 000
  en: €6,000
- [x] uk: €10 000
  en: €10,000
- [ ] uk: €12 000
  en: €12,000

why.uk: 3 000 × 4 хв = 12 000 хв = 200 годин; 200 × €50 = €10 000 на місяць. Це верхня межа: її треба зменшити на вартість рішення і час на перевірку результатів AI людьми.
why.en: 3,000 × 4 min = 12,000 min = 200 hours; 200 × €50 = €10,000 a month. This is an upper bound: subtract the cost of the solution and the time people spend checking the AI's output.

#### 13

uk: Discovery показав: 95% рахунків надходять від трьох постачальників у фіксованому машинозчитуваному PDF-шаблоні. Що варто запропонувати для цієї частини?
en: Discovery showed that 95% of invoices come from three suppliers in a fixed machine-readable PDF template. What should you propose for this part?

- [ ] uk: LLM для всіх рахунків, щоб рішення було однаковим
  en: An LLM for all invoices, so the solution is uniform
- [ ] uk: Fine-tuning моделі на рахунках саме цих трьох постачальників
  en: Fine-tune a model on the invoices of exactly these three suppliers
- [ ] uk: Агента, який сам вирішує, як читати кожен окремий рахунок
  en: An agent that decides by itself how to read each single invoice
- [x] uk: Детерміновані правила парсингу, а LLM лишити для решти 5%
  en: Deterministic parsing rules, keeping an LLM for the other 5%

why.uk: Для стабільного відомого формату правила дешевші, швидші й передбачуваніші за LLM. Частина discovery — перевірити, чи AI взагалі потрібен; LLM виправданий там, де формати різні й непередбачувані.
why.en: For a stable known format, rules are cheaper, faster and more predictable than an LLM. Part of discovery is checking whether AI is needed at all; an LLM pays off where formats vary and are unpredictable.

#### 14

uk: Чому вимогу до data residency (наприклад, «дані не залишають ЄС») треба зʼясувати ще на discovery?
en: Why must a data residency requirement (for example, "data do not leave the EU") be clarified already at discovery?

- [ ] uk: Вона впливає лише на ціну хостингу, тож її краще знати для бюджету
  en: It affects only hosting price, so it is better known for the budget
- [x] uk: Вона обмежує вибір провайдерів, моделей і регіонів уже для POC
  en: It limits providers, models and regions already for the POC
- [ ] uk: Вона важлива лише для pilot, бо POC працює на тестових даних
  en: It matters only for the pilot, since the POC runs on test data
- [ ] uk: Її провайдер моделі гарантує автоматично для всіх клієнтів
  en: The model provider guarantees it automatically for every customer

why.uk: Не кожна модель доступна в потрібному регіоні, а POC на реальних даних уже є обробкою. Якщо зʼясувати residency після POC, може виявитися, що обрана модель у production недоступна і результати POC непридатні.
why.en: Not every model is available in the required region, and a POC on real data is already processing. If residency is clarified after the POC, the chosen model may turn out to be unavailable for production and the POC results unusable.

#### 15

uk: POC мав timebox 6 тижнів. Час вийшов, а точність 81% при погодженому критерії 90%. Що правильно?
en: The POC had a 6-week timebox. Time is up, and accuracy is 81% against an agreed criterion of 90%. What is right?

- [ ] uk: Тихо продовжити роботу, доки не вийде 90%, і тоді показати результат
  en: Quietly keep working until it hits 90%, and only then show the result
- [ ] uk: Знизити критерій до 80%, щоб POC формально вважався успішним
  en: Lower the criterion to 80% so the POC formally counts as a success
- [x] uk: Показати результат і аналіз помилок, а рішення ухвалити разом
  en: Present the result and the error analysis, and decide together
- [ ] uk: Закрити проєкт без звіту, бо критерій не виконано
  en: Close the project without a report, since the criterion was missed

why.uk: Timebox перетворює POC на рішення go/no-go, а не на безстрокове дослідження. Розбір помилок показує, чи розрив закривається (і якою ціною), і замовник вирішує: продовжити з новим scope, змінити підхід чи зупинитися.
why.en: A timebox turns a POC into a go/no-go decision rather than open-ended research. The error analysis shows whether the gap can be closed (and at what cost), and the customer decides: continue with a new scope, change the approach or stop.

### Quiz: advanced

#### 1

uk: Спонсор просить фіксовану ціну за production одразу після discovery, ще до POC. Якість даних і API систем для інтеграції невідомі. Що найрозумніше запропонувати?
en: The sponsor asks for a fixed price for production right after discovery, before the POC. Data quality and the integration APIs are unknown. What is the most sensible offer?

- [ ] uk: Одну фіксовану ціну на все із запасом 10%, щоб виграти угоду
  en: One fixed price for everything with a 10% buffer, to win the deal
- [x] uk: Фіксувати ціну лише POC, а production дати діапазоном після нього
  en: Fix the POC price only; give production as a range after it
- [ ] uk: Не оцінювати нічого, доки production-систему не побудують
  en: Estimate nothing until the production system is built
- [ ] uk: Найнижчу оцінку, бо POC однаково покаже економію
  en: The lowest estimate, since the POC will show savings anyway

why.uk: На етапі discovery невизначеність найбільша, тож фіксована ціна за production — це ставка, а не оцінка. POC знімає головні невідомі (дані, інтеграції, якість), після чого діапазон для production звужується до чесного.
why.en: Uncertainty is highest at discovery, so a fixed production price is a bet, not an estimate. The POC removes the main unknowns (data, integrations, quality), after which the production range narrows to an honest one.

#### 2

uk: Discovery показав: 70% часу обробки заявки займає ручний пошук у legacy-системі, якого AI не торкається, а AI прискорює решту 30%. Що це означає для business case?
en: Discovery showed that 70% of the handling time is manual lookups in a legacy system that AI does not touch, and AI speeds up the other 30%. What does this mean for the business case?

- [ ] uk: Економія може сягнути 70%, якщо модель достатньо точна
  en: Savings can reach 70% if the model is accurate enough
- [ ] uk: Розподіл часу не важливий, важить лише точність моделі
  en: The time split does not matter, only model accuracy does
- [x] uk: Навіть ідеальна модель заощадить не більше 30% часу обробки
  en: Even a perfect model saves at most 30% of the handling time
- [ ] uk: Економія росте з розміром моделі, а не з процесом
  en: Savings grow with model size, not with the process

why.uk: Прискорення частини процесу обмежене її часткою (як у законі Амдала). Щоб отримати більше, треба змінити scope: наприклад, автоматизувати пошук через інтеграцію з legacy-системою, а не лише покращувати модель.
why.en: Speeding up part of a process is capped by that part's share (as in Amdahl's law). To get more, change the scope: for example, automate the lookup through an integration with the legacy system rather than only improving the model.

#### 3

uk: Перший кандидат на POC має високу цінність, але дані лежать у системі без API, і власника даних не визначено. Другий має середню цінність, дані доступні, ризик низький. Що обрати для першого POC?
en: The first POC candidate has high value, but its data sit in a system with no API and no data owner is identified. The second has medium value, accessible data and low risk. Which should the first POC take?

- [x] uk: Другий, а паралельно розблоковувати доступ до даних першого
  en: The second, while access to the first one's data is unblocked
- [ ] uk: Перший, бо POC має показати максимальний ROI
  en: The first, because a POC should show the highest ROI
- [ ] uk: Обидва паралельно тією самою командою, щоб заощадити час
  en: Both in parallel with the same team, to save time
- [ ] uk: Жоден, доки всі дані компанії спершу не зберуть в одному data lake
  en: Neither, until all company data are first collected in one data lake

why.uk: POC, що застряг на доступі до даних, не доводить нічого і підриває довіру. Реалізовний use case дає результат і базу для production, а тим часом можна знайти власника даних і погодити доступ для ціннішого кандидата.
why.en: A POC stuck on data access proves nothing and erodes trust. A feasible use case delivers a result and a base for production, while in the meantime you can find the data owner and agree access for the more valuable candidate.

#### 4

uk: POC досяг 92% точності на 200 чистих документах, відібраних замовником. Замовник просить оцінку production у ті самі строки, що й POC. Яка відповідь найреалістичніша?
en: The POC reached 92% accuracy on 200 clean documents picked by the customer. The customer asks for a production estimate in the same timeframe as the POC. What is the most realistic response?

- [ ] uk: Помножити зусилля POC на два — звичайний множник для production
  en: Double the POC effort, the usual production multiplier
- [ ] uk: Пообіцяти 92% у production, бо тестовий набір обрав замовник
  en: Promise 92% in production, since the customer chose the test set
- [ ] uk: Повторити POC на тих самих 200 документах, перш ніж щось оцінювати
  en: Rerun the POC on the same 200 documents before estimating anything
- [x] uk: Оцінити production окремо: інтеграції, security, evals, експлуатація
  en: Scope production on its own: integrations, security, evals, ops

why.uk: Чисті відібрані документи не відображають реальний потік, а production додає роботу, якої в POC не було: інтеграції, security review, моніторинг, підтримку, навчання користувачів. Множник «на два» — не оцінка, а 92% треба перевірити на репрезентативній вибірці.
why.en: Clean hand-picked documents do not reflect the real flow, and production adds work the POC did not have: integrations, security review, monitoring, support, user training. A "times two" multiplier is not an estimate, and the 92% has to be rechecked on a representative sample.

#### 5

uk: Замовник вимагає 99% точності класифікації. На погодженому наборі двоє його експертів розходяться у 9% випадків. Як це врахувати в критеріях приймання?
en: The customer demands 99% classification accuracy. On the agreed set two of its experts disagree in 9% of cases. How should this shape the acceptance criteria?

- [ ] uk: Лишити 99%: модель має бути кращою за людей, інакше вона просто не потрібна
  en: Keep 99%: the model must beat people, or else it is simply not needed
- [ ] uk: Прибрати спірні випадки з набору, щоб 99% стало досяжним
  en: Drop the disputed cases from the set so that 99% becomes reachable
- [ ] uk: Замінити точність на оцінку задоволеності користувачів після демо
  en: Replace accuracy with a user satisfaction score after the demo
- [x] uk: Узгодити мітки, виміряти baseline людей і ставити ціль відносно нього
  en: Reconcile labels, measure the human baseline, set the target from it

why.uk: Якщо експерти не згодні між собою, «правильна відповідь» для 9% випадків не визначена, і 99% неможливо навіть виміряти. Спершу узгоджують правила розмітки, потім вимірюють, як працюють люди, і ціль формулюють відносно цього baseline; прибрати складні випадки — означає приховати реальний потік.
why.en: When experts disagree, the "right answer" is undefined for 9% of cases, and 99% cannot even be measured. First reconcile the labelling rules, then measure how people perform, and state the target relative to that baseline; dropping hard cases hides the real flow.

#### 6

uk: POC триває 6 тижнів, а погодження доступу до production-даних у замовника займає 8 тижнів. Який план найрозумніший?
en: The POC lasts 6 weeks, while approval for access to production data at the customer takes 8 weeks. What is the most sensible plan?

- [x] uk: Будувати на знеособленій вибірці, а приймання — на реальних даних
  en: Build on a de-identified sample, run acceptance on the real data
- [ ] uk: Взяти копію даних у знайомого співробітника, щоб не чекати погодження
  en: Get a copy of the data from a friendly employee to skip the approval wait
- [ ] uk: Провести весь POC на синтетичних даних і вважати його прийнятим
  en: Run the whole POC on synthetic data and treat it as accepted
- [ ] uk: Почати POC лише після погодження і не планувати нічого до того
  en: Start the POC only after approval and plan nothing before it

why.uk: Знеособлена або вже погоджена вибірка дозволяє будувати пайплайн, а приймання на реальних даних переноситься на дату погодження; це фіксують у RAID log як залежність із власником. Неформальна копія порушує політики, а синтетичні дані не доводять, що рішення працює на справжньому потоці.
why.en: A de-identified or already approved sample lets you build the pipeline, while acceptance on real data moves to the approval date; this goes into the RAID log as a dependency with an owner. An informal copy breaks policy, and synthetic data do not prove the solution works on the real flow.

#### 7

uk: POC досяг цільової точності з frontier-моделлю, але вартість становить €0.40 на документ, а business case допускає не більше €0.05. Що далі?
en: The POC hit the target accuracy with a frontier model, but the cost is €0.40 per document while the business case allows at most €0.05. What next?

- [ ] uk: Вважати POC успішним, бо ціни на моделі однаково постійно падають
  en: Treat the POC as a success, since model prices keep falling anyway
- [x] uk: Записати критерій вартості як невиконаний і перевірити дешевші варіанти
  en: Record the cost criterion as unmet and test cheaper options
- [ ] uk: Перенести оптимізацію вартості на етап production, уже після rollout
  en: Defer cost optimisation to production after the rollout
- [ ] uk: Підняти ціну для замовника, щоб покрити різницю у вартості
  en: Raise the price to the customer to cover the cost difference

why.uk: Вартість на задачу — такий самий критерій приймання, як точність: восьмикратний розрив знищує business case. Перед рішенням про pilot варто випробувати меншу модель, routing, коротший prompt чи batch на тому самому наборі й показати компроміс між якістю і вартістю.
why.en: Cost per task is an acceptance criterion just like accuracy: an eightfold gap destroys the business case. Before the pilot decision, try a smaller model, routing, a shorter prompt or batch on the same set and show the quality versus cost trade-off.

#### 8

uk: POC пройшов усі критерії, але перед pilot служба безпеки замовника заблокувала проєкт: обраний провайдер моделі не входить до затверджених. Яка помилка була на discovery?
en: The POC met every criterion, but before the pilot the customer's security team blocked the project: the chosen model provider is not on the approved list. What went wrong at discovery?

- [ ] uk: Команда обрала надто сильну модель, хоча цілком вистачило б меншої
  en: The team chose too strong a model when a smaller one would have done
- [ ] uk: Критерії приймання були занадто суворими для цього use case
  en: The acceptance criteria were too strict for this use case
- [x] uk: IT і security не було в карті стейкхолдерів
  en: IT and security were left off the stakeholder map
- [ ] uk: POC варто було робити одразу в production-середовищі замовника
  en: The POC should have run in the customer's production environment

why.uk: Затверджені провайдери, мережеві вимоги та процедура security review — це обмеження, які треба знати до вибору архітектури POC. Їх зʼясовують зі службою безпеки на discovery і фіксують як припущення, інакше успішний POC доводиться переробляти.
why.en: Approved providers, network requirements and the security review procedure are constraints you must know before choosing the POC architecture. They are clarified with security at discovery and recorded as assumptions, otherwise a successful POC has to be rebuilt.

#### 9

uk: Витягування реквізитів із рахунків: неправильний IBAN призводить до платежу не тому одержувачу, а порожнє поле людина просто заповнює вручну. Який критерій приймання найкращий?
en: Extracting payment details from invoices: a wrong IBAN leads to paying the wrong recipient, while an empty field is simply filled in by a person. Which acceptance criterion is best?

- [ ] uk: Середня точність по всіх полях документа не нижче 95%
  en: Average accuracy across all document fields of at least 95%
- [ ] uk: Частка повністю заповнених документів у наборі не нижче 98%
  en: At least 98% of documents in the set fully filled in
- [ ] uk: Оцінка якості від LLM-as-judge не нижче 4 балів з 5
  en: An LLM-as-judge quality score of at least 4 points out of 5
- [x] uk: Майже нуль хибних IBAN, а сумнівні — людині на перевірку
  en: Near-zero wrong IBANs, doubtful ones sent to a person

why.uk: Ціна помилок несиметрична: хибне значення коштує набагато більше, ніж пропуск. Тому для критичних полів міряють precision і дозволяють моделі утримуватися від відповіді, а вимога «все заповнено» штовхає модель вгадувати.
why.en: The cost of errors is asymmetric: a wrong value costs far more than a missing one. So critical fields are measured by precision and the model is allowed to abstain, while a "fully filled in" target pushes the model to guess.

#### 10

uk: POC на тестовому наборі пройдено, і замовник погоджує pilot з 30 операторами. Що має додатися до критеріїв успіху pilot порівняно з POC?
en: The POC passed on the test set, and the customer agrees to a pilot with 30 operators. What must the pilot's success criteria add compared with the POC?

- [x] uk: Бізнес-метрики в роботі: час обробки, частка правок, adoption
  en: Business metrics in real work: handling time, edit rate, adoption
- [ ] uk: Нічого: якщо точність на наборі вже досягнуто, pilot — лише формальність
  en: Nothing: once accuracy on the set is reached, the pilot is just a formality
- [ ] uk: Лише точність на більшому тестовому наборі, ніж у POC
  en: Only accuracy on a larger test set than in the POC
- [ ] uk: Кількість функцій, доданих за побажаннями операторів
  en: The number of features added at the operators' request

why.uk: Pilot перевіряє, чи рішення дає цінність у справжньому процесі: чи скоротився час відносно baseline, як часто оператори виправляють результат і чи вони взагалі ним користуються. Висока точність без adoption не дає business case.
why.en: A pilot checks whether the solution delivers value in the real process: whether handling time dropped against the baseline, how often operators correct the output and whether they use it at all. High accuracy without adoption gives no business case.

## Skill: ai-solution-architecture

uk: Архітектура AI-рішень
en: AI solution architecture
requires: requirements-scoping, rag-pipelines, agent-architecture

### Description

uk: Вибір підходу під use case: prompting, RAG, workflow чи агент, fine-tuning чи класичне ML і їх комбінації; build versus buy (готовий SaaS copilot, керований хмарний сервіс, власна розробка). Reference architectures на хмарних AI-платформах (Microsoft Foundry, Amazon Bedrock, Google Cloud), нефункціональні вимоги (latency, доступність, throughput, residency, стеля витрат), моделі ємності (pay-as-you-go versus provisioned throughput) і ризики залежності від провайдера. Фіксація рішень в ADR і ревʼю дизайну за Well-Architected frameworks.
en: Choosing the approach for a use case: prompting, RAG, a workflow or an agent, fine-tuning or classic ML, and combinations of them; build versus buy (an off-the-shelf SaaS copilot, a managed cloud service, your own build). Reference architectures on cloud AI platforms (Microsoft Foundry, Amazon Bedrock, Google Cloud), non-functional requirements (latency, availability, throughput, residency, a cost ceiling), capacity models (pay-as-you-go versus provisioned throughput) and provider lock-in risks. Recording decisions as ADRs and reviewing designs against Well-Architected frameworks.

### Sources

- [Azure Architecture Center: Baseline Microsoft Foundry chat reference architecture](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat)
- [AWS Well-Architected: Generative AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html)
- [Google Cloud: RAG infrastructure for generative AI using Vertex AI](https://cloud.google.com/architecture/rag-capable-gen-ai-app-using-vertex-ai)
- [Azure Well-Architected: AI workloads](https://learn.microsoft.com/en-us/azure/well-architected/ai/)
- [OpenAI: Model optimization](https://developers.openai.com/api/docs/guides/model-optimization)
- [Michael Nygard: Documenting architecture decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

### Tasks

- uk: Заповнити таблицю рішень (prompting, RAG, workflow, агент, fine-tuning, класичне ML) з вирішальним чинником для 5 use cases: FAQ-бот по HR-довіднику, що оновлюється щотижня; витяг полів з рахунків у JSON; прогноз відтоку клієнтів з CRM-таблиці; перебронювання подорожі через кілька API; переписування описів товарів у стилі бренду.
  en: Fill in a decision table (prompting, RAG, workflow, agent, fine-tuning, classic ML) with the deciding factor for 5 use cases: an FAQ bot over an HR handbook updated weekly; extracting invoice fields into JSON; predicting customer churn from a CRM table; rebooking a trip across several APIs; rewriting product descriptions in the brand voice.
- uk: Взяти Azure reference architecture «Baseline Microsoft Foundry chat» і перемалювати її для FAQ-бота з Task 1 як C4 container diagram у Mermaid (`C4Container`) або Structurizr, позначивши мережеві межі, identities і всі сховища даних; результат — файл діаграми й рендер PNG.
  en: Take the Azure "Baseline Microsoft Foundry chat" reference architecture and redraw it for the Task 1 FAQ bot as a C4 container diagram in Mermaid (`C4Container`) or Structurizr, marking network boundaries, identities and every data store. Output: the diagram source and a rendered PNG.
- uk: Написати 3 ADR у форматі Nygard (context, decision, status, consequences) для одного рішення: провайдер моделі, сховище для retrieval, workflow чи агент; одне з них замінити новим ADR зі статусом superseded, а не редагуванням.
  en: Write 3 ADRs in Nygard format (context, decision, status, consequences) for one solution: the model provider, the retrieval store, and workflow versus agent; replace one of them with a new ADR that supersedes it instead of editing it.
- uk: Записати 6 NFR як вимірювані сценарії для chat-сервісу з L3 llm-apis (p95 latency, доступність, піковий RPM/TPM, регіон residency, RTO/RPO — допустимий час відновлення і втрата даних, місячна стеля витрат) і перевірити p95 latency навантажувальним тестом k6 або Locust (5 RPS, 5 хв), записавши виміряне значення і «пройдено / ні»; для тесту взяти дешеву модель, наприклад Haiku 5.5 (1500 запитів). (Платний API, ~$0.3 на Haiku 5.5, ~$10–15 на Opus 5.5.)
  en: Write 6 NFRs as measurable scenarios for the llm-apis chat service (p95 latency, availability, peak RPM/TPM, residency region, RTO/RPO, meaning the allowed recovery time and data loss, and a monthly cost ceiling), and verify p95 latency with a k6 or Locust load test (5 RPS for 5 minutes), recording the measured value and pass/fail; use a cheap model such as Haiku 5.5 for the test (1,500 requests). (Paid API, ~$0.3 on Haiku 5.5, ~$10–15 on Opus 5.5.)
- uk: Для внутрішнього асистента по знаннях на 500 працівників порівняти в таблиці Microsoft 365 Copilot, керований хмарний RAG-сервіс (наприклад, Amazon Bedrock Knowledge Bases) і власну розробку за оцінками 1–5 (функції, контроль даних, інтеграції, lock-in) і TCO на 3 роки за публічними цінами з розписаним розрахунком, плюс абзац рекомендації.
  en: For an internal knowledge assistant for 500 employees, compare Microsoft 365 Copilot, a managed cloud RAG service (for example, Amazon Bedrock Knowledge Bases) and a custom build in a table with 1–5 scores (capability fit, data control, integration effort, lock-in) and a 3-year TCO from public prices with the calculation shown, plus a one-paragraph recommendation.
- uk: Для профілю 200k TPM у середньому, 1M TPM на піку, 10 год/день у робочі дні, за поточними цінами Azure OpenAI (PTU і pay-as-you-go для однієї моделі) порахувати в таблиці точку беззбитковості provisioned throughput у % завантаження і двома реченнями описати, що відбувається з latency і вартістю на піках понад зарезервовану ємність.
  en: For a profile of 200k TPM on average, 1M TPM at peak and 10 hours a day on weekdays, use current Azure OpenAI prices (PTU and pay-as-you-go for one model) to compute in a spreadsheet the utilisation % at which provisioned throughput breaks even, and describe in two sentences what happens to latency and cost at peaks above the reserved capacity.

### Project

uk: Дизайн рішення для асистента фахівців з урегулювання страхових випадків над полісами та історією справ із діями в системі обробки claims (синтетичні дані: 20+ документів полісів і 30+ справ, які ви генеруєте): (1) таблиця рішення щонайменше для 3 альтернативних підходів (наприклад, RAG, workflow, агент; build чи buy) з оцінками 1–5 за кожним критерієм і обґрунтованим вибором; (2) C4 container діаграма (Mermaid або Structurizr) reference architecture на одній хмарній платформі з мережевими межами, identities і сховищами даних, плюс 5+ ADR у форматі Nygard; (3) 6+ NFR як вимірювані сценарії (p95 latency, availability, пікова пропускна здатність, residency, RTO/RPO, місячна стеля вартості), кожна зі способом перевірки, і оцінка вартості при очікуваному та 3x навантаженні, включно з точкою беззбитковості provisioned throughput проти pay-as-you-go; (4) тонкий vertical slice обраної архітектури, розгорнутий на цій платформі, який виконує NFR щодо p95 latency в навантажувальному тесті з 300+ запитів при 2 RPS, а виміряне p95 і pass/fail записано в README. (Платний API, ~$5; хмарний акаунт, ~$2–5, видаліть ресурси після завершення.)
en: A solution design for an assistant for insurance claims handlers over policies and case history, with actions in the claims system (synthetic data: 20+ policy documents and 30+ claim cases that you generate): (1) a decision table of at least 3 alternative approaches (for example, RAG, a workflow, an agent; build versus buy) with 1–5 scores per criterion and a justified choice; (2) a C4 container diagram (Mermaid or Structurizr) of the reference architecture on one cloud platform with network boundaries, identities and data stores, plus 5+ ADRs in Nygard format; (3) 6+ NFRs written as measurable scenarios (p95 latency, availability, peak throughput, residency, RTO/RPO, monthly cost ceiling), each with a verification method, and a cost estimate at the expected and 3x load, including the break-even point of provisioned throughput versus pay-as-you-go; (4) a thin vertical slice of the chosen architecture deployed on that platform that meets the p95 latency NFR in a load test of 300+ requests at 2 RPS, with the measured p95 and pass/fail recorded in the README. (Paid API, ~$5; cloud account, ~$2–5, delete the resources afterwards.)

### Quiz: basic

#### 1

uk: Каталог товарів замовника змінюється щодня, а асистент має відповідати про актуальні ціни. Який основний підхід?
en: The customer's product catalogue changes daily and the assistant must answer about current prices. What is the primary approach?

- [ ] uk: Щоночі робити fine-tuning моделі на каталозі
  en: Fine-tune the model on the catalogue every night
- [ ] uk: Взяти більшу модель із ширшими загальними знаннями
  en: Use a larger model with broader general knowledge
- [ ] uk: Щомісяця оновлювати каталог у `system` prompt
  en: Update the `system` prompt catalogue monthly
- [x] uk: RAG або tool call до каталогу в момент запиту
  en: RAG or a tool call to the catalogue at query time

why.uk: Знання, що часто змінюються, мають надходити в момент запиту з джерела істини. Fine-tuning погано «вписує» конкретні факти і щоразу відстає, а місячне оновлення prompt дає застарілі ціни.
why.en: Frequently changing knowledge should arrive at query time from the source of truth. Fine-tuning is poor at instilling specific facts and always lags, and a monthly prompt update gives stale prices.

#### 2

uk: Замовник хоче прогнозувати відтік клієнтів за 40 табличними ознаками і має 3 роки розміченої історії. Який розумний baseline?
en: The customer wants to predict churn from 40 tabular features and has 3 years of labelled history. What is a sensible baseline?

- [ ] uk: LLM-агент, який читає кожен профіль клієнта і вирішує
  en: An LLM agent that reads each customer profile and decides
- [x] uk: Gradient boosting на табличних ознаках
  en: Gradient boosting on the tabular features
- [ ] uk: RAG над минулими випадками відтоку з frontier-моделлю
  en: RAG over past churn cases with a frontier model
- [ ] uk: Fine-tuning LLM на профілях клієнтів у вигляді тексту
  en: Fine-tuning an LLM on customer profiles as text

why.uk: Для табличних даних з мітками класичне ML (gradient boosting) зазвичай точніше, дешевше і легше пояснюється, ніж LLM. LLM має сенс там, де є неструктурований текст або генерація.
why.en: For labelled tabular data, classic ML (gradient boosting) is usually more accurate, cheaper and easier to explain than an LLM. An LLM makes sense where there is unstructured text or generation.

#### 3

uk: Що фіксує Architecture Decision Record (ADR)?
en: What does an Architecture Decision Record (ADR) capture?

- [ ] uk: Перелік усіх компонентів системи з їхніми версіями
  en: A list of all system components with their versions
- [x] uk: Одне рішення з його контекстом і наслідками
  en: One decision with its context and consequences
- [ ] uk: Протоколи всіх архітектурних обговорень
  en: Minutes of every architecture discussion
- [ ] uk: Поточну топологію розгортання, згенеровану з IaC
  en: The current deployment topology generated from IaC

why.uk: ADR — короткий документ про одне значуще рішення: чому його ухвалили (context), що вирішили, статус і які наслідки (зокрема негативні). Застарілі ADR не редагують, а замінюють новими, тож історія рішень зберігається.
why.en: An ADR is a short document about one significant decision: why it was made (context), what was decided, its status and its consequences, including the negative ones. Outdated ADRs are not edited but superseded by new ones, so the history of decisions is kept.

#### 4

uk: Замовник хоче загального асистента для чернеток листів і підсумків зустрічей у Microsoft 365. Що зазвичай оцінюють першим?
en: The customer wants a general assistant for drafting emails and summarising meetings in Microsoft 365. What is usually evaluated first?

- [ ] uk: Власний RAG над усіма поштовими скриньками й календарями від вашої команди
  en: A custom RAG over all mailboxes and calendars built by your own team
- [ ] uk: Fine-tuning відкритої моделі на листах компанії
  en: Fine-tuning an open model on the company's emails
- [ ] uk: Multi-agent систему з окремим спеціалізованим агентом на кожен застосунок
  en: A multi-agent system with a separate specialised agent per app
- [x] uk: Готовий асистент, вбудований в їхній наявний пакет
  en: An off-the-shelf assistant built into their existing suite

why.uk: Для типових задач у поширеному пакеті готовий продукт уже має інтеграції, права доступу та підтримку. Власну розробку варто робити там, де є специфічні дані, процеси чи вимоги, яких готовий продукт не покриває.
why.en: For common tasks in a widespread suite, an off-the-shelf product already has the integrations, permissions and support. A custom build pays off where there are specific data, processes or requirements the product does not cover.

#### 5

uk: Яка з NFR сформульована правильно?
en: Which NFR is stated correctly?

- [x] uk: «p95 time to first token до 2 с при 50 одночасних користувачах»
  en: "p95 time to first token under 2 s at 50 concurrent users"
- [ ] uk: «Система має бути швидкою і надійною для всіх користувачів завжди»
  en: "The system must be fast and reliable for all users at all times"
- [ ] uk: «Використовувати найточнішу й найпотужнішу модель, доступну на ринку»
  en: "Use the most accurate and capable model available on the market"
- [ ] uk: «Latency має бути настільки низькою, наскільки дозволяє провайдер»
  en: "Latency should be as low as the provider allows"

why.uk: NFR має бути вимірюваною: метрика, поріг і умови навантаження. «Швидко і надійно» не можна перевірити, а вибір моделі — це рішення дизайну, а не вимога.
why.en: An NFR must be measurable: a metric, a threshold and load conditions. "Fast and reliable" cannot be verified, and the choice of model is a design decision, not a requirement.

#### 6

uk: Що дає provisioned throughput порівняно з pay-as-you-go?
en: What does provisioned throughput give compared with pay-as-you-go?

- [ ] uk: Нижчу ціну за токен за будь-якого обсягу і профілю трафіку
  en: A lower price per token at any traffic level and pattern
- [ ] uk: Автоматичний доступ до новіших моделей без міграції
  en: Automatic access to newer models without migration
- [x] uk: Зарезервовану ємність, за яку платять навіть без використання
  en: Reserved capacity that is paid for even when unused
- [ ] uk: Необмежений throughput понад придбані одиниці
  en: Unlimited throughput beyond the purchased units

why.uk: Provisioned throughput резервує ємність під модель і дає передбачувану latency, але оплачується за час, а не за токени. Він вигідний за стабільного високого навантаження; трафік понад резерв треба обробляти окремо, наприклад через pay-as-you-go.
why.en: Provisioned throughput reserves capacity for a model and gives predictable latency, but is paid for by time rather than by tokens. It pays off under steady high load; traffic above the reservation has to be handled separately, for example through pay-as-you-go.

#### 7

uk: Потрібно витягувати 15 полів із вхідних листів у фіксовану JSON-схему. Із чого почати?
en: You need to extract 15 fields from incoming emails into a fixed JSON schema. Where should you start?

- [x] uk: Prompting зі structured output та eval-набором
  en: Prompting with structured output and an eval set
- [ ] uk: Fine-tuning моделі на кількох тисячах прикладів листів
  en: Fine-tuning a model on several thousand example emails
- [ ] uk: Агент, який сам вирішує, які поля шукати в кожному листі
  en: An agent that decides by itself which fields to look for in each email
- [ ] uk: RAG над архівом листів, щоб модель бачила схожі
  en: RAG over the email archive so the model sees similar ones

why.uk: Витягування в задану схему — типова задача, яку сучасні моделі розвʼязують prompting зі structured output. Eval-набір покаже, чи цього достатньо; fine-tuning і складніші підходи мають сенс, лише якщо простий не досягає критеріїв.
why.en: Extracting into a given schema is a typical task that current models solve with prompting and structured output. An eval set shows whether that is enough; fine-tuning and more complex approaches make sense only if the simple one misses the criteria.

#### 8

uk: Prompt-only рішення на погодженому eval-наборі вже виконує всі критерії приймання. Команда хоче ще й fine-tuning «про всяк випадок». Що відповісти?
en: A prompt-only solution already meets every acceptance criterion on the agreed eval set. The team also wants fine-tuning "just in case". What do you answer?

- [ ] uk: Погодитися: fine-tuned модель стабільніша на рідкісних випадках, це страховка
  en: Agree: a fine-tuned model is steadier on rare cases, so it is insurance
- [ ] uk: Погодитися, бо fine-tuned модель не залежить від провайдера
  en: Agree, since a fine-tuned model does not depend on the provider
- [x] uk: Лишити prompt-only і повертатися до fine-tuning лише за даними evals
  en: Stay prompt-only and revisit fine-tuning only when evals call for it
- [ ] uk: Замінити prompt на fine-tuning, щоб не підтримувати два варіанти
  en: Replace the prompt with fine-tuning to avoid keeping two variants

why.uk: Fine-tuning додає пайплайн даних, перенавчання при зміні моделі чи вимог і окремі витрати, а виграшу тут не видно. Простіший підхід, що виконує критерії, легше підтримувати; eval-набір покаже, коли якість просяде і щось треба міняти.
why.en: Fine-tuning adds a data pipeline, retraining when the model or requirements change, and extra cost, with no visible gain here. A simpler approach that meets the criteria is easier to maintain; the eval set shows when quality drops and something must change.

#### 9

uk: Як розумно обирати модель для нового use case?
en: What is a sensible way to choose the model for a new use case?

- [ ] uk: Взяти лідера публічного рейтингу і більше не повертатися до вибору
  en: Take the public leaderboard leader and never revisit the choice
- [ ] uk: Почати з найменшої моделі й нарощувати, доки замовник не схвалить демо
  en: Start with the smallest model and scale up until the customer likes the demo
- [ ] uk: Обрати модель, яку вже використовує інша команда замовника
  en: Pick the model another team at the customer already uses
- [x] uk: Сильна модель задає стелю якості на evals, потім пробують дешевші
  en: A strong model sets the quality ceiling on evals, then try cheaper ones

why.uk: Найсильніша модель на власному eval-наборі показує, чи задача взагалі розвʼязна і яка стеля якості. Потім пробують менші й дешевші моделі та беруть найдешевшу, що досі виконує критерії щодо якості, latency і вартості.
why.en: The strongest model on your own eval set shows whether the task is solvable at all and where the quality ceiling is. Then try smaller, cheaper models and take the cheapest one that still meets the quality, latency and cost criteria.

#### 10

uk: Чат-асистент працює на кількох stateless-інстансах за load balancer. Де зберігати історію розмови?
en: A chat assistant runs on several stateless instances behind a load balancer. Where should the conversation history live?

- [ ] uk: У памʼяті процесу того інстансу, який обробив перший запит
  en: In the process memory of the instance that served the first request
- [x] uk: У зовнішньому сховищі з ключем за ідентифікатором розмови
  en: In an external store keyed by the conversation ID
- [ ] uk: У вагах моделі через регулярний fine-tuning на розмовах
  en: In the model weights through regular fine-tuning on conversations
- [ ] uk: Лише в браузері користувача, без копії на сервері
  en: Only in the user's browser, with no copy on the server

why.uk: Наступний запит може потрапити на інший інстанс, а інстанс може перезапуститися, тож стан має жити в спільному сховищі (база даних чи кеш). Так само простіше застосувати політики зберігання й видалення даних.
why.en: The next request may land on another instance, and an instance may restart, so state must live in a shared store (a database or a cache). It also makes retention and deletion policies easier to enforce.

#### 11

uk: Extraction-пайплайн іноді помиляється в сумах договорів, а ці помилки дорогі. Як вбудувати людську перевірку?
en: An extraction pipeline sometimes gets contract amounts wrong, and those errors are costly. How should human review be built in?

- [ ] uk: Перевіряти вручну кожен документ, інакше автоматизація небезпечна
  en: Review every document by hand, as otherwise automation is unsafe
- [ ] uk: Просити модель у prompt бути уважнішою до сум
  en: Ask the model in the prompt to be more careful with amounts
- [ ] uk: Перевіряти випадкові 1% документів раз на місяць
  en: Check a random 1% of documents once a month
- [x] uk: Черга перевірки для документів, що не пройшли валідацію чи поріг
  en: A review queue for documents that fail validation or a threshold

why.uk: Детерміновані перевірки (сума збігається з рядками, формат валюти) і поріг впевненості відсіюють ризиковані випадки в чергу, а решта проходить автоматично. Виправлення рецензентів варто зберігати: вони поповнюють eval-набір.
why.en: Deterministic checks (the amount matches the line items, currency format) and a confidence threshold send risky cases to a queue, while the rest pass automatically. Reviewers' corrections are worth keeping: they feed the eval set.

#### 12

uk: Надходить 4 000 документів на день, 15% із них ідуть у чергу людської перевірки, і один рецензент перевіряє 150 документів на день. Скільки рецензентів потрібно на середнє навантаження?
en: 4,000 documents arrive a day, 15% of them go to the human review queue, and one reviewer checks 150 documents a day. How many reviewers are needed for the average load?

- [ ] 3
- [x] 4
- [ ] 6
- [ ] 27

why.uk: 4 000 × 0.15 = 600 документів на день; 600 / 150 = 4 рецензенти. Це середнє: для піків, відпусток і зростання частки сумнівних випадків потрібен запас.
why.en: 4,000 × 0.15 = 600 documents a day; 600 / 150 = 4 reviewers. That is the average: peaks, holidays and a rising share of doubtful cases need headroom.

#### 13

uk: Яка вимога найсильніше обґрунтовує self-hosted open-weight модель замість керованого API?
en: Which requirement most strongly justifies a self-hosted open-weight model instead of a managed API?

- [ ] uk: Бажання команди мати найновішу frontier-модель від першого дня
  en: The team's wish to have the newest frontier model from day one
- [ ] uk: Невелике навантаження в кілька сотень запитів на день
  en: A light load of a few hundred requests a day
- [x] uk: Дані за договором не можуть залишати інфраструктуру замовника
  en: By contract, data cannot leave the customer's infrastructure
- [ ] uk: Потреба швидко запустити POC без DevOps-команди
  en: The need to launch a POC quickly without a DevOps team

why.uk: Якщо дані не можна передавати третій стороні, self-hosting стає обовʼязковим, а не оптимізацією. За малого навантаження, без власної DevOps-команди чи для доступу до frontier-моделей керований API зазвичай вигідніший.
why.en: If data cannot go to a third party, self-hosting becomes mandatory rather than an optimisation. For a light load, without an in-house DevOps team or for access to frontier models, a managed API is usually the better deal.

#### 14

uk: Навіщо проводити ревʼю дизайну за Well-Architected framework (наприклад, AWS Generative AI Lens чи Azure Well-Architected для AI workloads)?
en: Why review a design against a Well-Architected framework (for example, the AWS Generative AI Lens or Azure Well-Architected for AI workloads)?

- [x] uk: Щоб системно знайти ризики за напрямами до початку розробки
  en: To find risks systematically, area by area, before building
- [ ] uk: Щоб отримати сертифікат відповідності вимогам EU AI Act
  en: To obtain a certificate of compliance with the EU AI Act
- [ ] uk: Щоб автоматично згенерувати IaC для reference architecture
  en: To automatically generate IaC for the reference architecture
- [ ] uk: Щоб отримати знижку від провайдера на provisioned throughput
  en: To get a provider discount on provisioned throughput

why.uk: Такі frameworks — це структуровані питання за напрямами (security, reliability, cost, operations, performance тощо). Ревʼю виявляє прогалини, поки їх дешево виправити; сертифікатом чи генератором коду воно не є.
why.en: These frameworks are structured questions per area (security, reliability, cost, operations, performance and so on). A review finds gaps while they are cheap to fix; it is neither a certificate nor a code generator.

#### 15

uk: Скоринг шахрайства у страхових випадках: є таблична історія з мітками і вільні нотатки експертів, у яких часто є важливі сигнали. Який дизайн доречний?
en: Fraud scoring for insurance claims: there is labelled tabular history plus free-text adjuster notes that often hold important signals. Which design fits?

- [ ] uk: LLM читає весь випадок і сама ставить фінальну оцінку ризику
  en: An LLM reads the whole claim and assigns the final risk score itself
- [ ] uk: Лише gradient boosting на таблиці, а нотатки ігнорувати
  en: Gradient boosting on the table only, ignoring the free-text notes
- [x] uk: LLM чи embeddings дають ознаки з нотаток, класична модель — скор
  en: An LLM or embeddings turn notes into features; a classic model scores
- [ ] uk: RAG над минулими випадками шахрайства замість будь-якої окремої моделі
  en: RAG over past fraud cases in place of any separate scoring model

why.uk: Комбінація бере сильні сторони обох: LLM чи embeddings перетворюють неструктурований текст на ознаки, а класична модель на мітках дає відкалібрований скор, який легше валідувати й пояснити. Ігнорувати нотатки — втратити сигнал, а LLM як суддя гірше калібрований.
why.en: The combination uses the strengths of both: an LLM or embeddings turn unstructured text into features, while a classic model trained on labels gives a calibrated score that is easier to validate and explain. Ignoring the notes loses signal, and an LLM as the judge is less well calibrated.

### Quiz: advanced

#### 1

uk: Асистент пише чернетки відповідей клієнтам за політиками, що оновлюються щотижня. Prompt-only з 12 few-shot прикладами дає 84% відповідей у потрібному форматі й тоні при цілі 95%; ще більше прикладів виводить prompt за бюджет p95 latency. Є 4 000 схвалених історичних відповідей. Що обрати?
en: An assistant drafts customer replies based on policies that are updated weekly. Prompt-only with 12 few-shot examples gets 84% of replies in the required format and tone against a 95% target; adding more examples pushes the prompt over the p95 latency budget. There are 4,000 approved historical replies. What should you choose?

- [ ] uk: Лишити prompt-only і додати ще 30 прикладів, а latency компенсувати кешем відповідей
  en: Stay prompt-only and add 30 more examples, offsetting latency with a response cache
- [ ] uk: Fine-tuning на політиках і історичних відповідях разом, без retrieval
  en: Fine-tune on the policies and historical replies together, without retrieval
- [x] uk: RAG для політик плюс легкий fine-tuning на схвалених відповідях для стилю, з evals
  en: RAG for the policies plus a light fine-tune on approved replies for style, gated by evals
- [ ] uk: Перейти на більшу модель із довгим контекстом і передавати в неї всі політики
  en: Move to a larger long-context model and pass it all the policies

why.uk: Факти з політик, що змінюються, мають надходити через retrieval, а не з ваг. Стиль і формат стабільно відтворює fine-tuning на схвалених прикладах, і він скорочує prompt, повертаючи latency в бюджет. Eval-набір перевіряє, що 95% досягнуто без регресії за точністю. Кеш не допомагає, бо питання клієнтів унікальні, а fine-tuning на політиках застаріє за тиждень.
why.en: Facts from changing policies should arrive through retrieval, not from the weights. Fine-tuning on approved examples reproduces style and format reliably and shortens the prompt, bringing latency back into budget. An eval set verifies that 95% is reached without an accuracy regression. A cache does not help because customer questions are unique, and fine-tuning on policies goes stale within a week.

#### 2

uk: Вимоги: дані лишаються в ЄС, доступність 99.9%. Обрана модель доступна лише в одному регіоні ЄС з обмеженою квотою. Яке архітектурне рішення найкраще?
en: Requirements: data stay in the EU, 99.9% availability. The chosen model is available in only one EU region with a limited quota. What is the best architectural response?

- [ ] uk: Відправляти надлишковий трафік у регіон США, бо провайдер шифрує трафік
  en: Send overflow to a US region, since the provider encrypts all traffic
- [x] uk: Другий регіон ЄС або fallback-модель із перевіреним failover
  en: A second EU region or fallback model with tested failover
- [ ] uk: Покластися лише на SLA провайдера, бо один регіон уже дає 99.9%
  en: Rely on the provider SLA alone, as one region already gives 99.9%
- [ ] uk: Розгорнути ту саму пропрієтарну модель у дата-центрі замовника
  en: Self-host the same proprietary model in the customer's data centre

why.uk: Шифрування не змінює того, що дані обробляються поза ЄС. Один регіон з квотою — single point of failure, тож потрібен резерв у межах ЄС (інший регіон чи модель) з перевіреним failover і явно задокументованим компромісом щодо якості fallback-моделі.
why.en: Encryption does not change the fact that data are processed outside the EU. One region with a quota is a single point of failure, so you need a reserve inside the EU (another region or model) with tested failover and an explicitly documented trade-off on the fallback model's quality.

#### 3

uk: Замовник схиляється до керованого agent-сервісу одного хмарного провайдера заради швидкості, а CIO боїться lock-in. Який дизайн найзбалансованіший?
en: The customer leans towards one cloud's managed agent service for speed, while the CIO fears lock-in. Which design is the most balanced?

- [x] uk: Керований сервіс за власними інтерфейсами, активи переносні
  en: The managed service behind your own interfaces, assets portable
- [ ] uk: Відмовитися від керованих сервісів і будувати все самостійно
  en: Avoid managed services and build every component in-house
- [ ] uk: Обрати керований сервіс і прийняти повний lock-in заради швидкості
  en: Take the managed service and accept full lock-in for speed
- [ ] uk: Від першого дня запускати рішення одночасно на трьох хмарах
  en: Run the solution on three clouds at once from day one

why.uk: Керований сервіс прискорює старт, а тонкий шар власних інтерфейсів і переносні активи (prompts, eval sets, дані, ADR) знижують вартість міграції. Повна самостійна розробка чи multi-cloud з першого дня коштують дорожче за ризик, який вони знімають.
why.en: A managed service speeds up the start, while a thin layer of your own interfaces and portable assets (prompts, eval sets, data, ADRs) lowers the cost of migrating. A full in-house build or multi-cloud from day one costs more than the risk they remove.

#### 4

uk: Агентний дизайн робить 4 послідовні кроки «LLM + tool», і p95 становить 9 с при NFR у 3 с. Що найімовірніше закриє розрив?
en: An agent design makes 4 sequential "LLM + tool" steps and p95 is 9 s against an NFR of 3 s. What is most likely to close the gap?

- [ ] uk: Підняти `temperature`, щоб модель швидше доходила до відповіді
  en: Raise `temperature` so the model reaches an answer sooner
- [ ] uk: Перейти на найбільшу модель, щоб вона робила менше кроків
  en: Switch to the largest model so it takes fewer steps
- [x] uk: Фіксований workflow з паралельними викликами і малою моделлю для routing
  en: A fixed workflow with parallel calls and a small routing model
- [ ] uk: Попросити замовника прибрати NFR, бо агенти за своєю природою повільні
  en: Ask the customer to drop the NFR, since agents are slow by nature

why.uk: Latency агента — сума послідовних round trips. Якщо кроки відомі наперед, workflow дозволяє виконувати незалежні виклики паралельно і використовувати малу модель там, де велика не потрібна. Більша модель повільніша на кожному кроці, а `temperature` на швидкість не впливає.
why.en: An agent's latency is the sum of sequential round trips. If the steps are known in advance, a workflow lets independent calls run in parallel and uses a small model where a large one is not needed. A larger model is slower per step, and `temperature` does not affect speed.

#### 5

uk: Асистент для страхових випадків вміє ініціювати виплати. Замовник хоче повної автономії для всіх випадків, щоб скоротити штат. Яка архітектура найзбалансованіша?
en: An insurance claims assistant can initiate payouts. The customer wants full autonomy for every claim to reduce headcount. Which architecture is the most balanced?

- [ ] uk: Повна автономія агента, бо людська перевірка повністю знищує економію
  en: Full agent autonomy, since any human review destroys the savings
- [x] uk: Рівні автономії за ризиком: дрібні — автоматично, решта — людині
  en: Autonomy tiers by risk: small claims automatic, the rest to a person
- [ ] uk: Агент лише радить, а люди повторно вводять кожну виплату
  en: The agent only advises, and people re-enter every payout by hand
- [ ] uk: Повна автономія, але з проханням у prompt не платити зайвого
  en: Full autonomy, with the prompt asking it not to overpay

why.uk: Ризик дій нерівномірний: дрібні типові виплати з детермінованою перевіркою правил можна автоматизувати, а великі й нетипові йдуть у чергу людини. Межу автономії розширюють поступово за даними про якість; prompt не є механізмом контролю, а повністю ручний режим втрачає цінність.
why.en: The risk of actions is uneven: small, typical payouts with a deterministic rules check can be automated, while large and unusual ones go to a human queue. The autonomy boundary is widened step by step based on quality data; a prompt is not a control mechanism, and a fully manual mode loses the value.

#### 6

uk: SaaS-продукт має 200 клієнтів-компаній, і кожен хоче відповіді «у своєму стилі». Команда пропонує окремий fine-tuned model на кожного клієнта. Що не так і що краще?
en: A SaaS product has 200 business customers, and each wants replies "in its own style". The team proposes a separate fine-tuned model per customer. What is wrong, and what is better?

- [ ] uk: Нічого: окрема модель на кожного клієнта — найкраща ізоляція і якість
  en: Nothing: a model per customer gives the best isolation and quality
- [ ] uk: Одна спільна модель, fine-tuned на даних усіх 200 клієнтів одночасно
  en: One shared model fine-tuned on the data of all 200 customers at once
- [ ] uk: Відмовитися від персоналізації, бо вона несумісна з multi-tenancy
  en: Drop personalisation, as it is incompatible with multi-tenancy
- [x] uk: Конфіг і приклади на клієнта, fine-tuning лише там, де evals доведуть
  en: Per-customer config and examples, fine-tune only where evals prove it

why.uk: 200 моделей — це 200 пайплайнів навчання, evals і міграцій при кожній зміні базової моделі. Стиль зазвичай задають інструкції та приклади з конфігу клієнта; спільний fine-tuning на даних усіх клієнтів ризикує перенести стиль чи факти одного клієнта у відповіді іншому.
why.en: 200 models mean 200 training pipelines, eval runs and migrations on every base model change. Style is usually set by instructions and examples from the customer's config; a shared fine-tune on all customers' data risks carrying one customer's style or facts into another's replies.

#### 7

uk: Одна платформа обслуговує підказки операторам під час дзвінків у реальному часі та нічне підсумовування дзвінків. Провайдер моделі недоступний 2 години. Яка поведінка правильна?
en: One platform serves real-time suggestions to agents during calls and nightly call summarisation. The model provider is down for 2 hours. What is the right behaviour?

- [x] uk: Підказки — на fallback або вимкнути; нічні задачі — в чергу
  en: Suggestions fall back or switch off; nightly jobs wait in a queue
- [ ] uk: Для обох — однакові агресивні retries, доки провайдер не відновиться
  en: The same aggressive retries for both until the provider is back up
- [ ] uk: Для обох — негайно перемкнутися на іншу модель будь-якої якості
  en: For both, switch at once to another model of whatever quality
- [ ] uk: Зупинити всю платформу, доки провайдер не повернеться
  en: Stop the whole platform until the provider is back

why.uk: Шлях деградації залежить від того, чи чекає користувач: синхронна функція має швидко перейти на резерв або чесно вимкнутися, не блокуючи дзвінок, а асинхронну роботу дешевше відкласти, ніж платити за гіршу модель. Агресивні retries лише додають навантаження на провайдера, що й так впав.
why.en: The degradation path depends on whether a user is waiting: a synchronous feature must quickly fall back or switch off honestly without blocking the call, while asynchronous work is cheaper to postpone than to run on a weaker model. Aggressive retries only add load on a provider that is already down.

#### 8

uk: За договором дані не можуть залишати інфраструктуру замовника. На eval-наборі self-hosted open-weight модель дає 85%, а frontier API — 93% при цілі 90%. Що запропонувати?
en: By contract, data cannot leave the customer's infrastructure. On the eval set a self-hosted open-weight model scores 85%, while a frontier API scores 93% against a 90% target. What should you propose?

- [ ] uk: Frontier API, бо провайдер підписує DPA і шифрує весь трафік
  en: The frontier API, since the provider signs a DPA and encrypts traffic
- [ ] uk: Відкласти проєкт, доки open-weight моделі не наздоженуть frontier
  en: Postpone the project until open-weight models catch up with frontier
- [ ] uk: Frontier API, але знеособлювати лише імена клієнтів у prompt
  en: The frontier API, but de-identify only customer names in the prompt
- [x] uk: Self-hosted модель: вужча задача, fine-tuning, людина на сумнівних
  en: Self-host: narrow the task, fine-tune, a person on doubtful cases

why.uk: Договірне обмеження не обходять ні DPA, ні частковою анонімізацією. Розрив закривають на боці дизайну: декомпозиція задачі, fine-tuning на даних замовника, черга людської перевірки; компроміс фіксують в ADR і погоджують критерії, якщо 90% не досягти.
why.en: A contractual limit is not bypassed by a DPA or partial de-identification. The gap is closed by design: task decomposition, fine-tuning on the customer's data, a human review queue; the trade-off goes into an ADR, and the criteria are renegotiated if 90% is out of reach.

#### 9

uk: Наприкінці місяця обсяг документів зростає втричі, черга людської перевірки переповнюється, і SLA у 4 години порушується. Хтось пропонує автоматично схвалювати документи, що чекають довше за 3 години. Що правильно?
en: At month end document volume triples, the human review queue overflows, and the 4-hour SLA is breached. Someone proposes auto-approving documents that wait longer than 3 hours. What is right?

- [ ] uk: Прийняти пропозицію: SLA важливіший за окремі помилки
  en: Accept it: the SLA matters more than individual errors
- [ ] uk: Знизити поріг впевненості, щоб у чергу потрапляло менше документів
  en: Lower the confidence threshold so fewer documents enter the queue
- [x] uk: Пріоритет за ризиком і строком, запас рецензентів на піки
  en: Prioritise by risk and deadline, plan reviewer headroom for peaks
- [ ] uk: Повністю вимкнути AI на піки і обробляти все вручну
  en: Switch AI off entirely at peaks and handle every document by hand

why.uk: Черга перевірки існує саме для ризикових випадків, тож автосхвалення за таймаутом мовчки скасовує контроль. Ємність рецензентів планують під піки, а не під середнє, і черга сортується за ризиком та строком; ризикові документи краще затримати, ніж пропустити.
why.en: The review queue exists precisely for risky cases, so auto-approving on timeout silently removes the control. Reviewer capacity is planned for peaks, not the average, and the queue is sorted by risk and deadline; risky documents are better delayed than passed through.

#### 10

uk: Маршрутизація звернень: 5 млн на місяць, 12 стабільних категорій, 300 тис. розмічених прикладів, бюджет latency 50 мс для типових звернень. Зрідка трапляються нетипові звернення, яких немає в категоріях. Яка архітектура найкраща?
en: Ticket routing: 5M tickets a month, 12 stable categories, 300k labelled examples, a 50 ms latency budget for typical tickets. Occasionally there are unusual tickets that fit no category. Which architecture is best?

- [ ] uk: Frontier LLM на кожне звернення, бо вона розуміє будь-який текст
  en: A frontier LLM for every ticket, since it understands any kind of text
- [x] uk: Навчений класифікатор, а LLM лише для невпевнених випадків
  en: A trained classifier, with an LLM only for low-confidence cases
- [ ] uk: Агент, який для кожного звернення шукає схожі в історії
  en: An agent that searches history for similar tickets for each one
- [ ] uk: RAG над описами категорій із великою моделлю на кожен запит
  en: RAG over category descriptions with a large model on every request

why.uk: Великий обсяг розмічених даних, стабільні класи й жорсткий бюджет latency — сильний аргумент за навчений класифікатор (класичний або невелика fine-tuned модель): дешево, швидко і передбачувано. LLM доречна для нечисленних невпевнених чи нетипових випадків, де її вартість і latency виправдані.
why.en: Plenty of labelled data, stable classes and a tight latency budget strongly favour a trained classifier (classic or a small fine-tuned model): cheap, fast and predictable. An LLM fits the few low-confidence or unusual cases where its cost and latency are justified.

## Skill: enterprise-integration

uk: Інтеграція з корпоративними системами
en: Enterprise integration
requires: backend-api, llm-data-privacy

### Description

uk: Вхід через IdP замовника за OIDC (authorization code з PKCE, ID token versus access token, перевірка `iss`, `aud`, `exp` і підпису через JWKS) та виклики downstream API від імені користувача (on-behalf-of, token exchange за RFC 8693) замість service account із широкими правами. Конектори до корпоративних систем (SharePoint через Microsoft Graph, Confluence, Salesforce, ServiceNow): delta sync, throttling, синхронізація ACL і груп (SCIM, вкладені групи) для permissions-aware retrieval і швидке відкликання доступу. Приватне підключення до моделей (AWS PrivateLink, Azure Private Endpoint, VPC Service Controls), доступ без ключів через managed identities і розгортання у VPC замовника або on-prem.
en: Sign-in through the customer's IdP with OIDC (authorization code with PKCE, ID token versus access token, validating `iss`, `aud`, `exp` and the signature via JWKS) and calling downstream APIs on the user's behalf (on-behalf-of, RFC 8693 token exchange) instead of through a service account with broad rights. Connectors to enterprise systems (SharePoint through Microsoft Graph, Confluence, Salesforce, ServiceNow): delta sync, throttling, syncing ACLs and groups (SCIM, nested groups) for permissions-aware retrieval, and revoking access quickly. Private connectivity to models (AWS PrivateLink, Azure Private Endpoint, VPC Service Controls), keyless access through managed identities, and deployment into the customer's VPC or on-prem.

### Sources

- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html)
- [RFC 8693: OAuth 2.0 Token Exchange](https://www.rfc-editor.org/rfc/rfc8693)
- [Microsoft identity platform: On-behalf-of flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow)
- [RFC 7644: SCIM Protocol](https://www.rfc-editor.org/rfc/rfc7644)
- [Azure AI Search: Document-level access control](https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview)
- [Amazon Bedrock: Interface VPC endpoints (AWS PrivateLink)](https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.html)

### Tasks

- uk: Додати вхід через OIDC у FastAPI-сервіс з безкоштовним IdP (Microsoft Entra ID, Okta developer або Keycloak у Docker): authorization code з PKCE, перевірка `iss`, `aud`, `exp` і підпису через JWKS, тести, що відхиляють токен із чужим `aud` і прострочений токен.
  en: Add OIDC sign-in to a FastAPI service with a free IdP (Microsoft Entra ID, Okta developer or Keycloak in Docker): authorization code with PKCE, validation of `iss`, `aud`, `exp` and the signature via JWKS, and tests that reject a token with a foreign `aud` and an expired one.
- uk: У Keycloak створити двох користувачів з різними ролями і другий клієнт як downstream API (окремий FastAPI-сервіс, що фільтрує документи за ролями з токена); backend обмінює токен користувача через RFC 8693 token exchange, і тест перевіряє, що alice отримує 2 документи, bob — 1, а `sub` у downstream-токені — це сам користувач.
  en: In Keycloak create two users with different roles and a second client as a downstream API (a separate FastAPI service that filters documents by token roles). The backend exchanges the user's token via RFC 8693 token exchange, and a test checks that alice gets 2 documents, bob gets 1, and the downstream token's `sub` is the user.
- uk: Написати конектор для Google Drive (Changes API з `startPageToken`, безкоштовний акаунт) або Confluence Cloud Free, що синхронізує документи та їхні дозволи в PostgreSQL, зберігає токен змін і має два тести: замоканий 429 з `Retry-After: 2` змушує чекати ≥ 2 с, а після перезапуску синхронізуються лише нові зміни.
  en: Write a connector for Google Drive (Changes API with `startPageToken`, free account) or Confluence Cloud Free that syncs documents and their permissions into PostgreSQL and stores the change token, with two tests: a mocked 429 with `Retry-After: 2` makes it wait ≥ 2 s, and after a restart only new changes are synced.
- uk: Звести дозволи до ідентифікаторів principals: розгорнути вкладені групи у відображення «користувач → групи», зберігати дозволених principals з кожним чанком і написати тест, де видалення користувача з групи прибирає його доступ до документів після наступної синхронізації.
  en: Resolve permissions to principal ids: expand nested groups into a user-to-groups mapping, store the allowed principals with each chunk, and write a test where removing a user from a group removes their access to the documents after the next sync.
- uk: Виміряти вікно застарілих дозволів: відкликати доступ у джерелі й зафіксувати, через скільки retrieval перестане повертати документ; потім додати перевірку top-k результатів через API джерела і порівняти, скільки це додає до latency.
  en: Measure the stale-permission window: revoke access in the source and record how long it takes until retrieval stops returning the document; then add a check of the top-k results against the source API and compare how much latency it adds.
- uk: (Потрібен платний акаунт AWS або Azure, ~1–2 USD; видалити ресурси після завершення.) Створити interface VPC endpoint для Amazon Bedrock з IAM role на EC2 (або Private Endpoint для Azure OpenAI з managed identity і вимкненим публічним доступом) і зберегти два виводи: виклик моделі з VM у мережі успішний, а той самий виклик з ноутбука — timeout або 403.
  en: (Needs a paid AWS or Azure account, ~1–2 USD; delete the resources afterwards.) Create an interface VPC endpoint for Amazon Bedrock with an IAM role on EC2 (or a Private Endpoint for Azure OpenAI with managed identity and public access disabled) and save two outputs: a model call from a VM inside the network succeeds, and the same call from your laptop times out or returns 403.

### Project

uk: Корпоративний асистент по знаннях, інтегрований в середовище, схоже на середовище замовника (Keycloak у Docker як IdP, Google Drive або Confluence Cloud Free як джерело, як у Tasks 1–3): (1) користувачі входять через OIDC (authorization code з PKCE, токени перевіряються через JWKS), і кожен виклик downstream API виконується з делегованою identity користувача через RFC 8693 token exchange, а не через спільний service account; (2) конектор інкрементно синхронізує документи й ACL (change token, `Retry-After` на 429, розгортання вкладених груп), а тест доводить, що користувач ніколи не отримує чанки з документів, які не може відкрити в джерелі; (3) доступ, відкликаний у джерелі, зникає з відповідей у межах цільового вікна, заданого в README (наприклад, один інтервал синхронізації), а виміри записано в таблицю `change | revoked at | gone at | window s`; (4) модель доступна лише через приватну мережу (Bedrock interface VPC endpoint з IAM role або Azure Private Endpoint з managed identity) з автентифікацією без ключів, а README містить мережеву діаграму і security-чекліст для IT-команди замовника. (Платний API, ~$1; платний акаунт AWS або Azure, ~$1–2, видаліть ресурси після завершення.)
en: An enterprise knowledge assistant integrated into a customer-like environment (Keycloak in Docker as the IdP, and Google Drive or Confluence Cloud Free as the source, as in Tasks 1–3): (1) users sign in through OIDC (authorization code with PKCE, tokens validated via JWKS) and every downstream API call runs with the user's delegated identity through RFC 8693 token exchange, not through a shared service account; (2) a connector syncs documents and ACLs incrementally (a change token, `Retry-After` on 429, nested groups expanded), and a test proves that a user never gets chunks from documents they cannot open in the source; (3) access revoked in the source disappears from answers within a target window stated in the README (for example, one sync interval), with the measurements recorded in a table `change | revoked at | gone at | window s`; (4) the model is reachable only over private networking (a Bedrock interface VPC endpoint with an IAM role, or an Azure Private Endpoint with managed identity) with keyless auth, and the README has a network diagram and a security checklist for the customer's IT team. (Paid API, ~$1; paid AWS or Azure account, ~$1–2, delete the resources afterwards.)

### Quiz: basic

#### 1

uk: Для чого в OIDC потрібен ID token?
en: What is the ID token for in OIDC?

- [x] uk: Повідомити клієнту, хто користувач і як він автентифікувався
  en: To tell the client who the user is and how they authenticated
- [ ] uk: Викликати backend і downstream API від імені користувача
  en: To call the backend and downstream APIs on behalf of the user
- [ ] uk: Оновлювати сесію без повторного входу користувача
  en: To renew the session without the user signing in again
- [ ] uk: Шифрувати трафік між клієнтом та IdP
  en: To encrypt traffic between the client and the IdP

why.uk: ID token — це JWT з claims про автентифікацію, призначений клієнту. Для доступу до API використовують access token, для оновлення — refresh token, а шифрування трафіку забезпечує TLS.
why.en: The ID token is a JWT with claims about the authentication, meant for the client. APIs are called with an access token, sessions are renewed with a refresh token, and traffic encryption comes from TLS.

#### 2

uk: Яка перевірка JWT access token не дає прийняти токен, який той самий IdP видав для іншого застосунку?
en: Which JWT access token check prevents accepting a token that the same IdP issued for another application?

- [ ] `iss`
- [ ] `exp`
- [x] `aud`
- [ ] `kid`

why.uk: `aud` (audience) вказує, для якого API призначено токен. `iss` у цьому випадку збігається, `exp` перевіряє лише строк дії, а `kid` лише підказує, яким ключем перевіряти підпис.
why.en: `aud` (audience) names the API the token is meant for. In this case `iss` matches, `exp` only checks validity time, and `kid` only tells you which key to verify the signature with.

#### 3

uk: Асистент відповідає на всі запити через один service account, який може читати весь SharePoint, без фільтра за користувачем. Який головний ризик?
en: An assistant answers every query through one service account that can read all of SharePoint, with no per-user filter. What is the main risk?

- [ ] uk: Service accounts не можуть викликати Microsoft Graph
  en: Service accounts cannot call Microsoft Graph
- [ ] uk: Service accounts працюють помітно повільніше, ніж делеговані токени користувачів
  en: Service accounts are noticeably slower than delegated user tokens
- [ ] uk: Це ламає інкрементну синхронізацію через delta query у Microsoft Graph
  en: It breaks incremental sync through Microsoft Graph delta queries
- [x] uk: Асистент може розкрити документи, до яких користувач не має доступу
  en: The assistant may reveal documents the user has no access to

why.uk: Це класичний confused deputy: система з широкими правами діє від імені користувача з вузькими правами. Потрібен або фільтр за ACL користувача в retrieval, або виклики з делегованим токеном користувача.
why.en: This is a classic confused deputy: a system with broad rights acts on behalf of a user with narrow ones. You need either a filter by the user's ACL in retrieval or calls with the user's delegated token.

#### 4

uk: Для чого використовують SCIM?
en: What is SCIM used for?

- [ ] uk: Single sign-on через SAML assertions між IdP і застосунками
  en: Single sign-on through SAML assertions between IdP and apps
- [x] uk: Provisioning користувачів і груп з IdP у застосунки
  en: Provisioning users and groups from the IdP into apps
- [ ] uk: Шифрування документів at rest у корпоративних конекторах
  en: Encrypting documents at rest inside enterprise connectors
- [ ] uk: Rate limiting викликів з конекторів до корпоративних API
  en: Rate limiting calls from connectors to enterprise APIs

why.uk: SCIM — стандартний REST-протокол для створення, оновлення і видалення користувачів і груп. Завдяки йому звільнений співробітник автоматично втрачає доступ і в AI-застосунку, а не лише в IdP.
why.en: SCIM is a standard REST protocol for creating, updating and deleting users and groups. Thanks to it, an employee who leaves automatically loses access in the AI app too, not only in the IdP.

#### 5

uk: Що дає підключення до Azure OpenAI через Private Endpoint або до Amazon Bedrock через PrivateLink?
en: What does connecting to Azure OpenAI through a Private Endpoint or to Amazon Bedrock through PrivateLink give you?

- [ ] uk: Дані автоматично виключаються з навчання моделей
  en: Data are automatically excluded from model training
- [ ] uk: Модель працює на виділених GPU у вашому акаунті
  en: The model runs on dedicated GPUs in your account
- [x] uk: Сервіс доступний за приватною IP-адресою у вашій VNet чи VPC
  en: The service is reachable at a private IP in your VNet or VPC
- [ ] uk: Prompts шифруються end-to-end, і провайдер їх не бачить
  en: Prompts are encrypted end to end so the provider cannot see them

why.uk: Private endpoint — мережевий механізм: трафік іде приватною мережею провайдера, без виходу в інтернет, і публічний доступ можна вимкнути. Політики використання даних, виділена ємність і обробка prompts — окремі питання.
why.en: A private endpoint is a network mechanism: traffic goes over the provider's private network without reaching the internet, and public access can be disabled. Data use policies, dedicated capacity and how prompts are processed are separate questions.

#### 6

uk: Яка головна перевага delta query в Microsoft Graph для конектора?
en: What is the main benefit of a Microsoft Graph delta query for a connector?

- [ ] uk: Повертає документи, відсортовані за релевантністю до пошукового запиту
  en: It returns documents ranked by their relevance to a search query
- [ ] uk: Блокує документи на час синхронізації, щоб уникнути конфліктів редагування
  en: It locks documents during sync to avoid concurrent edit conflicts
- [ ] uk: Стискає вміст файлів, щоб зменшити обсяг передачі мережею
  en: It compresses file content to reduce the transfer size over the network
- [x] uk: Повертає лише зміни від останнього збереженого стану
  en: It returns only the changes since the last saved state

why.uk: Delta query повертає token стану; наступний запит із ним віддає лише створені, змінені та видалені елементи. Це робить синхронізацію інкрементною і дозволяє продовжити з місця зупинки.
why.en: A delta query returns a state token; the next request with it returns only items created, changed or deleted since then. This makes sync incremental and lets it resume where it stopped.

#### 7

uk: IdP замовника підтримує і SAML 2.0, і OIDC. Чим вони відрізняються для SSO у вебзастосунку?
en: The customer's IdP supports both SAML 2.0 and OIDC. How do they differ for SSO in a web app?

- [ ] uk: SAML підходить лише для мобільних застосунків, а OIDC лише для вебу
  en: SAML suits only mobile apps, and OIDC only web apps
- [x] uk: SAML передає підписані XML assertions, OIDC — JWT поверх OAuth 2.0
  en: SAML uses signed XML assertions, OIDC uses JWTs over OAuth 2.0
- [ ] uk: OIDC не підтримує single sign-on між кількома застосунками
  en: OIDC does not support single sign-on across several applications
- [ ] uk: SAML шифрує весь трафік, тому TLS для нього не потрібен
  en: SAML encrypts all traffic, so it does not need TLS at all

why.uk: Обидва протоколи дають SSO, але SAML 2.0 обмінюється XML assertions через браузер, а OIDC — це шар ідентичності над OAuth 2.0 з ID token у форматі JWT. OIDC зручніший для API та SPA, тому в нових інтеграціях його обирають частіше.
why.en: Both give SSO, but SAML 2.0 exchanges XML assertions through the browser, while OIDC is an identity layer over OAuth 2.0 with a JWT ID token. OIDC fits APIs and SPAs better, so new integrations choose it more often.

#### 8

uk: Від чого захищає PKCE у потоці authorization code?
en: What does PKCE protect against in the authorization code flow?

- [ ] uk: Від підробки підпису ID token чужим ключем
  en: Against forging the ID token signature with a foreign key
- [ ] uk: Від використання прострочених access tokens
  en: Against the use of expired access tokens
- [ ] uk: Від перебору паролів на сторінці входу IdP
  en: Against password guessing on the IdP sign-in page
- [x] uk: Від обміну перехопленого коду на токени
  en: Against exchanging an intercepted code for tokens

why.uk: Клієнт надсилає хеш випадкового `code_verifier` разом із запитом авторизації, а при обміні коду на токени показує сам verifier. Хто перехопив лише код, без verifier токенів не отримає; підпис, строк дії та паролі перевіряють інші механізми.
why.en: The client sends a hash of a random `code_verifier` with the authorization request and presents the verifier itself when exchanging the code. Whoever intercepts only the code cannot get tokens without it; signatures, expiry and passwords are handled by other mechanisms.

#### 9

uk: ServiceNow надсилає webhook на ваш сервіс щоразу, коли змінюється інцидент. Як правильно побудувати приймач?
en: ServiceNow sends a webhook to your service whenever an incident changes. How should the receiver be built?

- [x] uk: Автентифікувати відправника, швидко дати 2xx, у черзі дедуплікувати за id
  en: Authenticate the sender, reply 2xx fast, queue and dedupe the event by id
- [ ] uk: Обробити подію повністю, з LLM-викликами, до відповіді, щоб не втратити її
  en: Process the event fully, LLM calls included, before replying so it is not lost
- [ ] uk: Приймати лише запити з IP замовника, тоді автентифікація й дедуплікація не потрібні
  en: Accept only requests from customer IPs; then auth and dedupe are not needed
- [ ] uk: Відповідати 500 на кожну подію, щоб відправник повторив її і вона точно дійшла
  en: Reply 500 to every event so the sender retries it and it surely arrives

why.uk: Відправник чекає відповіді з тайм-аутом і, якщо налаштовано повтори, надсилає подію ще раз, тож довга обробка до відповіді спричиняє дублікати. Автентифікація (Basic, OAuth 2.0 чи mutual TLS, залежно від налаштування outbound REST у ServiceNow) підтверджує відправника, а черга з дедуплікацією за id події робить обробку надійною.
why.en: The sender waits for the reply with a timeout and, if retries are configured, sends the event again, so long processing before the reply causes duplicates. Authentication (Basic, OAuth 2.0 or mutual TLS, depending on the ServiceNow outbound REST setup) proves the sender, and a queue with dedupe by event id makes processing reliable.

#### 10

uk: Агент створює контакт у Salesforce, виклик падає з тайм-аутом, а повтор створює дублікат. Як зробити запис ідемпотентним?
en: An agent creates a contact in Salesforce, the call times out, and the retry creates a duplicate. How do you make the write idempotent?

- [ ] uk: Вимкнути повтори, а помилки показувати користувачу
  en: Turn off retries and show the errors to the user
- [ ] uk: Перед кожним повтором чекати вдвічі довше, ніж до цього
  en: Before each retry, wait twice as long as the time before
- [x] uk: Робити upsert за External ID, що походить із запиту
  en: Do an upsert by an External ID derived from the request
- [ ] uk: Попросити модель у prompt не викликати tool повторно
  en: Ask the model in the prompt not to call the tool again

why.uk: Upsert за стабільним зовнішнім ідентифікатором робить повтор безпечним: другий виклик оновить той самий запис, а не створить новий. Backoff лише розводить повтори в часі, а вимкнення повторів втрачає записи при тимчасових збоях.
why.en: An upsert by a stable external id makes a retry safe: the second call updates the same record instead of creating a new one. Backoff only spreads retries over time, and turning retries off loses writes on transient failures.

#### 11

uk: Система обліку страхових справ 2000-х років не має API, але вендор дає щоночі CSV-експорт. Асистенту досить знати статус справ на вчора. Яка перша інтеграція доречна?
en: A claims system from the 2000s has no API, but the vendor provides a nightly CSV export. The assistant only needs case status as of yesterday. Which first integration makes sense?

- [ ] uk: RPA-бот, що на кожен запит клікає в інтерфейсі системи
  en: An RPA bot that clicks through the system's UI on every query
- [ ] uk: Прямі SQL-запити до production-бази системи без погодження
  en: Direct SQL queries to the system's production database, unapproved
- [ ] uk: Відкласти проєкт, доки вендор не випустить повноцінне API
  en: Postpone the project until the vendor ships a proper API
- [x] uk: Щонічний імпорт CSV-експорту з перевіркою схеми та повноти
  en: A nightly CSV export import with schema and completeness checks

why.uk: Вимога свіжості «на вчора» повністю покривається пакетним експортом, який вендор підтримує офіційно. RPA крихкий і повільний, а прямий доступ до чужої бази без погодження ламає підтримку та безпеку.
why.en: The "as of yesterday" freshness requirement is fully met by a batch export the vendor officially supports. RPA is brittle and slow, and unapproved direct access to someone else's database breaks support and security.

#### 12

uk: Що має містити запис audit log корпоративного асистента для кожної дії над корпоративними даними?
en: What should an audit log entry of an enterprise assistant contain for each action on enterprise data?

- [ ] uk: Лише повний текст prompt і відповіді моделі без інших полів
  en: Only the full prompt and model reply text, with no other fields
- [x] uk: Хто ініціював, що за дія, над якими ресурсами, коли і результат
  en: Who initiated it, which action, on which resources, when, and the result
- [ ] uk: Лише помилки, бо успішні дії не потрібні для розслідувань інцидентів
  en: Only errors, because successful actions are not needed for investigations
- [ ] uk: Лише сумарну кількість токенів і вартість за кожну добу
  en: Only the total token count and cost for each day

why.uk: Audit log відповідає на питання «хто що зробив і з яким результатом», тож без ідентичності, дії, ресурсу й часу розслідування неможливе. Повні тексти з PII роблять лог ще одним чутливим сховищем, а лише помилки чи токени не дають атрибуції.
why.en: An audit log answers "who did what, with what result", so without identity, action, resource and time an investigation is impossible. Full texts with PII turn the log into another sensitive store, and errors or tokens alone give no attribution.

#### 13

uk: Конектор щохвилини опитує Salesforce окремо для кожного з 500 користувачів, і адміністратор Salesforce скаржиться. Чому?
en: A connector polls Salesforce every minute separately for each of 500 users, and the Salesforce admin complains. Why?

- [ ] uk: Salesforce блокує будь-які інтеграції, що використовують OAuth
  en: Salesforce blocks any integrations that use OAuth
- [ ] uk: Часте опитування остаточно видаляє записи з кошика Salesforce
  en: Frequent polling permanently deletes records from the Salesforce recycle bin
- [x] uk: Ліміт API-запитів спільний для всієї org та інших інтеграцій
  en: The org's API request limit is shared with all other integrations
- [ ] uk: Кожен API-запит рахується як окрема ліцензія користувача
  en: Each API request is counted as a separate user licence

why.uk: Salesforce рахує API-запити за організацію в цілому, тож один «балакучий» конектор може вичерпати ліміт для ERP, маркетингу та інших інтеграцій. Краще одна синхронізація змін для всієї org або події замість опитування.
why.en: Salesforce counts API requests per organisation as a whole, so one chatty connector can exhaust the limit for ERP, marketing and other integrations. One change sync for the whole org, or events instead of polling, is better.

#### 14

uk: Сервіс в Azure викликає Azure OpenAI з API key у змінній середовища. Що дає перехід на managed identity?
en: A service in Azure calls Azure OpenAI with an API key in an environment variable. What does switching to a managed identity give?

- [ ] uk: Нижчу latency, бо токени перевіряються локально на сервері
  en: Lower latency, because tokens are checked locally
- [ ] uk: Знижку на токени для викликів через Entra ID
  en: A token discount for calls made through Entra ID
- [ ] uk: Обхід content filters для довірених сервісів
  en: A bypass of content filters for trusted services
- [x] uk: Немає довгоживучого секрету, який треба ротувати
  en: No long-lived secret that has to be rotated

why.uk: З managed identity платформа сама видає сервісу короткоживучі токени Entra ID, тож ключ не може витекти з конфігурації чи репозиторію. Доступ задають через RBAC-ролі, а вартість і фільтри від цього не змінюються.
why.en: With a managed identity the platform itself issues short-lived Entra ID tokens to the service, so no key can leak from config or a repo. Access is granted through RBAC roles, and price and filters do not change.

#### 15

uk: Документ у SharePoint відкрито для групи B, а користувач входить у групу A, яка є членом групи B. Конектор зберігає лише пряме членство в групах. Що буде?
en: A SharePoint document is shared with group B, and a user is in group A, which is a member of group B. The connector stores only direct group membership. What happens?

- [x] uk: Retrieval сховає документ, який користувач може відкрити
  en: Retrieval hides a document the user can open in the source
- [ ] uk: Користувач побачить усі документи групи A і групи B разом
  en: The user sees all documents of both group A and group B together
- [ ] uk: Microsoft Graph поверне помилку при синхронізації таких груп
  en: Microsoft Graph returns an error when syncing such groups
- [ ] uk: Нічого: Graph завжди повертає членство в групах уже розгорнутим
  en: Nothing: Graph always returns group membership already flattened

why.uk: Без розгортання транзитивного членства фільтр не бачить звʼязку користувач → A → B, тож це хибна відмова, а не витік. Конектор має будувати повне відображення «користувач → усі групи» (наприклад, через `transitiveMemberOf` у Graph, бо `members` повертає лише прямих членів) і оновлювати його при змінах.
why.en: Without expanding transitive membership the filter misses the user → A → B link, so it is a false deny rather than a leak. The connector must build a full user-to-all-groups mapping (for example, via `transitiveMemberOf` in Graph, since `members` returns only direct members) and update it on changes.

### Quiz: advanced

#### 1

uk: Юридичні документи: відкликаний доступ має діяти за кілька хвилин, а синхронізація ACL іде щогодини. Який дизайн найкращий?
en: Legal documents: revoked access must take effect within minutes, while ACL sync runs hourly. Which design is best?

- [ ] uk: Покладатися на щогодинну синхронізацію, година експозиції прийнятна
  en: Rely on the hourly sync, since an hour of exposure is acceptable
- [ ] uk: На кожен запит перевіряти в джерелі права на кожен документ корпусу
  en: Check rights in the source for every corpus document on each query
- [x] uk: Фільтр за ACL в індексі плюс перевірка top-k у джерелі
  en: An ACL filter in the index plus a source check of the top-k
- [ ] uk: Попросити модель у prompt пропускати документи, яких користувач не має бачити
  en: Ask the model in the prompt to skip documents the user should not see

why.uk: Фільтр в індексі (early binding) швидкий, але відстає на інтервал синхронізації; перевірка лише кандидатів top-k у джерелі (late binding) закриває це вікно за помірну latency. Перевіряти весь корпус на кожен запит нереально, а інструкція моделі — не механізм контролю доступу.
why.en: An index filter (early binding) is fast but lags by the sync interval; checking only the top-k candidates against the source (late binding) closes that window at a moderate latency cost. Checking the whole corpus per query is infeasible, and an instruction to the model is not an access control mechanism.

#### 2

uk: Чому ризиковано фільтрувати retrieval лише за claim `groups` з токена користувача?
en: Why is it risky to filter retrieval only by the `groups` claim from the user's token?

- [x] uk: Токен може не містити всіх груп і застаріває до перевидачі
  en: Tokens may omit groups and go stale until reissued
- [ ] uk: Специфікація OIDC забороняє передавати групи в токенах
  en: The OIDC specification forbids passing groups in tokens
- [ ] uk: Ідентифікатори груп у токені зашифровані й недоступні backend
  en: Group ids in the token are encrypted and unreadable to the backend
- [ ] uk: Claim містить лише групи, створені за останні 30 днів
  en: The claim only lists groups created in the last 30 days

why.uk: IdP обмежують кількість груп у токені (наприклад, Entra ID замість довгого списку повертає overage-ознаку), а зміни членства не потрапляють у вже виданий токен. Надійніше розвʼязувати групи на сервері з синхронізованого каталогу чи через API IdP.
why.en: IdPs cap the number of groups in a token (for example, Entra ID returns an overage indicator instead of a long list), and membership changes do not reach a token already issued. It is more reliable to resolve groups server-side from a synced directory or through the IdP's API.

#### 3

uk: Банк вимагає: жодного трафіку через публічний інтернет, дані обробляються лише в AWS у регіонах ЄС, і потрібна якість frontier-моделі. Що запропонувати?
en: A bank requires no traffic over the public internet, data processed only within AWS in EU regions, and frontier-model quality. What should you propose?

- [ ] uk: Публічний API вендора через TLS 1.3 з NAT у VPC
  en: The vendor's public API over TLS 1.3 via the VPC's NAT
- [ ] uk: Site-to-site VPN до API вендора в регіоні США
  en: A site-to-site VPN to the vendor's API in a US region
- [ ] uk: Відкрита модель на on-prem GPU банку як єдиний варіант
  en: An open model on the bank's on-prem GPUs as the only option
- [x] uk: Amazon Bedrock у регіоні ЄС через interface VPC endpoint
  en: Amazon Bedrock in an EU region through an interface VPC endpoint

why.uk: Керований сервіс у регіоні ЄС через PrivateLink виконує обидві мережеві вимоги і дає доступ до frontier-моделей. NAT і VPN до США порушують вимоги щодо інтернету чи регіону, а on-prem відкрита модель не єдиний сумісний варіант і може не дати потрібної якості. Але дані лишаються в ЄС лише за in-region inference або EU-only cross-region inference profile: глобальний чи міжрегіональний профіль поза ЄС може маршрутизувати запити в інші регіони, тож це треба перевірити, як і умови обробки даних конкретної моделі.
why.en: A managed service in an EU region over PrivateLink meets both network requirements and gives access to frontier models. NAT and a VPN to the US break the internet or region requirement, and an on-prem open model is not the only compliant option and may not reach the needed quality. But the data stay in the EU only with in-region inference or an EU-only cross-region inference profile: a global or non-EU cross-region profile may route requests to other regions, so this must be verified, as must the data processing terms for the specific model.

#### 4

uk: Початкове сканування 2 млн документів через Microsoft Graph постійно отримує 429, а POC треба показати за тиждень. Що робити?
en: The initial crawl of 2M documents through Microsoft Graph keeps getting 429s, and the POC has to be shown in a week. What should you do?

- [ ] uk: Додавати паралельних воркерів, доки throttling не припиниться
  en: Add parallel workers until the throttling stops
- [x] uk: Дотримуватися `Retry-After`, сканувати лише сайти POC, далі — delta
  en: Honour `Retry-After`, crawl only POC sites, then sync deltas
- [ ] uk: Перемикатися на інший service account після кожної 429
  en: Switch to another service account after every 429
- [ ] uk: Забрати резервну копію content database SharePoint напряму із сервера
  en: Pull a SharePoint content database backup directly from the server

why.uk: Більше паралельності лише посилює throttling, а ротація акаунтів для обходу лімітів порушує правила і псує стосунки з IT замовника. Для POC достатньо обмеженого scope, а повне сканування з повагою до `Retry-After` і подальші delta-синхронізації йдуть у план production.
why.en: More parallelism only makes throttling worse, and rotating accounts to dodge limits breaks the rules and damages trust with the customer's IT. A limited scope is enough for a POC, and a full crawl that honours `Retry-After` plus later delta syncs go into the production plan.

#### 5

uk: MCP-сервер дає асистенту tools для внутрішньої Jira. Він отримує access token користувача, виданий для самого MCP-сервера, і пересилає його в Jira API як є. У чому проблема?
en: An MCP server gives the assistant tools for the internal Jira. It receives the user's access token issued for the MCP server itself and forwards it to the Jira API as is. What is the problem?

- [ ] uk: Жодної: токен належить тому самому користувачу, тож і права в Jira збігаються
  en: None: the token belongs to the same user, so the permissions match
- [ ] uk: Краще дати серверу один admin API key Jira, щоб не залежати від IdP
  en: Better give the server one Jira admin API key to avoid depending on the IdP
- [x] uk: Це token passthrough: токен виданий для MCP-сервера, а не для Jira
  en: Token passthrough: the token was issued for the MCP server, not Jira
- [ ] uk: Лише зайва latency, бо Jira перевіряє підпис токена через JWKS
  en: Only extra latency, because Jira validates the token signature via JWKS

why.uk: Специфікація MCP прямо забороняє token passthrough: сервер має приймати лише токени, видані для нього, а до downstream API ходити з окремим токеном від authorization server цього API, наприклад через token exchange з вузькими scopes. Admin key знову перетворює сервер на service account із надмірними правами.
why.en: The MCP specification explicitly forbids token passthrough: the server must accept only tokens issued for it and call downstream APIs with a separate token from that API's authorization server, for example via token exchange with narrow scopes. An admin key turns the server back into an over-privileged service account.

#### 6

uk: Команда замінила щогодинний delta query на Microsoft Graph change notifications, щоб індекс оновлювався швидше. Через місяць частини змінених документів в індексі немає. Яка ймовірна причина і що робити?
en: A team replaced the hourly delta query with Microsoft Graph change notifications to update the index faster. A month later some changed documents are missing from the index. What is the likely cause and fix?

- [ ] uk: Graph не надсилає сповіщень для SharePoint, треба повернутися до опитування
  en: Graph sends no change notifications for SharePoint, so go back to polling
- [x] uk: Підписки спливають, сповіщення губляться; лишити delta query як звірку
  en: Expired subscriptions, lost notifications; keep delta query as a backstop
- [ ] uk: Сповіщення приходять із затримкою в добу, тому треба просто зачекати
  en: Notifications arrive a day late, so you only need to wait longer
- [ ] uk: Треба збільшити кількість воркерів, що приймають сповіщення
  en: The number of workers receiving notifications has to be increased

why.uk: Підписки Graph мають строк дії (для driveItem — до 30 днів) і їх треба поновлювати, а сповіщення можуть не дійти, поки endpoint недоступний. Надійна схема: сповіщення як тригер для швидкості плюс періодичний delta query від збереженого токена як звірка.
why.en: Graph subscriptions have an expiry (under 30 days for driveItem) and must be renewed, and notifications can be missed while the endpoint is down. The reliable design: notifications as a trigger for speed plus a periodic delta query from the saved token as reconciliation.

#### 7

uk: Конектор Confluence зберігає з кожним чанком лише дозволи простору (space). Чим це небезпечно?
en: A Confluence connector stores only the space permissions with each chunk. Why is this dangerous?

- [ ] uk: Нічим: у Confluence права задаються тільки на рівні простору, не сторінок
  en: It is not: Confluence permissions are set only at the space level, not per page
- [ ] uk: Лише тим, що індекс стане більшим через дубльовані дозволи
  en: Only in that the index grows because of duplicated permissions
- [ ] uk: Користувачі не побачать сторінок, відкритих для всього простору
  en: Users will not see pages that are open to the whole space
- [x] uk: Ігноруються обмеження сторінок, зокрема успадковані від батьківських
  en: Page restrictions, also those inherited from parent pages, are ignored

why.uk: У Confluence можна обмежити перегляд окремої сторінки, і таке обмеження діє й на дочірні сторінки. Якщо врахувати лише дозволи простору, асистент віддасть зміст закритих сторінок усім учасникам простору.
why.en: Confluence can restrict viewing of a single page, and that restriction also applies to its child pages. If only space permissions are applied, the assistant will serve restricted page content to every member of the space.

#### 8

uk: Для Azure OpenAI створили Private Endpoint і вимкнули публічний доступ. Застосунок у тій самій VNet отримує відмову, а DNS-імʼя ресурсу резолвиться в публічну IP-адресу. Що не так?
en: A Private Endpoint was created for Azure OpenAI and public access was disabled. An app in the same VNet is refused, and the resource's DNS name resolves to a public IP. What is wrong?

- [x] uk: Private DNS zone для `privatelink` не привʼязана до VNet застосунку
  en: The `privatelink` private DNS zone is not linked to the app's VNet
- [ ] uk: Private Endpoint працює лише з API key, а не з managed identity
  en: A Private Endpoint works only with an API key, not a managed identity
- [ ] uk: Треба знову ввімкнути публічний доступ, бо без нього endpoint не працює
  en: Public access must be re-enabled, since the endpoint fails without it
- [ ] uk: Модель треба перерозгорнути в регіоні, де розташована VNet
  en: The model must be redeployed in the region where the VNet is located

why.uk: Private Endpoint дає приватну IP, але клієнти потрапляють на неї лише тоді, коли імʼя резолвиться через привʼязану private DNS zone. Інакше запит іде на публічну адресу, яку щойно закрили, і отримує відмову.
why.en: A Private Endpoint provides a private IP, but clients reach it only when the name resolves through a linked private DNS zone. Otherwise the request goes to the public address that was just closed and is refused.

#### 9

uk: Асистент змінює записи в ServiceNow через одного інтеграційного користувача. Аудитори вимагають знати, який працівник ініціював кожну зміну. Яке рішення найкраще?
en: The assistant changes ServiceNow records through one integration user. Auditors require knowing which employee initiated each change. Which solution is best?

- [ ] uk: Просити модель дописувати імʼя працівника в коментар до кожного запису
  en: Ask the model to add the employee's name to the record's comment
- [ ] uk: Створити окремий service account для кожного відділу компанії
  en: Create a separate service account for each department of the company
- [x] uk: Делегований токен користувача й correlation id у своєму audit log
  en: A delegated user token plus a correlation id in your own audit log
- [ ] uk: Покладатися на логи LLM-провайдера, де зберігаються всі prompts
  en: Rely on the LLM provider's logs, where all prompts are stored

why.uk: З делегованою ідентичністю ServiceNow сам записує реального користувача і застосовує його права, а correlation id звʼязує запис із запитом в асистенті. Текст від моделі не є надійним доказом, а відділові акаунти не дають персональної атрибуції.
why.en: With a delegated identity ServiceNow itself records the real user and applies their permissions, and a correlation id links the record to the assistant request. Model-written text is not reliable evidence, and per-department accounts give no personal attribution.

#### 10

uk: Замовлення треба створювати в legacy-системі з термінальним інтерфейсом без API. Команда пропонує, щоб агент щоразу сам керував UI через computer use. Що краще для production?
en: Orders must be created in a legacy terminal-UI system without an API. The team proposes that the agent drive the UI itself via computer use each time. What is better for production?

- [ ] uk: Залишити computer use, а надійність підняти сильнішою моделлю
  en: Keep computer use and raise reliability with a stronger model
- [x] uk: Детермінований RPA-скрипт за одним tool з валідацією й аудитом
  en: A deterministic RPA script behind one tool with validation and audit
- [ ] uk: Писати напряму в базу legacy-системи в обхід бізнес-логіки
  en: Write straight into the legacy database, bypassing its business logic
- [ ] uk: Дати агенту права адміністратора, щоб він не застрягав на формах
  en: Give the agent admin rights so it does not get stuck on forms

why.uk: Вільне керування UI моделлю недетерміноване, його важко зробити ідемпотентним і проаудитувати. Вузький детермінований скрипт за одним tool із перевіркою вхідних даних дає передбачувану поведінку, а агент лише вирішує, коли його викликати.
why.en: Free-form UI control by a model is non-deterministic and hard to make idempotent or audit. A narrow deterministic script behind one tool with input validation behaves predictably, and the agent only decides when to call it.

## Skill: ai-governance

uk: AI governance і регулювання
en: AI governance and regulation
requires: llm-data-privacy, structured-output

### Description

uk: Класифікація AI use cases за EU AI Act: заборонені практики, high-risk системи (Annex I та Annex III), обовʼязки прозорості та мінімальний ризик, ролі provider і deployer, обовʼязки deployer (ст. 26), AI literacy (ст. 4), обовʼязки провайдерів GPAI-моделей (ст. 53–55), а також чинний графік застосування після змін AI Omnibus 2026 року. Рамки управління: NIST AI RMF (Govern, Map, Measure, Manage) з Generative AI Profile та ISO/IEC 42001 як сертифікована система менеджменту AI. Практичні артефакти: реєстр AI use cases, реєстр AI-ризиків, model і system cards, дизайн людського нагляду (human oversight) та політики щодо ліцензій моделей і маркування AI-контенту.
en: Classifying AI use cases under the EU AI Act: prohibited practices, high-risk systems (Annex I and Annex III), transparency obligations and minimal risk, the provider and deployer roles, deployer obligations (Art. 26), AI literacy (Art. 4), obligations of general-purpose AI (GPAI) model providers (Art. 53–55), and the current application timeline after the 2026 AI Omnibus amendments. Management frameworks: NIST AI RMF (Govern, Map, Measure, Manage) with the Generative AI Profile, and ISO/IEC 42001 as a certifiable AI management system. Practical artifacts: an AI use-case inventory, an AI risk register, model and system cards, human oversight design, and policies on model licences and labelling AI-generated content.

### Sources

- [EUR-Lex: Regulation (EU) 2024/1689 (AI Act)](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
- [European Commission: AI Act regulatory framework and timeline](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [ISO/IEC 42001: AI management systems](https://www.iso.org/standard/42001)
- [NIST: AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST AI 600-1: Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
- [Mitchell et al.: Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)
- [MIT AI Risk Repository](https://airisk.mit.edu/)

### Tasks

- uk: Скласти реєстр AI use cases вигаданої компанії з 8 позицій (наприклад, відбір резюме, чатбот підтримки, кредитний скоринг, асистент для коду) і класифікувати кожну за EU AI Act: заборонена практика, high-risk (з областю з Annex III), обовʼязок прозорості чи мінімальний ризик, із посиланням на статтю, що визначає клас.
  en: Build an AI use-case inventory for a fictional company with 8 entries (for example, CV screening, a support chatbot, credit scoring, a coding assistant) and classify each under the EU AI Act: prohibited practice, high-risk (with the Annex III area), transparency obligation or minimal risk, citing the article that drives the classification.
- uk: Для двох use cases визначити роль компанії (provider, deployer, importer чи distributor) і перелічити обовʼязки, що з неї випливають, з датою застосування кожного за актуальним графіком Європейської комісії.
  en: For two use cases, determine the company's role (provider, deployer, importer or distributor) and list the obligations that follow from it, with the date each applies according to the European Commission's current timeline.
- uk: Зіставити PII-безпечний шлюз звернень з проєкту llm-data-privacy з NIST AI RMF у таблиці з колонками «функція, дія, ризик з NIST AI 600-1, доказ», щонайменше 2 рядки для кожної з Govern, Map, Measure і Manage, включно з confabulation та information integrity.
  en: Map the PII-safe ticket gateway from the llm-data-privacy project to the NIST AI RMF in a table with the columns "function, action, NIST AI 600-1 risk, evidence", at least 2 rows for each of Govern, Map, Measure and Manage, including confabulation and information integrity.
- uk: Створити реєстр з 10+ AI-ризиків для того самого шлюзу звернень: опис, категорія, ймовірність 1–5, вплив 1–5, власник, контролі, залишковий ризик, дата перегляду; кожен технічний контроль посилається на файл у твоїх репозиторіях (eval-звіт, тест, лог) або позначений «доказу немає».
  en: Create a register of 10+ AI risks for the same ticket gateway: description, category, likelihood 1–5, impact 1–5, owner, controls, residual risk, review date. Each technical control links to a file in your repos (an eval report, a test, a log) or is marked "no evidence".
- uk: Написати system card для Document Extractor з L3 structured-output за структурою Model Cards: призначення і неприпустимі сценарії, eval на 50 тестових документах з часткою порушень схеми та точністю полів окремо для кожного типу документа, відомі обмеження і людський нагляд.
  en: Write a system card for the Document Extractor from the structured-output L3 following the Model Cards structure: intended and out-of-scope uses, an eval on the 50 test documents with schema violation rate and field accuracy per document type, known limitations, and human oversight.
- uk: Спроєктувати людський нагляд для high-risk сценарію (наприклад, ранжування кандидатів на вакансію): що бачить рецензент, як він може скасувати рішення або зупинити систему, як протидіяти automation bias, що логується і як навчають рецензентів.
  en: Design human oversight for a high-risk scenario (for example, ranking job applicants): what the reviewer sees, how they can override a decision or stop the system, how automation bias is countered, what is logged, and how reviewers are trained.

### Project

uk: Governance-пакет для компанії, що запускає 3 AI-рішення: асистент для HR-відбору (вигаданий), PII-safe ticket gateway з проєкту llm-data-privacy як чатбот для клієнтів і Document Extractor з L3 structured-output: (1) реєстр (8 записів з Task 1 плюс ці 3) з класифікацією за EU AI Act і статтею, що її визначає, роллю компанії та датою застосування кожного обовʼязку, звіреними з офіційним текстом і поточним графіком Комісії; (2) реєстр ризиків з 10+ ризиками на кожне рішення, кожен з ймовірністю і впливом 1–5, власником, контролями та залишковим ризиком, де кожен технічний контроль посилається на файл у ваших репозиторіях (eval-звіт, тест, лог) або позначений «no evidence»; (3) system card і дизайн людського нагляду для найризикованішого рішення (з найвищим залишковим ризиком); (4) AI-політика (допустиме використання, включно з ліцензіями моделей і маркуванням AI-контенту, процес погодження нових use cases, звітування про інциденти), зіставлена з функціями NIST AI RMF щонайменше двома діями на функцію, і таблиця розривів ISO/IEC 42001 `clause | requirement | status | gap | action` для розділів 4–10.
en: A governance pack for a company launching 3 AI solutions: an HR screening assistant (fictional), the PII-safe ticket gateway from the llm-data-privacy project as the customer chatbot, and the Document Extractor from the structured-output L3: (1) an inventory (the 8 entries from Task 1 plus these 3) with the EU AI Act classification and the article that drives it, the company's role and the date each obligation applies, checked against the official text and the Commission's current timeline; (2) a risk register with 10+ risks per solution, each with likelihood and impact 1–5, an owner, controls and residual risk, where every technical control links to a file in your repos (an eval report, a test, a log) or is marked "no evidence"; (3) a system card and a human oversight design for the riskiest solution (the one with the highest residual risk); (4) an AI policy (acceptable use including model licences and labelling AI-generated content, an approval process for new use cases, incident reporting) mapped to the NIST AI RMF functions with at least 2 actions per function, and an ISO/IEC 42001 gap table `clause | requirement | status | gap | action` for clauses 4–10.

### Quiz: basic

#### 1

uk: Що з переліченого належить до high-risk систем за Annex III EU AI Act?
en: Which of these is a high-risk system under Annex III of the EU AI Act?

- [ ] uk: Чатбот, що відповідає про години роботи магазину
  en: A chatbot that answers store opening-hours questions
- [x] uk: Система, що ранжує резюме кандидатів для рекрутера
  en: A system that ranks job applicants' CVs for a recruiter
- [ ] uk: Спам-фільтр для корпоративної пошти
  en: A spam filter for corporate email
- [ ] uk: Модель рекомендацій товарів в інтернет-магазині
  en: A product recommendation model in an online shop

why.uk: Зайнятість, зокрема відбір і оцінка кандидатів, — одна з областей Annex III. Чатбот підпадає лише під обовʼязки прозорості, а спам-фільтр і рекомендації товарів зазвичай мають мінімальний ризик.
why.en: Employment, including selecting and evaluating candidates, is one of the Annex III areas. A chatbot only falls under transparency obligations, while a spam filter and product recommendations are usually minimal risk.

#### 2

uk: Що вимагають правила прозорості EU AI Act (стаття 50) від чатбота для клієнтів?
en: What do the EU AI Act transparency rules (Article 50) require of a customer-facing chatbot?

- [ ] uk: Опублікувати ваги моделі, на якій працює чатбот, на своєму сайті
  en: Publish the weights of the model behind the chatbot on its website
- [ ] uk: Зареєструвати чатбот у базі даних ЄС для high-risk систем
  en: Register the chatbot in the EU database for high-risk systems
- [x] uk: Повідомляти людям, що вони взаємодіють з AI-системою
  en: Inform people that they are interacting with an AI system
- [ ] uk: Пройти conformity assessment в notified body перед запуском
  en: Pass a conformity assessment by a notified body before launch

why.uk: Для систем, що взаємодіють з людьми, ключовий обовʼязок — людина має знати, що спілкується з AI, якщо це не очевидно з контексту. Реєстрація в базі та conformity assessment стосуються high-risk систем.
why.en: For systems that interact with people, the key obligation is that a person must know they are dealing with AI unless it is obvious from the context. Database registration and conformity assessment apply to high-risk systems.

#### 3

uk: Які чотири функції визначає NIST AI RMF?
en: Which four functions does the NIST AI RMF define?

- [ ] Identify, Protect, Detect, Respond
- [ ] Plan, Do, Check, Act
- [ ] Assess, Mitigate, Monitor, Report
- [x] Govern, Map, Measure, Manage

why.uk: NIST AI RMF 1.0 має функції Govern, Map, Measure і Manage, де Govern — наскрізна. Identify/Protect/Detect/Respond — функції NIST Cybersecurity Framework, а Plan-Do-Check-Act — цикл, на якому побудовані ISO-стандарти систем менеджменту.
why.en: NIST AI RMF 1.0 has the Govern, Map, Measure and Manage functions, with Govern cutting across the others. Identify/Protect/Detect/Respond are functions of the NIST Cybersecurity Framework, and Plan-Do-Check-Act is the cycle behind ISO management system standards.

#### 4

uk: Що таке ISO/IEC 42001?
en: What is ISO/IEC 42001?

- [x] uk: Стандарт системи менеджменту AI для сертифікації
  en: A certifiable management system standard for AI
- [ ] uk: Регламент ЄС, що встановлює штрафи для провайдерів AI
  en: An EU regulation that sets fines for AI providers
- [ ] uk: Benchmark, що вимірює точність і bias LLM
  en: A benchmark that measures LLM accuracy and bias
- [ ] uk: Стандартна ліцензія для публікації open-weight моделей
  en: A standard licence for publishing open-weight models

why.uk: ISO/IEC 42001:2023 описує вимоги до системи менеджменту AI (AIMS) в організації: політики, ролі, оцінку ризиків і впливу, контролі та постійне вдосконалення. Організація може пройти сертифікаційний аудит за ним, як за ISO/IEC 27001.
why.en: ISO/IEC 42001:2023 sets requirements for an organisation's AI management system (AIMS): policies, roles, risk and impact assessment, controls and continual improvement. An organisation can pass a certification audit against it, as with ISO/IEC 27001.

#### 5

uk: Згідно з чинним графіком Європейської комісії (після AI Omnibus), з якої дати застосовуються обовʼязки для high-risk систем з Annex III?
en: According to the European Commission's current timeline (after the AI Omnibus), from what date do the obligations for Annex III high-risk systems apply?

- [ ] uk: 2 лютого 2025
  en: 2 February 2025
- [ ] uk: 2 серпня 2025
  en: 2 August 2025
- [ ] uk: 2 серпня 2026
  en: 2 August 2026
- [x] uk: 2 грудня 2027
  en: 2 December 2027

why.uk: AI Omnibus, що набрав чинності 27 липня 2026, переніс обовʼязки для high-risk систем з Annex III на 2 грудня 2027, а для Annex I — на 2 серпня 2028. 2 лютого 2025 почали діяти заборонені практики, 2 серпня 2025 — правила для GPAI-моделей, 2 серпня 2026 — загальна дата застосування, зокрема правил прозорості.
why.en: The AI Omnibus, in force since 27 July 2026, moved the obligations for Annex III high-risk systems to 2 December 2027, and for Annex I to 2 August 2028. Prohibited practices have applied since 2 February 2025, GPAI model rules since 2 August 2025, and 2 August 2026 is the general application date, including the transparency rules.

#### 6

uk: Що має бути в model card?
en: What belongs in a model card?

- [ ] uk: Сам датасет для навчання разом із сирими вагами моделі
  en: The training dataset itself plus the raw model weights
- [ ] uk: Лише ліцензія, кількість параметрів і context window
  en: Only the licence, parameter count and context window
- [x] uk: Призначення, обмеження і результати оцінювання за групами
  en: Intended use, limitations and evaluation results by group
- [ ] uk: Маркетингові заяви та порівняння можливостей з конкурентними моделями
  en: Marketing claims and a feature comparison with competing models

why.uk: Model card за Mitchell et al. описує призначення і неприпустимі сценарії, дані й метрики оцінювання з розбивкою за групами, етичні міркування та обмеження. Мета — щоб користувач моделі зрозумів, де їй можна довіряти, а де ні.
why.en: A model card as defined by Mitchell et al. describes intended and out-of-scope uses, evaluation data and metrics broken down by group, ethical considerations and limitations. The goal is for users of the model to understand where it can and cannot be trusted.

#### 7

uk: Яка з цих систем належить до заборонених практик за статтею 5 EU AI Act?
en: Which of these systems is a prohibited practice under Article 5 of the EU AI Act?

- [ ] uk: Модель, що оцінює кредитоспроможність заявників банку
  en: A model that assesses the creditworthiness of bank applicants
- [x] uk: Розпізнавання емоцій працівників кол-центру для оцінки їхньої роботи
  en: Recognising call-centre employees' emotions to rate their work
- [ ] uk: Система, що ранжує резюме кандидатів для рекрутера
  en: A system that ranks candidates' CVs for a recruiter
- [ ] uk: Чатбот підтримки, що відповідає на питання клієнтів інтернет-магазину
  en: A support chatbot that answers questions from an online shop's customers

why.uk: Стаття 5 забороняє розпізнавання емоцій на робочому місці та в освіті, окрім медичних цілей і цілей безпеки. Кредитний скоринг і відбір резюме — high-risk системи з Annex III, а чатбот підпадає під обовʼязки прозорості.
why.en: Article 5 prohibits emotion recognition in the workplace and in education, except for medical or safety reasons. Credit scoring and CV screening are Annex III high-risk systems, and a chatbot falls under transparency obligations.

#### 8

uk: Компанія купила high-risk систему і використовує її як deployer. Що з цього входить до її обовʼязків за статтею 26?
en: A company bought a high-risk system and uses it as a deployer. Which of these is among its obligations under Article 26?

- [ ] uk: Провести оцінку відповідності й нанести на систему маркування CE перед запуском
  en: Do the conformity assessment and affix the CE marking before launch
- [ ] uk: Опублікувати підсумок даних, на яких навчали модель системи
  en: Publish a summary of the data the system's model was trained on
- [x] uk: Діяти за інструкцією, доручити нагляд навченим людям, зберігати логи
  en: Follow the instructions, assign trained overseers and keep the logs
- [ ] uk: Написати технічну документацію до системи замість її provider
  en: Write the system's technical documentation instead of its provider

why.uk: Deployer має використовувати систему відповідно до інструкції, призначити компетентних людей для нагляду, моніторити роботу й зберігати автоматично згенеровані логи, що під його контролем. Оцінка відповідності, CE і технічна документація — обовʼязки provider, а підсумок навчальних даних — провайдера GPAI-моделі.
why.en: A deployer must use the system per the instructions, assign competent people to oversight, monitor its operation and keep the automatically generated logs under its control. Conformity assessment, CE marking and technical documentation are provider duties, and the training data summary is the GPAI model provider's.

#### 9

uk: Система банку автоматично, без участі людини, відхиляє заявки на кредит. Що стаття 22 GDPR гарантує заявнику?
en: A bank's system automatically rejects loan applications with no human involvement. What does GDPR Article 22 guarantee the applicant?

- [ ] uk: Право отримати ваги моделі та навчальні дані, на яких її будували
  en: The right to get the model weights and all the training data it was built on
- [ ] uk: Нічого, бо автоматизовані рішення тепер регулює лише EU AI Act
  en: Nothing, because only the EU AI Act now regulates automated decisions
- [ ] uk: Право вимагати, щоб модель перенавчили без його персональних даних
  en: The right to demand the model be retrained without their personal data
- [x] uk: Втручання людини, можливість висловити позицію й оскаржити рішення
  en: Human intervention, a chance to state their view and contest the decision

why.uk: Стаття 22 обмежує рішення, що ґрунтуються виключно на автоматизованій обробці й мають правові чи подібно значущі наслідки. Коли таке рішення дозволене на підставі договору чи явної згоди, контролер має забезпечити щонайменше втручання людини, право висловити позицію та оскаржити рішення.
why.en: Article 22 restricts decisions based solely on automated processing that have legal or similarly significant effects. When such a decision is allowed on the basis of a contract or explicit consent, the controller must provide at least human intervention and the right to state one's view and contest the decision.

#### 10

uk: Компанія хоче запустити AI, що оцінює продуктивність працівників за їхньою корпоративною поштою. Який крок GDPR зазвичай обовʼязковий до запуску?
en: A company wants to launch an AI that rates employee performance from their corporate email. Which GDPR step is usually mandatory before launch?

- [x] uk: Оцінка впливу на захист даних (DPIA) до початку обробки
  en: A data protection impact assessment (DPIA) before processing starts
- [ ] uk: Оцінка відповідності нотифікованим органом до запуску
  en: A conformity assessment by a notified body before launch
- [ ] uk: Повідомлення наглядовому органу про порушення протягом 72 годин
  en: A breach notification to the supervisory authority within 72 hours
- [ ] uk: Лише оновлення cookie-банера на корпоративному порталі
  en: Only an update of the cookie banner on the company's internal portal

why.uk: Оцінювання працівників (вразливої групи) через систематичний моніторинг їхньої пошти поєднує кілька критеріїв високого ризику з настанов EDPB, тож стаття 35 GDPR вимагає DPIA до початку обробки. Повідомлення за 72 години стосується інцидентів, а оцінка відповідності нотифікованим органом — механізм AI Act.
why.en: Scoring employees (a vulnerable group) through systematic monitoring of their email combines several EDPB high-risk criteria, so GDPR Article 35 requires a DPIA before processing starts. The 72-hour notice is about breaches, and a notified-body conformity assessment is an AI Act mechanism.

#### 11

uk: Команда хоче використати накопичені чати підтримки, зібрані для обслуговування клієнтів, для навчання власної моделі. Яке питання GDPR треба розвʼязати першим?
en: A team wants to use accumulated support chats, collected to serve customers, to train its own model. Which GDPR question must be settled first?

- [ ] uk: Жодного: дані вже зібрано, тож їх можна використовувати для будь-чого
  en: None: the data are already collected, so they can be used for anything
- [x] uk: Чи має нова мета правову підставу і чи сумісна вона з первісною
  en: Whether the new purpose has a lawful basis and fits the original one
- [ ] uk: Лише чи модель достатньо велика, щоб навчання мало сенс
  en: Only whether the model is large enough for training to make sense
- [ ] uk: Жодного, бо навчання моделі автоматично анонімізує дані
  en: None, because model training anonymises the data automatically

why.uk: Принцип обмеження мети вимагає, щоб нове використання мало правову підставу і було сумісне з метою збору, або мало власну підставу. Навчання не анонімізує дані: модель може запамʼятати фрагменти тексту.
why.en: The purpose limitation principle requires a new use to have a lawful basis and be compatible with the purpose of collection, or to have its own basis. Training does not anonymise data: a model can memorise pieces of text.

#### 12

uk: Чому AI governance у компанії починають з інвентаризації AI use cases?
en: Why does AI governance in a company start with an inventory of AI use cases?

- [ ] uk: Бо цього вимагає ISO/IEC 27001 для кожної ІТ-системи
  en: Because ISO/IEC 27001 requires it for every IT system
- [ ] uk: Щоб точно розрахувати витрати на токени для кожного відділу
  en: To calculate the token spend for each department precisely
- [ ] uk: Бо інвентар повністю замінює окрему оцінку ризиків
  en: Because the inventory fully replaces a separate risk assessment
- [x] uk: Не можна класифікувати й контролювати те, про що не знаєш
  en: You cannot classify or control what you do not know exists

why.uk: Інвентар показує всі системи, зокрема AI-функції в куплених SaaS і shadow AI, разом із власниками та метою. Лише після цього можна визначити клас ризику, роль за AI Act і контролі; оцінку ризиків інвентар не замінює.
why.en: The inventory reveals every system, including AI features in purchased SaaS and shadow AI, with owners and purposes. Only then can you set the risk class, the AI Act role and the controls; it does not replace a risk assessment.

#### 13

uk: Що стаття 50 EU AI Act вимагає від provider системи, що генерує синтетичні зображення?
en: What does Article 50 of the EU AI Act require of the provider of a system that generates synthetic images?

- [ ] uk: Отримати дозвіл національного органу на кожну нову модель
  en: Get a national authority's approval for every new model
- [ ] uk: Генерувати лише зображення без людей на них
  en: Generate only images that show no people at all
- [x] uk: Машинозчитувано маркувати результати як згенеровані AI
  en: Mark outputs in a machine-readable way as AI-generated
- [ ] uk: Публікувати всі згенеровані зображення в реєстрі ЄС
  en: Publish every generated image in an EU register

why.uk: Стаття 50 вимагає від providers систем, що генерують синтетичний аудіо-, відео-, графічний чи текстовий контент, маркувати його в машинозчитуваному форматі, щоб його можна було виявити як штучно створений. Окремо deployers мають розкривати deepfakes.
why.en: Article 50 requires providers of systems generating synthetic audio, image, video or text content to mark it in a machine-readable format so it is detectable as artificially generated. Separately, deployers must disclose deepfakes.

#### 14

uk: До початку розробки команда описує контекст системи, її користувачів, призначення та можливі наслідки для людей. Яка це функція NIST AI RMF?
en: Before development starts, the team describes the system's context, its users, intended purpose and possible impacts on people. Which NIST AI RMF function is this?

- [ ] Govern
- [x] Map
- [ ] Measure
- [ ] Manage

why.uk: Map встановлює контекст конкретної системи й ідентифікує її ризики та вплив. Govern — це наскрізна культура, політики й ролі, Measure кількісно оцінює ризики, а Manage пріоритезує їх і реагує.
why.en: Map establishes a specific system's context and identifies its risks and impacts. Govern is the cross-cutting culture, policies and roles, Measure quantifies the risks, and Manage prioritises and responds to them.

#### 15

uk: Чим system card відрізняється від model card?
en: How does a system card differ from a model card?

- [ ] uk: System card описує лише апаратне забезпечення для інференсу
  en: A system card describes only the inference hardware
- [ ] uk: Це одне й те саме, лише різні вендори по-різному називають
  en: They are the same thing; different vendors just name it differently
- [x] uk: Вона описує все рішення: модель, дані, guardrails і нагляд
  en: It covers the whole solution: model, data, guardrails, oversight
- [ ] uk: System card потрібна лише для open-weight моделей
  en: A system card is needed only for open-weight models

why.uk: Model card документує модель: призначення, обмеження й результати оцінки. System card описує рішення в цілому: модель разом із промптами, retrieval, guardrails, людським наглядом і контекстом використання, бо ризики виникають саме на рівні системи.
why.en: A model card documents a model: intended use, limitations and evaluation results. A system card covers the solution as a whole: the model plus prompts, retrieval, guardrails, human oversight and context of use, because risks arise at the system level.

### Quiz: advanced

#### 1

uk: Компанія купила готову high-risk систему для відбору резюме, суттєво її модифікувала і продає під своєю торговою маркою. Яка її роль за EU AI Act?
en: A company bought an off-the-shelf high-risk CV screening system, substantially modified it and sells it under its own trademark. What is its role under the EU AI Act?

- [ ] uk: Лише deployer, бо оригінальну систему розробила не вона
  en: Deployer only, since it did not develop the original system
- [ ] uk: Жодна: відповідальність повністю лишається на вендорі
  en: None: the responsibility stays entirely with the vendor
- [ ] uk: Importer, бо систему придбали в іншого вендора
  en: Importer, since the system was bought from another vendor
- [x] uk: Вона бере на себе обовʼязки provider для цієї системи
  en: It takes on the provider obligations for that system

why.uk: Стаття 25 AI Act: той, хто ставить свою назву чи торгову марку на high-risk систему або суттєво її модифікує, вважається її provider з усіма відповідними обовʼязками. Тому роль визначають за діями, а не за тим, хто писав код.
why.en: Article 25 of the AI Act: whoever puts their name or trademark on a high-risk system or substantially modifies it is considered its provider, with all the matching obligations. So the role follows from actions, not from who wrote the code.

#### 2

uk: Людський нагляд реалізовано як «рецензент підтверджує кожне ранжування AI одним кліком». Рецензенти підтверджують 99.5% рішень у середньому за 3 секунди. У чому проблема?
en: Human oversight is implemented as "a reviewer approves each AI ranking with one click". Reviewers approve 99.5% of decisions in 3 seconds on average. What is the problem?

- [ ] uk: Проблеми немає: частка підтверджень показує, що модель точна
  en: There is none: the approval rate shows the model is accurate
- [x] uk: Імовірно automation bias: нагляд лише номінальний
  en: Probably automation bias: the oversight is only nominal
- [ ] uk: Рецензента варто замінити другою моделлю для перевірки
  en: The reviewer should be replaced by a second checking model
- [ ] uk: Рецензенти мають підтверджувати рішення пакетами, щоб заощадити час
  en: Reviewers should approve decisions in batches to save time

why.uk: Високий відсоток підтверджень за секунди свідчить, що люди не аналізують рішення, а штампують їх. Ефективний нагляд вимагає часу, пояснень, можливості не погодитися, контрольних випадків для перевірки уважності та моніторингу частки змін.
why.en: A high approval rate within seconds suggests people rubber-stamp decisions instead of examining them. Effective oversight needs time, explanations, a real option to disagree, control cases to test attention and monitoring of the override rate.

#### 3

uk: У реєстрі ризиків: ризик «галюцинації», контроль «у prompt сказано не вигадувати», залишковий ризик — низький. Що не так?
en: A risk register entry: risk "hallucinations", control "the prompt says do not make things up", residual risk Low. What is wrong?

- [x] uk: Контроль не має доказу ефекту, тож «низький» не обґрунтований
  en: The control has no evidence of effect, so Low is unjustified
- [ ] uk: Галюцинації взагалі не входять до переліку ризиків NIST AI 600-1
  en: Hallucinations are not listed among the risks in NIST AI 600-1 at all
- [ ] uk: Для LLM залишковий ризик завжди має бути високим, хоч би які були контролі
  en: Residual risk for an LLM must always be rated High, whatever the controls
- [ ] uk: Технічним ризикам не місце в реєстрі AI-ризиків
  en: Technical risks have no place in an AI risk register

why.uk: Залишковий ризик знижують лише контролі з підтвердженим ефектом: eval на faithfulness, grounding з citations, людська перевірка, моніторинг. NIST AI 600-1 описує цей ризик як confabulation, а оцінка «завжди високий» так само необґрунтована, як «низький» без доказів.
why.en: Only controls with proven effect lower residual risk: a faithfulness eval, grounding with citations, human review, monitoring. NIST AI 600-1 describes this risk as confabulation, and an "always High" rating is as unfounded as a "Low" without evidence.

#### 4

uk: Компанія використовує LLM провайдера через API у внутрішньому асистенті для підсумків нарад. Юрист каже: «Нам треба виконати обовʼязки для GPAI-моделей». Чи так це?
en: A company uses a provider's LLM through an API in an internal assistant that summarises meeting notes. Legal says: "We must meet the GPAI model obligations." Is that right?

- [ ] uk: Так: кожна компанія, що використовує таку модель, публікує summary даних навчання
  en: Yes: every company using such a model must publish a training data summary
- [ ] uk: Ні: AI Act узагалі не застосовується до внутрішніх інструментів
  en: No: the AI Act does not apply to internal tools at all
- [ ] uk: Так, але лише коли система перевищить 10 000 користувачів на місяць
  en: Yes, but only once the system passes 10,000 monthly users
- [x] uk: Ні: ці обовʼязки лежать на провайдері моделі; класифікуйте саму систему
  en: No: those sit with the model provider; classify the system itself

why.uk: Обовʼязки для GPAI-моделей (технічна документація, summary даних навчання, політика щодо авторського права) стосуються провайдерів моделей. Компанія, що інтегрує модель, відповідає за свою AI-систему за її класом ризику, а внутрішнє професійне використання з-під дії AI Act не виводить.
why.en: GPAI model obligations (technical documentation, a training data summary, a copyright policy) apply to model providers. A company integrating the model is responsible for its own AI system according to its risk class, and internal professional use does not take it outside the AI Act.

#### 5

uk: Клієнтський чатбот тиждень називав неправильні умови повернення коштів. Команда виправила prompt і задеплоїла. Що ще потрібно з погляду governance?
en: A customer chatbot stated wrong refund terms for a week. The team fixed the prompt and deployed it. What else is needed from a governance standpoint?

- [ ] uk: Нічого: виправлення вже в production, а prompt версіонується
  en: Nothing: the fix is in production and the prompt is versioned
- [ ] uk: Замінити модель на потужнішу, щоб такі помилки не повторювались
  en: Replace the model with a stronger one so such errors do not recur
- [ ] uk: Вимкнути логування розмов, щоб не зберігати докази помилки
  en: Turn off conversation logging so no evidence of the error is kept
- [x] uk: Запис інциденту: вплив, причина, компенсація і регресійний eval
  en: An incident record: impact, cause, remedies and a regression eval

why.uk: Інцидент треба задокументувати: скільки клієнтів зачепило, чому контролі не спрацювали, як компенсувати наслідки, і додати кейс у регресійний eval та реєстр ризиків. Без цього та сама помилка повернеться з наступною зміною prompt або моделі.
why.en: The incident must be documented: how many customers were affected, why the controls failed, how to remedy the effects, plus a case in the regression eval and the risk register. Without that, the same error returns with the next prompt or model change.

#### 6

uk: Вендор HR-системи для ранжування кандидатів пише в презентації «EU AI Act compliant». Що ви як deployer маєте запросити?
en: The vendor of an HR system that ranks candidates writes "EU AI Act compliant" in its slides. What should you, as the deployer, request?

- [ ] uk: Вихідний код і ваги моделі, щоб самостійно повторити її навчання
  en: The source code and model weights, to repeat the training yourself
- [x] uk: Інструкцію з використання, декларацію відповідності, логування
  en: Instructions for use, the declaration of conformity, logging
- [ ] uk: Лише SOC 2 Type II звіт, бо він покриває всі вимоги AI Act
  en: Only a SOC 2 Type II report, since it covers all AI Act requirements
- [ ] uk: Лише сертифікат ISO/IEC 42001, що замінює решту документів
  en: Only an ISO/IEC 42001 certificate, which replaces the other documents

why.uk: Для high-risk системи provider має надати інструкцію з використання (призначення, точність, обмеження, засоби нагляду), пройти оцінку відповідності і забезпечити логування. Саме ці документи потрібні deployer для власних обовʼязків; SOC 2 і ISO 42001 корисні, але їх не замінюють.
why.en: For a high-risk system the provider must supply instructions for use (purpose, accuracy, limitations, oversight measures), complete a conformity assessment and enable logging. The deployer needs exactly these for its own duties; SOC 2 and ISO 42001 help but do not replace them.

#### 7

uk: Банк як deployer запускає high-risk систему оцінки кредитоспроможності й уже провів DPIA. Юристи питають, чи потрібна ще оцінка впливу на фундаментальні права (FRIA). Що відповісти?
en: A bank as a deployer launches a high-risk creditworthiness system and has already done a DPIA. Legal asks whether a fundamental rights impact assessment (FRIA) is also needed. What is the answer?

- [ ] uk: Ні: FRIA потрібна лише державним органам, а не приватним банкам
  en: No: a FRIA is only for public bodies, never for private banks
- [ ] uk: Ні: проведена DPIA автоматично повністю замінює FRIA
  en: No: a completed DPIA automatically replaces the FRIA in full
- [ ] uk: Так, але її проводить provider системи, а не банк
  en: Yes, but the system's provider carries it out, not the bank
- [x] uk: Так: стаття 27 вимагає її для скорингу, і вона доповнює DPIA
  en: Yes: Article 27 requires it here, and it complements the DPIA

why.uk: Стаття 27 зобовʼязує проводити FRIA не лише публічні органи, а й deployers систем оцінки кредитоспроможності та ціноутворення страхування життя і здоровʼя. Якщо частину вимог уже виконано в межах DPIA, FRIA доповнює її (може посилатися на неї), а не скасовується.
why.en: Article 27 requires a FRIA not only from public bodies but also from deployers of creditworthiness and life and health insurance pricing systems. If some requirements are already met through the DPIA, the FRIA complements it (and may cross-reference it) rather than being waived.

#### 8

uk: Компанія вже сертифікована за ISO/IEC 27001 і вважає, що цього досить для її AI-рішень. Що відповісти?
en: A company is already ISO/IEC 27001 certified and believes this is enough for its AI solutions. What is the answer?

- [ ] uk: Досить: ISO/IEC 27001 уже охоплює всі ризики AI-систем
  en: It is enough: ISO/IEC 27001 already covers all AI system risks
- [x] uk: Ні: 42001 додає AI-специфіку й інтегрується з наявною ISMS
  en: No: 42001 adds AI specifics and integrates with the existing ISMS
- [ ] uk: Ні: 27001 доведеться скасувати, бо стандарти несумісні
  en: No: 27001 has to be dropped, since the standards are incompatible
- [ ] uk: Досить, якщо модель розгорнута в сертифікованому дата-центрі
  en: It is enough if the model runs in a certified data centre

why.uk: ISO/IEC 27001 стосується інформаційної безпеки, а ISO/IEC 42001 додає оцінку впливу AI-систем, керування їхнім життєвим циклом і даними. Обидва мають спільну структуру management system standards, тож 42001 зазвичай вбудовують у вже наявну систему управління.
why.en: ISO/IEC 27001 covers information security, while ISO/IEC 42001 adds AI system impact assessment and management of the AI lifecycle and data. Both share the common management system standard structure, so 42001 is usually built into the existing management system.

#### 9

uk: Команда хоче зробити fine-tuning open-weight моделі й вбудувати її в продукт для клієнтів. Ліцензія моделі має acceptable use policy і окремі умови для похідних моделей. Що має вимагати AI-політика компанії?
en: A team wants to fine-tune an open-weight model and ship it inside a customer product. The model's licence has an acceptable use policy and separate terms for derivative models. What should the company's AI policy require?

- [ ] uk: Нічого: open-weight модель — це open source, тож будь-яке використання дозволене
  en: Nothing: an open-weight model is open source, so any use is allowed
- [x] uk: Перевірку ліцензії юристом під час погодження use case і запис у реєстрі
  en: A legal licence review at use-case approval, recorded in the inventory
- [ ] uk: Перевіряти ліцензію лише тоді, коли компанія публічно поширює ваги
  en: Check the licence only when the company publicly distributes the weights
- [ ] uk: Обирати модель із найбільшою кількістю завантажень на Hugging Face
  en: Pick the model with the most downloads on Hugging Face

why.uk: Open-weight не означає open source: ліцензія може обмежувати сфери чи масштаб комерційного використання, вимагати атрибуції й передачі умов похідним моделям, а acceptable use policy діє й тоді, коли модель працює лише за вашим API. Тому ліцензію перевіряють під час погодження use case, а модель, версію та ліцензію фіксують у реєстрі.
why.en: Open-weight does not mean open source: a licence can restrict fields or scale of commercial use and require attribution and passing terms on to derivatives, and an acceptable use policy applies even when the model is only served behind your API. So the licence is reviewed when the use case is approved, and the model, version and licence are recorded in the inventory.

#### 10

uk: High-risk система ухвалює 50 тис. рішень на день, і рецензенти фізично не можуть переглянути кожне. Який дизайн людського нагляду найбільш обґрунтований?
en: A high-risk system makes 50k decisions a day, and reviewers cannot physically check each one. Which human oversight design is the most defensible?

- [ ] uk: Перевіряти кожне рішення одним кліком, щоб формально охопити всі
  en: Approve every decision with one click to formally cover them all
- [ ] uk: Замінити рецензентів другою моделлю, що перевіряє першу
  en: Replace the reviewers with a second model that checks the first
- [x] uk: Скерування за ризиком і впевненістю, вибірка, override і стоп
  en: Routing by risk and confidence, random sampling, override, stop
- [ ] uk: Не робити нагляду, доки не надійде перша скарга від людини
  en: Skip oversight until the first complaint from a person comes in

why.uk: Людям варто віддавати рішення з високим впливом або низькою впевненістю, а випадкова вибірка решти показує дрейф і помилки, яких модель не помічає. Рецензент має могти скасувати рішення і зупинити систему, а частку скасувань варто моніторити.
why.en: People should get the high-impact or low-confidence decisions, while a random sample of the rest reveals drift and errors the model does not flag. Reviewers must be able to override decisions and stop the system, and the override rate should be monitored.
