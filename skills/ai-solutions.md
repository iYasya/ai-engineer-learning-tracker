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

- uk: Підготувати план 90-хвилинного discovery-воркшопу, банк питань, згрупованих за стейкхолдерами (власник процесу, кінцеві користувачі, IT/security, юрист/DPO, власники даних), і RACI для проєкту.
  en: Prepare a plan for a 90-minute discovery workshop, a question bank grouped by stakeholder (process owner, end users, IT/security, legal/DPO, data owners) and a RACI for the engagement.
- uk: Описати as-is процес для одного use case замовника (наприклад, обробка вхідних рахунків постачальників): кроки, ролі, обсяги на місяць, поточний час обробки та частку помилок, і позначити кроки, які змінює AI.
  en: Describe the as-is process for one customer use case (for example, processing incoming supplier invoices): steps, roles, monthly volumes, current handling time and error rate, and mark the steps that AI changes.
- uk: Оцінити 6 кандидатів у use cases за цінністю (обсяг x зекономлений час x вартість години) і реалізовністю (доступ до даних, обсяг інтеграцій, клас ризику), розмістити їх на матриці 2x2 і обґрунтувати вибір для POC.
  en: Score 6 candidate use cases on value (volume x time saved x cost of an hour) and feasibility (data access, integration effort, risk class), place them on a 2x2 matrix and justify the choice for the POC.
- uk: Скласти чекліст готовності даних для обраного use case: джерела та власники, спосіб доступу і потрібні погодження, обсяг вибірки для POC, обмеження щодо PII та residency, реальний строк отримання доступу.
  en: Write a data readiness checklist for the chosen use case: sources and owners, access method and the approvals needed, the sample size available for the POC, PII and residency constraints, and the realistic lead time for access.
- uk: Написати scope-документ POC у форматі statement of work: мета, in/out of scope, припущення, залежності від замовника з датами, числові критерії приймання на тестовому наборі від замовника і блок для підпису.
  en: Write a POC scope document in statement-of-work style: the goal, in/out of scope, assumptions, customer dependencies with dates, numeric acceptance criteria on a customer-provided test set, and a sign-off block.
- uk: Оцінити роботи для POC і production за three-point estimation (optimistic, most likely, pessimistic) по кожному пункту, порахувати PERT (O + 4M + P) / 6, подати підсумок діапазоном і вести RAID log щонайменше з 8 записів, у кожного з яких є власник.
  en: Estimate POC and production work items with three-point estimation (optimistic, most likely, pessimistic), compute PERT (O + 4M + P) / 6, present the total as a range and keep a RAID log of at least 8 entries, each with an owner.

### Project

uk: Повний pre-sales пакет для вигаданого або реального замовника (наприклад, логістична компанія хоче автоматизувати прийом замовлень з email): (1) нотатки discovery з картою стейкхолдерів і as-is процесом з обсягами та baseline; (2) матриця пріоритизації з 5+ use cases і обґрунтованим вибором; (3) SOW для POC з in/out of scope, залежностями та числовими критеріями приймання на тестовому наборі, погодженому із замовником; (4) оцінка POC і production діапазонами з RAID log, а також робоче демо POC, яке показує метрики приймання на цьому тестовому наборі.
en: A full pre-sales package for a fictional or real customer (for example, a logistics company that wants to automate order intake from email): (1) discovery notes with a stakeholder map and the as-is process with volumes and a baseline; (2) a prioritisation matrix of 5+ use cases with a justified choice; (3) a POC SOW with in/out of scope, dependencies and numeric acceptance criteria on a test set agreed with the customer; (4) range estimates for the POC and for production with a RAID log, plus a working POC demo that reports the acceptance metrics on that test set.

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

- uk: Для 5 описів use cases заповнити таблицю рішень: лише prompting, RAG, workflow, агент, fine-tuning або класичне ML (gradient boosting), із вирішальним чинником для кожного (свіжість даних, формат output, передбачуваність кроків, розмічені табличні дані).
  en: For 5 use-case descriptions fill in a decision table: prompting only, RAG, a workflow, an agent, fine-tuning or classic ML (gradient boosting), with the deciding factor for each (data freshness, output format, predictability of steps, labelled tabular data).
- uk: Розібрати одну хмарну reference architecture (наприклад, baseline Microsoft Foundry chat) і перемалювати її під сценарій замовника як C4 container diagram, позначивши мережеві межі, identities і місця зберігання даних.
  en: Study one cloud reference architecture (for example, the baseline Microsoft Foundry chat) and redraw it for a customer scenario as a C4 container diagram, marking network boundaries, identities and where data are stored.
- uk: Написати 3 ADR у форматі Nygard (context, decision, status, consequences) для одного рішення: провайдер моделі, сховище для retrieval, workflow чи агент; одне з них замінити новим ADR зі статусом superseded, а не редагуванням.
  en: Write 3 ADRs in Nygard format (context, decision, status, consequences) for one solution: the model provider, the retrieval store, and workflow versus agent; replace one of them with a new ADR that supersedes it instead of editing it.
- uk: Сформулювати NFR як вимірювані сценарії (p95 latency, доступність, піковий throughput у RPM/TPM, регіон residency, RTO/RPO, місячна стеля витрат) і перевірити одну з них на прототипі навантажувальним тестом.
  en: Write NFRs as measurable scenarios (p95 latency, availability, peak throughput in RPM/TPM, residency region, RTO/RPO, a monthly cost ceiling) and verify one of them on a prototype with a load test.
- uk: Порівняти build versus buy для одного use case (наприклад, внутрішній асистент по знаннях): готовий SaaS copilot, керований хмарний сервіс для RAG чи агентів і власна розробка — за відповідністю функцій, контролем над даними, обсягом інтеграцій, TCO на 3 роки та lock-in.
  en: Compare build versus buy for one use case (for example, an internal knowledge assistant): an off-the-shelf SaaS copilot, a managed cloud RAG or agent service, and a custom build, on capability fit, data control, integration effort, 3-year TCO and lock-in.
- uk: Для заданого профілю трафіку (середній і піковий TPM, години активності) за поточними цінами одного хмарного провайдера порахувати, коли provisioned throughput стає дешевшим за pay-as-you-go, і описати, що відбувається з latency і вартістю на піках понад зарезервовану ємність.
  en: For a given traffic profile (average and peak TPM, active hours) and one cloud provider's current prices, compute when provisioned throughput becomes cheaper than pay-as-you-go, and describe what happens to latency and cost at peaks above the reserved capacity.

### Project

uk: Дизайн рішення для кейсу замовника (наприклад, асистент для фахівців з урегулювання страхових випадків над полісами та історією справ із діями в системі обробки claims): (1) аналіз щонайменше 3 альтернативних підходів з обґрунтованим вибором; (2) діаграма reference architecture на одній хмарній платформі з мережевими межами, identities і сховищами даних, плюс 5+ ADR; (3) вимірювані NFR, кожна зі способом перевірки, і оцінка вартості при очікуваному та 3x навантаженні; (4) розгорнутий тонкий vertical slice обраної архітектури, який виконує NFR щодо latency в навантажувальному тесті.
en: A solution design for a customer case (for example, an assistant for insurance claims handlers over policies and case history, with actions in the claims system): (1) an analysis of at least 3 alternative approaches with a justified choice; (2) a reference architecture diagram on one cloud platform with network boundaries, identities and data stores, plus 5+ ADRs; (3) measurable NFRs, each with a verification method, and a cost estimate at the expected and 3x load; (4) a deployed thin vertical slice of the chosen architecture that meets the latency NFR in a load test.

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
- uk: Реалізувати виклик on-behalf-of (або token exchange за RFC 8693): backend обмінює токен користувача на токен до downstream API (наприклад, Microsoft Graph або другий клієнт у Keycloak) і показує, що користувач бачить лише те, що дозволяють його власні права.
  en: Implement an on-behalf-of call (or an RFC 8693 token exchange): the backend exchanges the user's token for a token to a downstream API (for example, Microsoft Graph or a second Keycloak client) and shows that the user sees only what their own permissions allow.
- uk: Написати конектор, що синхронізує документи та їхні дозволи з одного джерела (SharePoint через Microsoft Graph delta query, Confluence або Google Drive), обробляє 429 з `Retry-After` і після перезапуску продовжує зі збереженого delta token.
  en: Write a connector that syncs documents and their permissions from one source (SharePoint through a Microsoft Graph delta query, Confluence or Google Drive), handles 429 with `Retry-After` and resumes from a saved delta token after a restart.
- uk: Звести дозволи до ідентифікаторів principals: розгорнути вкладені групи у відображення «користувач → групи», зберігати дозволених principals з кожним чанком і написати тест, де видалення користувача з групи прибирає його доступ до документів після наступної синхронізації.
  en: Resolve permissions to principal ids: expand nested groups into a user-to-groups mapping, store the allowed principals with each chunk, and write a test where removing a user from a group removes their access to the documents after the next sync.
- uk: Виміряти вікно застарілих дозволів: відкликати доступ у джерелі й зафіксувати, через скільки retrieval перестане повертати документ; потім додати перевірку top-k результатів через API джерела і порівняти, скільки це додає до latency.
  en: Measure the stale-permission window: revoke access in the source and record how long it takes until retrieval stops returning the document; then add a check of the top-k results against the source API and compare how much latency it adds.
- uk: Підключити модель приватно: interface VPC endpoint для Amazon Bedrock або Private Endpoint для Azure OpenAI з вимкненим публічним доступом, автентифікація без ключів через IAM role або managed identity, і довести, що ззовні мережі endpoint недоступний.
  en: Connect to a model privately: an interface VPC endpoint for Amazon Bedrock or a Private Endpoint for Azure OpenAI with public network access disabled, keyless auth through an IAM role or managed identity, and prove that the endpoint is unreachable from outside the network.

### Project

uk: Корпоративний асистент по знаннях, інтегрований в середовище, схоже на середовище замовника: (1) користувачі входять через OIDC IdP, і кожен виклик downstream API виконується з делегованою identity користувача, а не через спільний service account; (2) конектор інкрементно синхронізує документи й ACL щонайменше з одного корпоративного джерела, а тест доводить, що користувач ніколи не отримує чанки з документів, які не може відкрити в джерелі; (3) доступ, відкликаний у джерелі, зникає з відповідей у межах задокументованого і виміряного вікна; (4) модель доступна лише через приватну мережу з автентифікацією без ключів, а README містить мережеву діаграму і security-чекліст для IT-команди замовника.
en: An enterprise knowledge assistant integrated into a customer-like environment: (1) users sign in through an OIDC IdP and every downstream API call runs with the user's delegated identity, not through a shared service account; (2) a connector syncs documents and ACLs incrementally from at least one enterprise source, and a test proves that a user never gets chunks from documents they cannot open in the source; (3) access revoked in the source disappears from answers within a documented, measured window; (4) the model is reachable only over private networking with keyless auth, and the README has a network diagram and a security checklist for the customer's IT team.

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

why.uk: Керований сервіс у регіоні ЄС через PrivateLink виконує обидві мережеві вимоги і дає доступ до frontier-моделей. NAT і VPN до США порушують вимоги щодо інтернету чи регіону, а on-prem відкрита модель не єдиний сумісний варіант і може не дати потрібної якості. Але дані лишаються в ЄС лише за in-region inference або EU-only cross-region inference profile: глобальний чи міжрегіональний профіль поза ЄС може маршрутизувати запити в інші регіони, тож це треба перевірити. Умови обробки даних конкретної моделі теж.
why.en: A managed service in an EU region over PrivateLink meets both network requirements and gives access to frontier models. NAT and a VPN to the US break the internet or region requirement, and an on-prem open model is not the only compliant option and may not reach the needed quality. But the data stay in the EU only with in-region inference or an EU-only cross-region inference profile: a global or non-EU cross-region profile may route requests to other regions, so this must be verified. The data processing terms for the specific model too.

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

## Skill: ai-governance

uk: AI governance і регулювання
en: AI governance and regulation
requires: llm-data-privacy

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
- uk: Зіставити наявну LLM-фічу з NIST AI RMF: щонайменше 2 дії для кожної з функцій Govern, Map, Measure і Manage з використанням ризиків із Generative AI Profile (NIST AI 600-1), наприклад confabulation та information integrity.
  en: Map an existing LLM feature to the NIST AI RMF: at least 2 actions for each of the Govern, Map, Measure and Manage functions, using risks from the Generative AI Profile (NIST AI 600-1) such as confabulation and information integrity.
- uk: Створити реєстр AI-ризиків для одного рішення з 10+ ризиків: опис, категорія, ймовірність, вплив, власник, контролі, залишковий ризик і дата перегляду, а кожен технічний контроль привʼязати до доказу (eval-звіт, тест, лог).
  en: Create an AI risk register for one solution with 10+ risks: description, category, likelihood, impact, owner, controls, residual risk and review date, and link each technical control to evidence (an eval report, a test, a log).
- uk: Написати system card для рішення на базі LLM за структурою Model Cards: призначення і неприпустимі сценарії використання, eval-дані та метрики з розбивкою за сегментами, відомі обмеження і наявний людський нагляд.
  en: Write a system card for an LLM-based solution following the Model Cards structure: intended use and out-of-scope uses, evaluation data and metrics broken down by segment, known limitations, and the human oversight in place.
- uk: Спроєктувати людський нагляд для high-risk сценарію (наприклад, ранжування кандидатів на вакансію): що бачить рецензент, як він може скасувати рішення або зупинити систему, як протидіяти automation bias, що логується і як навчають рецензентів.
  en: Design human oversight for a high-risk scenario (for example, ranking job applicants): what the reviewer sees, how they can override a decision or stop the system, how automation bias is countered, what is logged, and how reviewers are trained.

### Project

uk: Governance-пакет для компанії, що запускає 3 AI-рішення (наприклад, асистент для HR-відбору, чатбот для клієнтів і внутрішній асистент для коду): (1) реєстр із класифікацією за EU AI Act, ролями та датами застосування, звіреними з офіційним текстом і настановами Комісії; (2) реєстр ризиків із власниками, контролями та посиланнями на докази для кожного рішення; (3) system card і дизайн людського нагляду для найризикованішого рішення; (4) AI-політика (допустиме використання, включно з ліцензіями моделей і маркуванням AI-контенту, процес погодження нових use cases, звітування про інциденти), зіставлена з функціями NIST AI RMF, і перелік розривів відносно вимог ISO/IEC 42001.
en: A governance pack for a company launching 3 AI solutions (for example, an HR screening assistant, a customer chatbot and an internal coding assistant): (1) an inventory with EU AI Act classification, roles and application dates, checked against the official text and Commission guidance; (2) a risk register with owners, controls and links to evidence for each solution; (3) a system card and a human oversight design for the riskiest solution; (4) an AI policy (acceptable use including model licences and labelling AI-generated content, an approval process for new use cases, incident reporting) mapped to the NIST AI RMF functions, with a gap list against the ISO/IEC 42001 requirements.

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
