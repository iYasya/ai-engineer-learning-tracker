# LLM Evaluation Engineer

uk: LLM Evaluation Engineer
en: LLM Evaluation Engineer
order: 4

## Summary

uk: Будує систему оцінювання якості LLM-фіч: eval-набори, метрики, LLM-as-a-judge, регресійні evals у CI та вимірювання якості на живому трафіку. Відповідає за те, щоб кожна зміна prompt, моделі чи pipeline мала виміряний вплив на якість і щоб регресії ловилися до користувачів.
en: Builds the quality measurement system for LLM features: eval datasets, metrics, LLM-as-a-judge, regression evals in CI and quality measurement on live traffic. Owns making every change to a prompt, model or pipeline come with a measured quality impact, and catching regressions before users do.

## Targets

| Skill | Middle | Senior |
| --- | --- | --- |
| python | 3 | 4 |
| testing | 3 | 4 |
| sql-postgres | 2 | 3 |
| docker-ci | 2 | 3 |
| ml-basics | 2 | 3 |
| llm-basics | 2 | 3 |
| llm-apis | 2 | 3 |
| prompt-engineering | 3 | 4 |
| structured-output | 2 | 3 |
| experiment-tracking | 1 | 2 |
| retrieval-quality | 2 | 3 |
| red-teaming | 0 | 2 |
| llm-observability | 1 | 2 |
| eval-design | 3 | 4 |
| llm-as-judge | 3 | 4 |
| eval-pipelines | 3 | 4 |
| online-eval | 2 | 4 |
| ai-system-design | 2 | 3 |
| algorithms | 2 | 3 |
| interview-prep | 3 | 4 |

## Skill: eval-design

uk: Проєктування evals
en: Eval design
requires: llm-apis, testing

### Description

uk: Як перетворити «відповідь має бути хорошою» на вимірювані критерії: error analysis реальних виходів, таксономія типів помилок, golden set з тегами сегментів і версією, вибір метрик (exact match, F1, перевірки кодом, людська розмітка). Статистика evals: розмір вибірки, confidence intervals, парне порівняння, узгодженість анотаторів і витік eval-даних у prompt. Для RAG — ground truth з очікуваною відповіддю, релевантними джерелами й негативними питаннями та окремі метрики для retrieval і генерації.
en: How to turn "the answer should be good" into measurable criteria: error analysis of real outputs, a taxonomy of failure modes, a golden set with segment tags and a version, and metric choice (exact match, F1, code-based checks, human labels). Eval statistics: sample size, confidence intervals, paired comparison, inter-annotator agreement and leakage of eval data into the prompt. For RAG: ground truth with an expected answer, relevant sources and negative questions, and separate metrics for retrieval and generation.

### Sources

- [Anthropic: Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- [OpenAI: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)
- [Adding Error Bars to Evals (arXiv 2411.00640)](https://arxiv.org/abs/2411.00640)
- [HELM: Holistic Evaluation of Language Models (arXiv 2211.09110)](https://arxiv.org/abs/2211.09110)

### Tasks

- uk: Описати критерії успіху для однієї LLM-фічі як таблицю: критерій, метрика, поріг і спосіб вимірювання (код, людина чи judge).
  en: Write the success criteria for one LLM feature as a table: criterion, metric, threshold and how it is measured (code, human or judge).
- uk: Провести error analysis на 50+ трасах: до кожної записати вільну нотатку про проблему, потім згрупувати нотатки в 5+ типів помилок і порахувати частоту кожного.
  en: Run an error analysis on 50+ traces: write a free-form note on the problem for each, then group the notes into 5+ failure modes and count how often each occurs.
- uk: Зібрати golden set з 100+ кейсів у JSONL з полями `id`, `input`, `reference`, `tags` (сегмент, складність, джерело) і версією набору, включно з 15+ edge cases з error analysis.
  en: Build a golden set of 100+ cases in JSONL with `id`, `input`, `reference` and `tags` (segment, difficulty, source) fields and a dataset version, including 15+ edge cases from the error analysis.
- uk: Реалізувати перевірки кодом (exact match для міток, F1 для витягнутих полів, валідність JSON schema, заборонені фрази) і вивести кожну метрику окремо по тегах.
  en: Implement code-based checks (exact match for labels, F1 for extracted fields, JSON schema validity, forbidden phrases) and report every metric broken down by tag.
- uk: Порахувати 95% bootstrap confidence interval для accuracy і перевірити парним тестом на тих самих кейсах, чи значуща різниця між двома версіями prompt.
  en: Compute a 95% bootstrap confidence interval for accuracy and use a paired test on the same cases to check whether the difference between two prompt versions is significant.
- uk: Дати двом людям незалежно розмітити 50 виходів, порахувати Cohen's kappa і уточнити інструкцію для розмітки там, де вони розійшлися.
  en: Have two people label 50 outputs independently, compute Cohen's kappa and refine the labelling guideline where they disagreed.
- uk: Зібрати ground truth dataset для RAG: 100 питань з очікуваною відповіддю та `id` релевантних джерел, з них 15+ негативних питань, відповіді на які в документах немає.
  en: Build a ground truth dataset for RAG: 100 questions with an expected answer and the `id`s of relevant sources, 15+ of them negative questions whose answer is not in the documents.

### Project

uk: Eval suite для наявної LLM-фічі (наприклад, класифікатора звернень або витягу полів): (1) звіт з error analysis з таксономією 5+ типів помилок та їхньою частотою; (2) версіонований golden set зі 150+ кейсів з тегами, включно з кейсами з production-подібних даних і складними edge cases; (3) скрипт виводить кожну метрику загалом і по сегментах з 95% confidence intervals; (4) порівняння двох prompts або моделей з парним аналізом і задокументованим рішенням.
en: An eval suite for an existing LLM feature (for example, a ticket classifier or field extractor): (1) an error-analysis report with a taxonomy of 5+ failure modes and their frequency; (2) a versioned golden set of 150+ tagged cases, including cases from production-like data and hard edge cases; (3) a script reports every metric overall and per segment with 95% confidence intervals; (4) a comparison of two prompts or models with a paired analysis and a documented decision.

### Quiz: basic

#### 1

uk: Чому варто почати з error analysis реальних виходів, а не з вибору готових метрик?
en: Why start with error analysis of real outputs rather than with picking off-the-shelf metrics?

- [ ] uk: Щоб зібрати дані для fine-tuning моделі на її помилках
  en: To collect data for fine-tuning the model on its own mistakes
- [x] uk: Щоб метрики вимірювали ті помилки, які справді трапляються
  en: So the metrics measure the failures that actually occur
- [ ] uk: Бо готові метрики працюють лише для англійських текстів
  en: Because off-the-shelf metrics only work for English text
- [ ] uk: Бо без нього провайдер не дасть доступу до eval API
  en: Because without it the provider will not grant eval API access

why.uk: Загальні метрики на кшталт «helpfulness» часто не повʼязані з тим, що реально ламається у вашому продукті. Перегляд трас показує конкретні типи помилок, і саме під них будуються перевірки та кейси.
why.en: Generic metrics like "helpfulness" are often unrelated to what actually breaks in your product. Reviewing traces reveals concrete failure modes, and the checks and cases are built around them.

#### 2

uk: Фіча відносить звернення до однієї з 8 категорій, класи незбалансовані. Яка оцінка найкорисніша?
en: A feature assigns tickets to one of 8 categories, and the classes are imbalanced. Which evaluation is most useful?

- [ ] uk: BLEU між передбаченою та правильною назвою категорії тікета
  en: BLEU between the predicted and the correct category name per ticket
- [ ] uk: Perplexity моделі на текстах звернень з усього eval-набору
  en: Model perplexity measured on the ticket texts from the whole eval set
- [ ] uk: Оцінка LLM-judge від 1 до 10 для кожної відповіді з коротким поясненням
  en: A 1-to-10 LLM-judge score for every answer with a short rationale
- [x] uk: Precision і recall по класах разом із confusion matrix
  en: Per-class precision and recall together with a confusion matrix

why.uk: Для класифікації є однозначна правильна відповідь, тож її перевіряє код. Метрики по класах і confusion matrix показують, які категорії плутаються, а загальна accuracy при дисбалансі ховає провали на рідкісних класах.
why.en: Classification has an unambiguous correct answer, so code checks it. Per-class metrics and a confusion matrix show which categories get confused, while overall accuracy hides failures on rare classes when classes are imbalanced.

#### 3

uk: На golden set з 40 кейсів prompt A дає 85%, а prompt B — 87,5%. Який висновок коректний?
en: On a 40-case golden set prompt A scores 85% and prompt B scores 87.5%. Which conclusion is sound?

- [ ] uk: B кращий на 2,5 п.п., його можна випускати
  en: B is better by 2.5 points and can be shipped
- [ ] uk: A стабільніший, бо його результат нижчий
  en: A is more stable because its score is lower
- [x] uk: Різниця в один кейс, вона в межах шуму
  en: The gap is one case and is within the noise
- [ ] uk: Треба повторити запуск, поки B не виграє
  en: Rerun until B wins and then decide

why.uk: 2,5 п.п. від 40 кейсів — це рівно одна відповідь, а 95% confidence interval такої оцінки має ширину близько 20 пунктів. Потрібно більше кейсів або парний аналіз по кейсах, перш ніж робити висновок.
why.en: 2.5 points of 40 cases is exactly one answer, and the 95% confidence interval of such an estimate is about 20 points wide. You need more cases or a paired per-case analysis before drawing a conclusion.

#### 4

uk: Навіщо кожному кейсу в golden set ставити теги (сегмент, мова, джерело, складність)?
en: Why tag every case in the golden set (segment, language, source, difficulty)?

- [x] uk: Щоб бачити регресії в сегментах, які ховаються в середньому
  en: To see regressions in segments that hide in the overall average
- [ ] uk: Щоб модель під час кожного запуску eval отримувала теги як підказку
  en: So the model receives the tags as an extra hint during every eval run
- [ ] uk: Щоб скоротити eval, запускаючи щоразу лише один сегмент набору
  en: To shorten the eval by running only one segment of the set at a time
- [ ] uk: Щоб автоматично генерувати reference-відповіді по тегах
  en: To generate reference answers automatically from the tags

why.uk: Загальна метрика може не змінитися, поки якість для окремої мови чи типу клієнта різко падає. Метрики по тегах показують, де саме сталася регресія.
why.en: The overall metric may stay flat while quality for one language or customer type drops sharply. Per-tag metrics show exactly where the regression happened.

#### 5

uk: Кілька кейсів з eval-набору додали в prompt як few-shot приклади. У чому проблема?
en: Several cases from the eval set were added to the prompt as few-shot examples. What is the problem?

- [ ] uk: Few-shot приклади збільшують temperature і розкид відповідей моделі
  en: Few-shot examples raise the temperature and spread of the answers
- [ ] uk: Модель перестане дотримуватися заданого формату відповіді
  en: The model will then stop following the required output format
- [ ] uk: Решта eval-набору стане замалою для стабільної оцінки accuracy
  en: The remaining eval set becomes too small for a stable accuracy
- [x] uk: Їхня оцінка завищена й більше не показує узагальнення
  en: Their scores are inflated and no longer show generalisation

why.uk: Модель бачить правильну відповідь просто в контексті, тож ці кейси перевіряють копіювання, а не якість. Приклади для prompt і кейси для eval мають бути різними наборами.
why.en: The model sees the correct answer right in its context, so those cases test copying rather than quality. Prompt examples and eval cases must be separate sets.

#### 6

uk: Чому для узгодженості двох анотаторів рахують Cohen's kappa, а не просто відсоток збігів?
en: Why compute Cohen's kappa for agreement between two annotators instead of plain percent agreement?

- [ ] uk: Бо kappa не потребує, щоб обидва розмічали ті самі кейси
  en: Because kappa does not need both to label the same cases
- [x] uk: Бо kappa віднімає збіги, які трапилися б випадково
  en: Because kappa discounts the agreement expected by chance alone
- [ ] uk: Бо kappa зважує відповіді досвідченішого анотатора сильніше
  en: Because kappa weights the more experienced annotator's labels higher
- [ ] uk: Бо відсоток збігів не можна порахувати для бінарних міток
  en: Because percent agreement cannot be computed for binary labels

why.uk: Якщо 90% кейсів мають мітку «pass», два анотатори часто збігатимуться навіть навмання. Kappa враховує цей випадковий збіг і показує реальну узгодженість інструкції.
why.en: If 90% of cases are labelled "pass", two annotators will often agree even at random. Kappa accounts for that chance agreement and shows how consistent the guideline really is.

#### 7

uk: Навіщо в eval set для RAG питання, відповіді на які в документах немає?
en: Why does a RAG eval set include questions whose answer is not in the documents?

- [ ] uk: Щоб перевірити, чи retriever повертає рівно k результатів
  en: To check that the retriever returns exactly k results
- [x] uk: Щоб виміряти, чи система чесно відмовляє, а не вигадує
  en: To measure if the system refuses honestly instead of inventing
- [ ] uk: Щоб збільшити розмір набору без додаткової розмітки
  en: To grow the set without any extra labelling
- [ ] uk: Щоб оцінити, наскільки швидко працює reranker на порожніх результатах
  en: To estimate how fast the reranker runs on empty result sets

why.uk: Без негативних питань метрики винагороджують систему, що завжди щось відповідає. Частка коректних відмов на таких питаннях прямо показує схильність до hallucinations, коли retrieval нічого не знайшов.
why.en: Without negative questions the metrics reward a system that always answers something. The rate of correct refusals on such questions directly shows the tendency to hallucinate when retrieval found nothing.

### Quiz: advanced

#### 1

uk: Golden set зібрали рік тому, на ньому місяцями 97%, а користувачі скаржаться все частіше. Що найімовірніше і що робити?
en: The golden set was built a year ago, it has shown 97% for months, yet user complaints keep growing. What is most likely, and what do you do?

- [ ] uk: Модель деградувала; підняти `temperature`, щоб відповіді були різніші
  en: The model has degraded; raise `temperature` to make answers more varied
- [ ] uk: Метрики застарілі; замінити всі перевірки кодом на одну оцінку LLM-judge
  en: The metrics are outdated; replace all code checks with one LLM-judge score
- [x] uk: Набір не відповідає нинішньому трафіку; оновити його з production-даних
  en: The set no longer matches current traffic; refresh it from production data
- [ ] uk: Набору бракує обсягу; догенерувати ще 1000 схожих синтетичних кейсів
  en: The set lacks volume; generate another 1000 similar synthetic cases

why.uk: Високий бал на старому наборі при зростанні скарг означає, що нові типи запитів і помилок у ньому відсутні. Потрібні свіжі приклади з production і повторний error analysis, а не більше схожих кейсів.
why.en: A high score on an old set while complaints grow means new query types and failure modes are missing from it. You need fresh production examples and another error analysis, not more of the same cases.

#### 2

uk: Реальних даних для eval-набору ще мало, і команда хоче синтетичні кейси. Який підхід дає корисніший набір?
en: There is little real data for the eval set yet, and the team wants synthetic cases. Which approach gives a more useful set?

- [x] uk: Комбінувати явні виміри (persona, сценарій, намір) і вручну переглядати згенеровані кейси
  en: Combine explicit dimensions (persona, scenario, intent) and review the generated cases
- [ ] uk: Попросити модель одним запитом згенерувати 500 різноманітних кейсів на всі функції продукту
  en: Ask the model in one request for 500 diverse test cases that cover every product feature
- [ ] uk: Генерувати кейси тією ж моделлю й тим самим prompt, що й у самому продукті, щоб стиль кейсів збігався
  en: Generate cases with the same model and prompt as the product itself so the style of cases matches
- [ ] uk: Взяти публічний benchmark з тієї ж галузі й використати його без змін
  en: Take a public benchmark from the same domain and use it unchanged

why.uk: Один великий запит дає схожі між собою кейси, а генерація тією ж системою, що тестується, приховує її сліпі зони. Явні виміри забезпечують покриття, а ручний перегляд відсіює нереалістичні приклади; публічний benchmark рідко схожий на ваш трафік.
why.en: One big request yields cases that resemble each other, and generating with the very system under test hides its blind spots. Explicit dimensions ensure coverage and manual review filters out unrealistic examples; a public benchmark rarely looks like your traffic.

#### 3

uk: Дві моделі порівнюють на тих самих 300 питаннях. Як правильно оцінити різницю?
en: Two models are compared on the same 300 questions. How should the difference be assessed?

- [ ] uk: Unpaired t-test двох середніх, бо моделі незалежні одна від одної
  en: An unpaired t-test of the two means, because the models are independent
- [ ] uk: Лише порівняти середні: на 300 питаннях інтервали вже не потрібні
  en: Just compare the means: at 300 questions intervals are no longer needed
- [ ] uk: Взяти найкращий з трьох запусків кожної моделі і порівняти їх
  en: Take the best of three runs for each model and compare those
- [x] uk: Парний аналіз різниць по кожному питанню разом з confidence interval
  en: A paired analysis of per-question differences with a confidence interval

why.uk: Питання однакові, тож складність питання впливає на обидві моделі; парні різниці прибирають цю спільну дисперсію і дають вужчий інтервал. Unpaired-тест її ігнорує, а «найкращий з трьох» систематично завищує результат.
why.en: The questions are shared, so question difficulty affects both models; paired differences remove that shared variance and give a narrower interval. An unpaired test ignores it, and "best of three" systematically inflates the result.

#### 4

uk: Відповіді недетерміновані, і бал на тому самому наборі коливається між запусками на 2-3 п.п. Що зробити?
en: Answers are non-deterministic, and the score on the same set moves by 2-3 points between runs. What should you do?

- [ ] uk: Поставити `temperature` = 0 і вважати результати точно відтворюваними
  en: Set `temperature` = 0 and treat results as exactly reproducible
- [x] uk: Генерувати кілька відповідей на кейс і усереднювати, звітуючи розкид
  en: Generate several answers per case and average them, reporting the spread
- [ ] uk: Видалити з набору кейси, результат яких змінюється між запусками
  en: Remove the cases whose result changes between runs from the set
- [ ] uk: Залишати в звіті найкращий запуск, бо він показує можливості моделі
  en: Keep the best run in the report, because it shows what the model can do

why.uk: Кілька семплів на кейс зменшують дисперсію оцінки й показують, наскільки стабільна поведінка. Temperature 0 не гарантує ідентичності, а видалення «нестабільних» кейсів прибирає саме найцікавіші випадки.
why.en: Several samples per case reduce the variance of the estimate and show how stable the behaviour is. Temperature 0 does not guarantee identical output, and removing "unstable" cases removes exactly the most interesting ones.

#### 5

uk: RAG оцінюють лише за end-to-end correctness. Після одночасної зміни chunking і prompt вона впала на 8 пунктів. Чого бракує оцінці?
en: A RAG system is evaluated only by end-to-end correctness. After changing chunking and the prompt together, it fell by 8 points. What is the evaluation missing?

- [ ] uk: Більшого eval set, бо 8 пунктів — це завжди шум
  en: A bigger eval set, because 8 points is always noise
- [ ] uk: Метрик latency, бо якість відповіді залежить від швидкості
  en: Latency metrics, because answer quality depends on response speed
- [x] uk: Окремих метрик retrieval і генерації, щоб локалізувати причину
  en: Separate retrieval and generation metrics to localise the cause
- [ ] uk: Повторного запуску з іншою моделлю-генератором для порівняння
  en: A rerun with a different generator model for comparison

why.uk: End-to-end метрика каже, що стало гірше, але не де. Recall@k і context precision показують якість retrieval, а faithfulness і answer relevance — генерацію за даного контексту; до того ж змінювати дві речі одночасно — погана практика експерименту.
why.en: An end-to-end metric says that things got worse, not where. Recall@k and context precision show retrieval quality, while faithfulness and answer relevance show generation given the context; besides, changing two things at once is poor experimental practice.

## Skill: llm-as-judge

uk: LLM-as-a-judge
en: LLM-as-a-judge
requires: eval-design, prompt-engineering

### Description

uk: Оцінювання виходів іншою моделлю: pointwise, pairwise і reference-based grading, бінарні критерії з critique, rubrics і structured output для вердикту. Відомі bias суддів (position, verbosity, self-preference), калібрування judge за людською розміткою (TPR/TNR на held-out наборі), criteria drift, вартість і версіонування judge.
en: Grading outputs with another model: pointwise, pairwise and reference-based grading, binary criteria with a critique, rubrics and structured output for the verdict. Known judge biases (position, verbosity, self-preference), calibrating a judge against human labels (TPR/TNR on a held-out set), criteria drift, judge cost and versioning.

### Sources

- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv 2306.05685)](https://arxiv.org/abs/2306.05685)
- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment (arXiv 2303.16634)](https://arxiv.org/abs/2303.16634)
- [Who Validates the Validators? (arXiv 2404.12272)](https://arxiv.org/abs/2404.12272)
- [Length-Controlled AlpacaEval (arXiv 2404.04475)](https://arxiv.org/abs/2404.04475)
- [Hamel Husain: Using LLM-as-a-Judge](https://hamel.dev/blog/posts/llm-judge/)
- [OpenAI: Graders](https://developers.openai.com/api/docs/guides/graders)
- [Ragas: Faithfulness](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)

### Tasks

- uk: Написати judge prompt для одного бінарного критерію (наприклад, «відповідь підтримки не обіцяє нічого поза політикою компанії»), що повертає JSON `{critique, pass}`, і прогнати його на 40 прикладах.
  en: Write a judge prompt for one binary criterion (for example, "the support reply promises nothing outside company policy") that returns JSON `{critique, pass}`, and run it on 40 examples.
- uk: Розмітити вручну 100 виходів, поділити їх на dev і test, ітерувати judge prompt лише на dev і звітувати TPR та TNR відносно людей на test.
  en: Label 100 outputs by hand, split them into dev and test, iterate on the judge prompt using dev only, and report TPR and TNR against the human labels on test.
- uk: Виміряти position bias pairwise-судді: оцінити кожну пару в обох порядках, порахувати частку змінених вердиктів і зарахувати лише узгоджені.
  en: Measure the position bias of a pairwise judge: grade every pair in both orders, count the share of flipped verdicts and count only consistent ones.
- uk: Перевірити verbosity bias: додати до правильних відповідей «воду» без нової інформації і порівняти, як часто judge обирає довшу версію.
  en: Check verbosity bias: pad correct answers with filler that adds no information and compare how often the judge picks the longer version.
- uk: Зробити reference-based judge, що порівнює відповідь з еталонною з golden set, і порівняти його узгодженість з людьми з reference-free варіантом.
  en: Build a reference-based judge that compares an answer with the golden-set reference, and compare its agreement with humans against a reference-free variant.
- uk: Скоригувати сирий pass rate від judge на його помилки за виміряними TPR і TNR (`(p + TNR - 1) / (TPR + TNR - 1)`) і додати bootstrap confidence interval.
  en: Correct the raw judge pass rate for judge error using the measured TPR and TNR (`(p + TNR - 1) / (TPR + TNR - 1)`) and add a bootstrap confidence interval.
- uk: Реалізувати faithfulness-judge для RAG: розбити відповідь на окремі твердження й перевірити, чи підтверджує контекст кожне з них; score — частка підтверджених тверджень. Звірити його з людською розміткою 30 відповідей.
  en: Implement a faithfulness judge for RAG: split the answer into individual claims and check whether the context supports each one; the score is the share of supported claims. Compare it with human labels on 30 answers.

### Project

uk: Відкалібрований judge для реального критерію якості: (1) 150+ людських міток з письмовою інструкцією для розмітки, поділені на few-shot, dev і test; (2) judge повертає провалідований structured output з critique і вердиктом, а версія judge prompt і моделі записується з кожною оцінкою; (3) TPR і TNR на test не нижчі за заявлений поріг (наприклад, 0.85) і наведені з confidence intervals; (4) звіт про bias: частка змінених вердиктів при зміні порядку та чутливість до довжини, із застосованими мітигаціями.
en: A calibrated judge for a real quality criterion: (1) 150+ human labels with a written labelling guideline, split into few-shot, dev and test; (2) the judge returns validated structured output with a critique and a verdict, and the judge prompt and model version are stored with every grade; (3) TPR and TNR on test meet a stated threshold (for example, 0.85) and are reported with confidence intervals; (4) a bias report: the share of verdicts that flip when the order changes and the sensitivity to length, with mitigations applied.

### Quiz: basic

#### 1

uk: Pairwise judge частіше обирає ту відповідь, що стоїть першою. Що допомагає найкраще?
en: A pairwise judge picks whichever answer comes first more often. What helps most?

- [x] uk: Оцінювати пару в обох порядках і рахувати лише узгоджені вердикти
  en: Grade the pair in both orders and count only consistent verdicts
- [ ] uk: Підвищити `temperature` судді, щоб його вердикти стали різноманітніші
  en: Raise the judge's `temperature` so the verdicts become more varied
- [ ] uk: Завжди ставити відповідь сильнішої з двох моделей на друге місце в парі
  en: Always put the stronger model's answer in second place in the pair
- [ ] uk: Додати в prompt інструкцію не звертати уваги на порядок
  en: Add an instruction to the prompt to ignore the order

why.uk: Position bias — системна особливість суддів, і сама інструкція її не прибирає. Обмін місцями й зарахування лише стабільних вердиктів нейтралізує вплив порядку.
why.en: Position bias is a systematic trait of judges, and an instruction alone does not remove it. Swapping the order and counting only stable verdicts neutralises the effect of position.

#### 2

uk: Навіщо в output судді поле critique стоїть перед вердиктом?
en: Why does the critique field come before the verdict in the judge's output?

- [ ] uk: Так вимагає structured output у провайдерів
  en: Provider structured output requires that order
- [ ] uk: Так judge витрачає менше output tokens
  en: That way the judge spends fewer output tokens
- [x] uk: Міркування спершу зазвичай покращують вердикт і полегшують debugging
  en: Reasoning first usually improves the verdict and aids debugging
- [ ] uk: Так вердикт стає повністю детермінованим між повторними запусками
  en: That way the verdict becomes fully deterministic across reruns

why.uk: Модель генерує послідовно, тож вердикт після аналізу спирається на цей аналіз. Critique також пояснює людям, чому judge помилився, що потрібно для ітерації над prompt.
why.en: The model generates sequentially, so a verdict after the analysis builds on that analysis. The critique also shows people why the judge was wrong, which is needed to iterate on the prompt.

#### 3

uk: Який критерій краще перевіряти кодом, а не LLM-judge?
en: Which criterion is better checked with code than with an LLM judge?

- [ ] uk: Чи ввічливий тон відповіді клієнту
  en: Whether the reply to a customer is polite
- [x] uk: Чи відповідь відповідає JSON schema
  en: Whether the answer matches the JSON schema
- [ ] uk: Чи відповідь спирається на контекст
  en: Whether the answer relies on the context
- [ ] uk: Чи відповідь повністю закриває питання
  en: Whether the answer fully resolves the question

why.uk: Відповідність schema перевіряється детерміновано, швидко й безкоштовно. Judge потрібен там, де критерій вимагає розуміння змісту.
why.en: Schema conformance can be checked deterministically, quickly and for free. A judge is needed where the criterion requires understanding the content.

#### 4

uk: Який крок найважливіший, перш ніж довіряти оцінкам нового judge?
en: What is the key step before trusting the grades of a new judge?

- [ ] uk: Обрати найбільшу доступну модель як суддю
  en: Pick the largest available model as the judge
- [ ] uk: Переконатися, що judge дає той самий вердикт при повторному запуску
  en: Make sure the judge gives the same verdict when the case is rerun
- [ ] uk: Попросити judge оцінювати власну впевненість у вердикті від 0 до 1
  en: Ask the judge to rate its own confidence in each verdict from 0 to 1
- [x] uk: Виміряти його узгодженість з людськими мітками на held-out наборі
  en: Measure its agreement with human labels on a held-out set

why.uk: Judge — це теж модель, яка помиляється. Лише порівняння з людською розміткою на кейсах, на яких prompt не налаштовували, показує, наскільки його оцінкам можна вірити.
why.en: A judge is also a model that makes mistakes. Only a comparison with human labels on cases the prompt was not tuned on shows how far its grades can be trusted.

#### 5

uk: 95% відповідей проходять критерій. Чому для judge дивляться на TPR і TNR, а не на загальну accuracy?
en: 95% of answers pass the criterion. Why look at a judge's TPR and TNR rather than its overall accuracy?

- [ ] uk: Бо accuracy не можна порахувати для бінарних вердиктів
  en: Because accuracy cannot be computed for binary verdicts
- [x] uk: Бо judge, що завжди каже «pass», уже має 95% accuracy
  en: Because a judge that always says "pass" already has 95% accuracy
- [ ] uk: Бо TPR і TNR не залежать від якості людської розмітки
  en: Because TPR and TNR do not depend on the quality of human labels
- [ ] uk: Бо провайдери повертають TPR і TNR разом із вердиктом
  en: Because providers return TPR and TNR along with the verdict

why.uk: При дисбалансі accuracy майже не реагує на те, чи judge ловить рідкісні провали. TNR показує частку реальних провалів, які judge розпізнав, і саме це важливо для eval.
why.en: With imbalanced classes, accuracy barely reacts to whether the judge catches rare failures. TNR shows the share of real failures the judge recognised, which is what matters for evals.

#### 6

uk: Чому для judge зазвичай радять бінарний pass/fail за окремим критерієм замість шкали 1-10?
en: Why is a binary pass/fail per criterion usually recommended for a judge instead of a 1-10 scale?

- [ ] uk: Бо моделі погано генерують числа понад 5 у структурованому виводі
  en: Because models cannot reliably generate numbers above 5 in structured output
- [ ] uk: Бо шкала 1-10 коштує вдвічі більше output tokens на кожен вердикт
  en: Because a 1-10 scale costs twice as many output tokens per verdict
- [x] uk: Його легше узгодити з людьми й перетворити на рішення
  en: It is easier to align with humans and turn into a decision
- [ ] uk: Бо бінарний вердикт не потребує людської розмітки для калібрування
  en: Because a binary verdict needs no human labels for calibration

why.uk: Різницю між 6 і 7 важко визначити однаково як людям, так і моделям, тож такі оцінки шумні й дрейфують. Бінарний вердикт з чітким визначенням легко калібрувати та агрегувати в частку.
why.en: The difference between 6 and 7 is hard to define consistently for people and models alike, so such scores are noisy and drift. A binary verdict with a clear definition is easy to calibrate and aggregate into a rate.

#### 7

uk: Як faithfulness-judge на кшталт метрики Ragas оцінює відповідь RAG?
en: How does a faithfulness judge such as the Ragas metric grade a RAG answer?

- [ ] uk: Порівнює embedding відповіді з embedding еталонної відповіді
  en: Compares the answer's embedding with the reference answer's embedding
- [x] uk: Ділить відповідь на твердження й перевіряє кожне за контекстом
  en: Splits the answer into claims and checks each against the context
- [ ] uk: Питає модель, наскільки вона впевнена у власній відповіді
  en: Asks the model how confident it is in its own answer
- [ ] uk: Рахує частку слів відповіді, які трапляються в питанні
  en: Counts the share of answer words that appear in the question

why.uk: Faithfulness — це частка тверджень відповіді, які можна вивести з переданого контексту. Схожість з еталоном міряє правильність, а не обґрунтованість, а самооцінка впевненості моделі погано калібрована.
why.en: Faithfulness is the share of the answer's claims that can be inferred from the given context. Similarity to a reference measures correctness, not groundedness, and the model's self-reported confidence is poorly calibrated.

### Quiz: advanced

#### 1

uk: Після заміни моделі судді pass rate зріс з 70% до 85%, хоча продукт не змінювався. Як це трактувати?
en: After switching the judge model, the pass rate rose from 70% to 85% even though the product did not change. How do you interpret this?

- [ ] uk: Нова модель судді точніша, тож продукт насправді кращий, ніж здавалося
  en: The new judge model is more accurate, so the product is better than it seemed
- [ ] uk: Стара модель судді мала сильний position bias, а нова його вже не має
  en: The old judge model had a strong position bias and the new one does not
- [ ] uk: Взяти середнє обох суддів і зробити його новою базовою оцінкою продукту
  en: Take the average of both judges and make it the new baseline score for the product
- [x] uk: Змінився judge: версіонувати, перекалібрувати, не змішувати версії
  en: The judge changed; version it, recalibrate it, never mix versions

why.uk: Judge — частина вимірювального приладу. Нова модель має інші TPR/TNR, тож її треба знову перевірити на людських мітках, а порівнювати можна лише запуски з тією самою версією судді.
why.en: The judge is part of the measuring instrument. A new model has different TPR/TNR, so it must be checked against human labels again, and only runs with the same judge version can be compared.

#### 2

uk: Reference-free judge на довгих контекстах коштує в CI більше, ніж сама генерація. Що змінити першим?
en: A reference-free judge on long contexts costs more in CI than generation itself. What do you change first?

- [x] uk: Спершу дешеві перевірки кодом, judge лише для решти, і менша відкалібрована модель
  en: Cheap code checks first, judge only the rest, with a smaller calibrated model
- [ ] uk: Обрізати контекст для судді до перших 1000 токенів, щоб зменшити вартість input
  en: Truncate the judge's context to the first 1000 tokens to cut input cost
- [ ] uk: Запускати judge лише на кейсах, які пройшли з першої спроби минулого разу
  en: Run the judge only on cases that passed on the first try last time
- [ ] uk: Замінити judge на самооцінку генератора у тому ж запиті
  en: Replace the judge with the generator's self-assessment in the same request

why.uk: Кейси, що провалили перевірки кодом, не потребують судді, а менша модель після калібрування часто достатня для вузького бінарного критерію. Обрізаний контекст ламає перевірку на faithfulness, а самооцінка генератора погано відкалібрована.
why.en: Cases that fail code checks need no judge, and a smaller model is often enough for a narrow binary criterion once calibrated. A truncated context breaks a faithfulness check, and the generator's self-assessment is poorly calibrated.

#### 3

uk: Під час розмітки команда помітила, що розуміння «хорошої відповіді» змінилося за перші 50 кейсів. Що робити?
en: While labelling, the team noticed that its idea of a "good answer" changed over the first 50 cases. What do you do?

- [ ] uk: Ігнорувати це: середнє за всі кейси згладить різницю
  en: Ignore it: the average over all cases will smooth out the difference
- [ ] uk: Видалити перші 50 кейсів і почати набір заново з нуля
  en: Delete the first 50 cases and restart the set from scratch
- [x] uk: Зафіксувати нові критерії в інструкції й переглянути ранні мітки
  en: Write the new criteria into the guideline and revisit the early labels
- [ ] uk: Віддати всю решту розмітки judge, щоб критерії більше не змінювалися
  en: Hand the rest of the labelling to the judge so the criteria stop changing

why.uk: Criteria drift — нормальна частина розмітки: критерії уточнюються, коли бачиш реальні виходи. Важливо зафіксувати їх і привести ранні мітки до узгодженого вигляду, інакше judge калібрується на суперечливих даних.
why.en: Criteria drift is a normal part of labelling: criteria get sharper as you see real outputs. What matters is to write them down and bring early labels in line, otherwise the judge is calibrated on contradictory data.

#### 4

uk: Ви порівнюєте моделі двох вендорів, і judge — модель одного з них. На що зважити?
en: You are comparing models from two vendors, and the judge is a model from one of them. What should you account for?

- [ ] uk: Ні на що: сучасні judge не мають системних уподобань
  en: Nothing: modern judges have no systematic preferences
- [x] uk: Self-preference: судді з кількох родин, звірені з людськими мітками
  en: Self-preference: use judges from several families, checked against humans
- [ ] uk: Лише вартість: judge від вендора дешевший для його моделей
  en: Only cost: a vendor's judge is cheaper for its own models
- [ ] uk: Варто збільшити `max_tokens` судді для відповідей іншого вендора
  en: You should raise the judge's `max_tokens` for the other vendor's answers

why.uk: Судді схильні вище оцінювати відповіді у стилі своєї родини моделей. Кілька суддів різних вендорів і перевірка на людських мітках зменшують цей ефект у порівнянні.
why.en: Judges tend to rate answers in the style of their own model family higher. Several judges from different vendors and a check against human labels reduce this effect in a comparison.

## Skill: eval-pipelines

uk: Eval pipelines і регресійні evals у CI
en: Eval pipelines and regression evals in CI
requires: eval-design, docker-ci, retrieval-quality

### Description

uk: Evals як код: фреймворки (Inspect, promptfoo, OpenAI Evals API, власний runner на pytest), smoke-набір на PR і повний набір за розкладом, пороги та gates, кеш відповідей моделі, бюджет часу й вартості. Версіонування датасетів, prompts, моделей і суддів, збереження результатів кожного запуску з git sha, diff з baseline і відокремлення інфраструктурних помилок від провалених кейсів. Для RAG — автоматичний прогін ground truth з Recall@k, context precision, faithfulness, answer relevance, вартістю й latency на запит, trace для кожного кейсу та порівняння двох версій пайплайна. DeepEval як pytest-подібний фреймворк з готовими метриками для RAG і агентів.
en: Evals as code: frameworks (Inspect, promptfoo, the OpenAI Evals API, a custom pytest-based runner), a smoke set on PRs and a full set on a schedule, thresholds and gates, model response caching, time and cost budgets. Versioning of datasets, prompts, models and judges, storing every run's results with the git sha, diffs against a baseline, and separating infrastructure errors from failed cases. For RAG: an automated run over the ground truth with Recall@k, context precision, faithfulness, answer relevance, cost and latency per query, a trace for every case, and a comparison of two pipeline versions. DeepEval as a pytest-style framework with ready-made metrics for RAG and agents.

### Sources

- [Inspect AI](https://inspect.aisi.org.uk/)
- [Inspect AI: Scorers](https://inspect.aisi.org.uk/scorers.html)
- [promptfoo: CI/CD integration](https://www.promptfoo.dev/docs/integrations/ci-cd/)
- [OpenAI: Evals API](https://developers.openai.com/api/docs/guides/evals)
- [EleutherAI lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)
- [GitHub Actions: Workflow commands (job summaries)](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands)
- [Ragas documentation](https://docs.ragas.io/en/stable/)
- [Langfuse: Datasets](https://langfuse.com/docs/evaluation/dataset-runs/datasets)
- [DeepEval: Getting started](https://deepeval.com/docs/getting-started)

### Tasks

- uk: Описати eval для своєї фічі як Inspect task (dataset, solver, scorer), запустити його з CLI на двох моделях і переглянути логи в `inspect view`.
  en: Define an eval for your feature as an Inspect task (dataset, solver, scorer), run it from the CLI on two models and browse the logs in `inspect view`.
- uk: Додати дисковий кеш відповідей з ключем із хешу моделі, параметрів, відрендереного prompt і input, і показати, що повторний запуск без змін не робить жодного API-виклику.
  en: Add an on-disk response cache keyed by a hash of the model, parameters, rendered prompt and input, and show that a rerun without changes makes no API calls.
- uk: Налаштувати GitHub Actions: smoke-набір (~50 кейсів) на PR, що змінюють prompts, конфіг моделі чи eval-дані (фільтр `paths`), і повний набір щоночі через `schedule`.
  en: Set up GitHub Actions: a smoke set (~50 cases) on PRs that change prompts, model config or eval data (a `paths` filter), and the full set nightly via `schedule`.
- uk: Зберігати результат кожного запуску як JSON з git sha, версіями датасету, prompt, моделі й судді та оцінками по кейсах — як artifact або в PostgreSQL.
  en: Store every run's results as JSON with the git sha, dataset, prompt, model and judge versions and per-case scores, as an artifact or in PostgreSQL.
- uk: Згенерувати diff-звіт PR-запуску проти baseline з `main`: дельти метрик з інтервалами і список кейсів, що перейшли з pass у fail, і вивести його в `$GITHUB_STEP_SUMMARY`.
  en: Generate a diff report of the PR run against the `main` baseline, with metric deltas and intervals and a list of cases that went from pass to fail, and write it to `$GITHUB_STEP_SUMMARY`.
- uk: Додати gate, що валить job при падінні метрики нижче абсолютного порогу або нижче baseline більше ніж на margin шуму, і продемонструвати його навмисно зламаним prompt.
  en: Add a gate that fails the job when a metric drops below an absolute floor or below the baseline by more than the noise margin, and demonstrate it with a deliberately broken prompt.
- uk: Для RAG-пайплайна рахувати в одному прогоні Recall@5 за релевантними джерелами, context precision, faithfulness і answer relevance (Ragas або власні scorers), а також вартість і latency на запит.
  en: For a RAG pipeline compute in one run Recall@5 against the relevant sources, context precision, faithfulness and answer relevance (Ragas or custom scorers), plus cost and latency per query.
- uk: Зберігати trace кожного eval-кейсу (Langfuse або аналог) з id прогону, щоб з будь-якого проваленого кейсу відкривалися retrieval і генерація, і порівняти дві версії RAG (наприклад, dense проти hybrid) на одному dataset пліч-о-пліч.
  en: Store a trace for every eval case (Langfuse or similar) with the run id, so any failed case opens its retrieval and generation, and compare two RAG versions (for example, dense versus hybrid) side by side on the same dataset.
- uk: Описати ті самі RAG-кейси як DeepEval-тести (`LLMTestCase`, `assert_test` з faithfulness і answer relevancy), запустити через `deepeval test run` у CI і порівняти результати й вартість суддівських викликів з Ragas.
  en: Write the same RAG cases as DeepEval tests (`LLMTestCase`, `assert_test` with faithfulness and answer relevancy), run them with `deepeval test run` in CI, and compare the results and the cost of judge calls with Ragas.

### Project

uk: RAG Evaluation Pipeline: (1) версійований dataset зі 100 питань з очікуваними відповідями, релевантними джерелами та негативними питаннями, відповіді на які в документах немає; (2) кожен прогін вимірює Retrieval Recall@5, context precision, faithfulness, answer relevance, частку коректних відмов, вартість запиту й latency, а результати зберігаються з git sha і версіями dataset, prompt, моделі та judge; (3) evaluation запускається автоматично в CI: smoke set на PR, що змінюють prompts, retrieval чи дані, і повний набір щоночі, з кешем відповідей моделі; (4) звіт порівнює дві версії RAG з дельтами метрик і списком кейсів, що зламалися, а gate валить PR, коли зміна retrieval strategy погіршує метрики понад поріг шуму; (5) trace кожного кейсу збережено, а error analysis провалених кейсів класифікує причини (retrieval, chunking, генерація, відмова).
en: A RAG Evaluation Pipeline: (1) a versioned dataset of 100 questions with expected answers, relevant sources and negative questions whose answer is not in the documents; (2) every run measures Retrieval Recall@5, context precision, faithfulness, answer relevance, the rate of correct refusals, cost per query and latency, and results are stored with the git sha and the dataset, prompt, model and judge versions; (3) evaluation runs automatically in CI: a smoke set on PRs that change prompts, retrieval or data, and the full set nightly, with a model response cache; (4) a report compares two RAG versions with metric deltas and a list of cases that broke, and a gate fails the PR when a retrieval strategy change worsens the metrics beyond the noise margin; (5) the trace of every case is stored, and an error analysis of failed cases classifies the causes (retrieval, chunking, generation, refusal).

### Quiz: basic

#### 1

uk: Навіщо кожен результат eval привʼязувати до версій датасету, prompt, моделі та судді?
en: Why tie every eval result to the dataset, prompt, model and judge versions?

- [ ] uk: Щоб провайдер міг повернути кошти за невдалі запуски
  en: So the provider can refund failed runs
- [ ] uk: Щоб CI міг пропускати запуски з однаковими версіями
  en: So CI can skip runs that have identical versions
- [x] uk: Інакше зміну бала неможливо пояснити конкретною причиною
  en: Otherwise a score change cannot be traced to a specific cause
- [ ] uk: Бо фреймворки evals не запускаються без цих полів
  en: Because eval frameworks will not run without these fields

why.uk: Бал може змінитися через новий prompt, нову модель, оновлений датасет чи іншого суддю. Без версій у результаті ці причини не розрізнити, і порівняння запусків втрачає сенс.
why.en: A score can change because of a new prompt, a new model, an updated dataset or a different judge. Without versions in the result these causes cannot be told apart, and comparing runs becomes meaningless.

#### 2

uk: Що має входити в ключ кешу відповідей моделі в eval pipeline?
en: What should the key of the model response cache in an eval pipeline include?

- [x] uk: Модель, усі параметри генерації, відрендерений prompt та input
  en: The model, all generation parameters, the rendered prompt and the input
- [ ] uk: Лише `id` кейсу з golden set, бо він унікальний
  en: Only the golden-set case `id`, because it is unique
- [ ] uk: Лише текст input, щоб кеш спрацьовував якомога частіше між запусками
  en: Only the input text, so the cache hits as often as possible across runs
- [ ] uk: Дата запуску та гілка, щоб кеш оновлювався щодня
  en: The run date and branch, so the cache refreshes daily

why.uk: Якщо в ключі бракує prompt або параметрів, зміна prompt поверне стару відповідь із кешу, і регресія залишиться непоміченою. Повний ключ гарантує, що кеш спрацьовує лише для ідентичного запиту.
why.en: If the key lacks the prompt or parameters, a prompt change will return the old cached answer and the regression will go unnoticed. A full key ensures the cache only hits for an identical request.

#### 3

uk: Повний набір з 2000 кейсів із judge триває 40 хвилин і коштує $30. Як його зазвичай запускають?
en: The full 2000-case set with a judge takes 40 minutes and costs $30. How is it usually run?

- [ ] uk: На кожен push у будь-яку гілку репозиторію
  en: On every push to any branch of the repo
- [x] uk: Smoke-набір на PR, повний — щоночі
  en: A smoke set on PRs, the full set nightly
- [ ] uk: Лише вручну, раз на квартал перед релізом
  en: Only manually, once a quarter before a release
- [ ] uk: Лише після кожного деплою в production
  en: Only after every deployment to production

why.uk: Невеликий репрезентативний набір дає швидкий сигнал на кожну зміну, а повний ловить рідкісні регресії за прийнятну ціну. Запуск лише після деплою чи раз на квартал пропускає регресії до користувачів.
why.en: A small representative set gives a quick signal on every change, while the full set catches rare regressions at an acceptable cost. Running only after deploy or once a quarter lets regressions reach users.

#### 4

uk: Який ключ у `on.pull_request` GitHub Actions дозволяє запускати evals лише коли змінилися файли prompts?
en: Which key under `on.pull_request` in GitHub Actions lets evals run only when prompt files change?

- [ ] `branches`
- [ ] `types`
- [ ] `concurrency`
- [x] `paths`

why.uk: Фільтр `paths` запускає workflow лише тоді, коли PR змінює файли, що відповідають шаблонам. `branches` фільтрує за гілкою, `types` — за типом події PR, а `concurrency` взагалі не є фільтром тригера.
why.en: The `paths` filter runs the workflow only when the PR changes files matching the patterns. `branches` filters by branch, `types` by PR event type, and `concurrency` is not a trigger filter at all.

#### 5

uk: З яких трьох основних частин складається task в Inspect AI?
en: What are the three main parts of a task in Inspect AI?

- [x] uk: Dataset, solver і scorer
  en: Dataset, solver and scorer
- [ ] uk: Model, prompt і metric
  en: Model, prompt and metric
- [ ] uk: Input, output і judge
  en: Input, output and judge
- [ ] uk: Loader, runner і reporter
  en: Loader, runner and reporter

why.uk: Dataset задає кейси, solver описує, як отримати відповідь (prompt, tools, кілька кроків), а scorer оцінює її. Модель передається окремо під час запуску, тож той самий task можна прогнати на різних моделях.
why.en: The dataset defines the cases, the solver describes how to get an answer (prompt, tools, several steps), and the scorer grades it. The model is passed separately at run time, so the same task can run on different models.

#### 6

uk: Eval-job на тому самому коміті то проходить, то падає. Що найімовірніше?
en: An eval job on the same commit sometimes passes and sometimes fails. What is most likely?

- [ ] uk: GitHub Actions відновлює старі файли prompts зі свого кешу залежностей
  en: GitHub Actions restores old prompt files from its dependency cache
- [ ] uk: Набір завеликий, щоб поміститися в памʼять одного CI runner
  en: The set is too large to fit into the memory of a single CI runner
- [ ] uk: Judge не підтримує запуск у Docker
  en: The judge does not support running in Docker
- [x] uk: Недетерміновані відповіді й поріг надто близько до бала
  en: Non-deterministic answers and a threshold too close to the score

why.uk: Бал коливається між запусками, і якщо поріг лежить у межах цього шуму, gate стає flaky. Допомагають кеш, кілька семплів на кейс і поріг з урахуванням шуму.
why.en: The score fluctuates between runs, and if the threshold sits within that noise the gate becomes flaky. A cache, several samples per case and a noise-aware threshold help.

#### 7

uk: Що вимірює context precision у RAG-оцінці?
en: What does context precision measure in RAG evaluation?

- [ ] uk: Чи всі потрібні для відповіді факти є в переданому контексті
  en: Whether all facts needed for the answer are in the given context
- [x] uk: Частку релевантних чанків у контексті з урахуванням їхніх позицій
  en: The share of relevant chunks in the context, weighted by rank
- [ ] uk: Чи твердження відповіді підтверджені переданим контекстом
  en: Whether the answer's claims are backed by the given context
- [ ] uk: Наскільки точно відповідь збігається з еталоном за словами
  en: How closely the answer matches the reference word for word

why.uk: Context precision показує, наскільки контекст вільний від шуму і чи релевантні чанки стоять угорі. Повноту потрібних фактів міряє context recall, а підтвердженість тверджень — faithfulness.
why.en: Context precision shows how free of noise the context is and whether the relevant chunks are at the top. The completeness of needed facts is measured by context recall, and support for the claims by faithfulness.

### Quiz: advanced

#### 1

uk: Gate налаштовано як «падати, якщо accuracy < 90%», а зараз вона 95%. Який ризик?
en: The gate is set to "fail if accuracy < 90%", and accuracy is currently 95%. What is the risk?

- [ ] uk: Ризику немає: поріг із таким запасом гарантує, що якість лишатиметься стабільною
  en: There is no risk: a threshold with that much headroom guarantees stable quality
- [x] uk: Падіння на 4 п.п. пройде непоміченим; порівнювати з baseline і по сегментах
  en: A 4-point drop passes unnoticed; compare with a baseline and per segment
- [ ] uk: Поріг надто суворий і через шум блокуватиме нормальні PR без реальних регресій
  en: The threshold is too strict and will block normal PRs over noise, not real regressions
- [ ] uk: Треба підняти поріг до 95%, щоб він збігався з поточним балом
  en: Raise the threshold to 95% so it matches the current score

why.uk: Абсолютний поріг із великим запасом пропускає суттєві падіння, а поріг на рівні поточного бала буде flaky. Робочий варіант — абсолютна нижня межа плюс порівняння з baseline з `main` з margin шуму та перевірка сегментів.
why.en: An absolute threshold with large headroom lets significant drops through, while a threshold at the current score will be flaky. What works is an absolute floor plus a comparison with the `main` baseline with a noise margin and per-segment checks.

#### 2

uk: Результати evals змістилися без жодної зміни в коді, а конфіг посилається на alias моделі без дати. Що виправити?
en: Eval results shifted without any code change, and the config refers to a model alias without a date. What do you fix?

- [ ] uk: Запускати evals кілька разів, доки результат не повернеться
  en: Run the evals several times until the result returns
- [ ] uk: Перейти на іншого провайдера, у якого моделі не оновлюються
  en: Switch to another provider whose models never get updated
- [ ] uk: Перевести gate в режим попередження, щоб зміни провайдера не блокували PR
  en: Turn the gate into a warning so provider changes do not block PRs
- [x] uk: Закріпити snapshot моделі з датою; оновлення робити PR через evals
  en: Pin a dated model snapshot; do upgrades as a PR that runs the evals

why.uk: Alias може непомітно вказувати на нову версію моделі, тож поведінка змінюється без вашого коміту. Закріплена версія робить зміну моделі явною подією, яка проходить той самий eval gate.
why.en: An alias can silently point to a new model version, so behaviour changes without any commit of yours. A pinned version makes a model change an explicit event that goes through the same eval gate.

#### 3

uk: Golden set містить реальні розмови клієнтів з PII. Де його зберігати для CI?
en: The golden set contains real customer conversations with PII. Where should it live for CI?

- [x] uk: У сховищі з контролем доступу й версіями; у репозиторії — лише посилання й хеш
  en: In access-controlled, versioned storage; the repository holds only a reference and hash
- [ ] uk: У репозиторії поруч із кодом, бо так його найлегше версіонувати разом із prompts
  en: In the repository next to the code, because that is the easiest way to version it with prompts
- [ ] uk: У секретах GitHub Actions як base64-рядок, щоб дані ніколи не потрапили в логи CI
  en: In GitHub Actions secrets as a base64 string, so the data never shows up in the CI logs
- [ ] uk: Лише на ноутбуці eval-інженера, а в CI запускати evals тільки на синтетичних даних
  en: Only on the eval engineer's own laptop, with CI running the evals on synthetic data only

why.uk: PII не має розходитися по клонах репозиторію й артефактах CI. Окреме сховище з доступами та версіями, на яке репозиторій посилається хешем, зберігає відтворюваність без витоку даних; де можливо, PII варто замаскувати ще до потрапляння в набір.
why.en: PII must not spread through repository clones and CI artifacts. A separate store with access control and versions, referenced from the repository by hash, keeps reproducibility without leaking data; where possible, mask PII before it enters the set.

#### 4

uk: Під час повного запуску частина запитів падає з 429, і ці кейси рахуються як провалені. Що змінити?
en: During a full run some requests fail with 429, and those cases are counted as failed. What do you change?

- [ ] uk: Прибрати ліміт паралельності, щоб запуск завершився до скидання rate limit
  en: Remove the concurrency limit so the run finishes before rate limits reset
- [ ] uk: Видалити з набору всі кейси, на яких під час повного запуску виникає 429
  en: Remove from the set every case that hits a 429 at any point during the full run
- [x] uk: Retry з backoff, обмежена паралельність і помилки окремо від fail
  en: Retry with backoff, bounded concurrency and errors kept apart from fails
- [ ] uk: Вважати такі кейси пройденими, щоб тимчасові збої провайдера не блокували PR
  en: Count those cases as passed so temporary provider failures do not block PRs

why.uk: Rate limit — це проблема інфраструктури, а не якості моделі. Якщо змішати помилки з провалами, бал падає без регресії; помилкові кейси треба перезапустити або звітувати окремо, а не рахувати ні як pass, ні як fail.
why.en: A rate limit is an infrastructure problem, not a model quality problem. Mixing errors with failures drops the score without a regression; errored cases should be retried or reported separately, counted neither as pass nor as fail.

## Skill: online-eval

uk: Online evaluation у production
en: Online evaluation in production
requires: eval-design, sql-postgres, llm-as-judge

### Description

uk: Вимірювання якості на живому трафіку: явний і неявний feedback користувачів (оцінки, редагування, regenerate, ескалації), семплінг production-трас для людського review і online judge, бізнесові та guardrail-метрики. A/B-тести для prompts і моделей (одиниця рандомізації, розмір вибірки, sample ratio mismatch, peeking, novelty effect) і повернення production-провалів в офлайн golden set. Оцінка агентів у production за trajectories (вибір tools, зайві кроки, спроби недозволених дій) і human evaluation як еталон для автоматичних оцінок.
en: Measuring quality on live traffic: explicit and implicit user feedback (ratings, edits, regenerations, escalations), sampling production traces for human review and an online judge, business and guardrail metrics. A/B tests for prompts and models (randomisation unit, sample size, sample ratio mismatch, peeking, novelty effect) and feeding production failures back into the offline golden set. Evaluating agents in production by trajectories (tool choice, redundant steps, attempts at unauthorised actions), and human evaluation as the reference for automated grading.

### Sources

- [Langfuse: Evaluation overview](https://langfuse.com/docs/evaluation/overview)
- [Langfuse: User feedback](https://langfuse.com/docs/observability/features/user-feedback)
- [Evan Miller: How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)
- [Always Valid Inference: Bringing Sequential Analysis to A/B Testing (arXiv 1512.04922)](https://arxiv.org/abs/1512.04922)
- [GrowthBook: Statistics overview](https://docs.growthbook.io/statistics/overview)
- [Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference (arXiv 2403.04132)](https://arxiv.org/abs/2403.04132)

### Tasks

- uk: Спроєктувати в PostgreSQL таблиці трас і feedback (trace id, версії prompt і моделі, варіант експерименту, оцінка з коментарем, regenerate, ескалація) і написати запит щоденної частки негативного feedback за версією.
  en: Design PostgreSQL tables for traces and feedback (trace id, prompt and model versions, experiment variant, rating with comment, regenerate, escalation) and write a query for the daily share of negative feedback per version.
- uk: Додати в API оцінку відповіді (thumbs up/down і коментар), привʼязану до trace id, і порахувати покриття — частку відповідей, що отримали хоч якийсь feedback.
  en: Add answer rating (thumbs up/down and a comment) to the API, linked to the trace id, and compute coverage: the share of answers that received any feedback at all.
- uk: Реалізувати щоденний семплінг у чергу review: випадкові N трас плюс усі з негативним feedback і всі, де спрацював guardrail, без дублікатів.
  en: Implement daily sampling into a review queue: N random traces plus all with negative feedback and all where a guardrail fired, without duplicates.
- uk: Запускати відкалібрований judge асинхронно на вибірці production-трас і будувати щоденний pass rate за версією prompt з алертом при падінні нижче порогу.
  en: Run a calibrated judge asynchronously on sampled production traces and chart the daily pass rate per prompt version, with an alert when it falls below a threshold.
- uk: До запуску описати A/B-тест зміни prompt: основна метрика, guardrail-метрики (latency, вартість, частка скарг), одиниця рандомізації, розмір вибірки з power analysis і тривалість.
  en: Before launch, write up an A/B test of a prompt change: the primary metric, guardrail metrics (latency, cost, complaint rate), the randomisation unit, the sample size from a power analysis, and the duration.
- uk: Реалізувати детерміноване призначення варіанта через хеш `user_id` і назви експерименту та перевірку sample ratio mismatch тестом chi-square на кількостях у групах.
  en: Implement deterministic variant assignment from a hash of `user_id` and the experiment name, and a sample ratio mismatch check with a chi-square test on the group counts.
- uk: Оцінювати trajectories агента на вибірці production traces: правильність вибору tools, зайві кроки, повторні виклики й спроби дій без дозволу; порахувати частку проблемних runs для кожної версії агента.
  en: Evaluate agent trajectories on a sample of production traces: correct tool choice, redundant steps, repeated calls and attempts at unauthorised actions; compute the share of problematic runs per agent version.

### Project

uk: Цикл online evaluation для розгорнутої LLM-фічі: (1) кожна відповідь логується в PostgreSQL з trace id, версіями та варіантом, і до неї привʼязано явний та неявний feedback; (2) щоденний job семплює траси (випадкові та з негативним feedback) у чергу review і проганяє на них відкалібрований judge, а дашборд показує pass rate за версіями; (3) проведено A/B-тест двох prompts із заздалегідь зафіксованими метриками, перевіркою SRM і письмовим висновком з confidence intervals; (4) переглянуті production-провали експортуються в офлайн golden set з новою версією набору.
en: An online evaluation loop for a deployed LLM feature: (1) every answer is logged in PostgreSQL with a trace id, versions and variant, and explicit and implicit feedback are linked to it; (2) a daily job samples traces (random and with negative feedback) into a review queue and runs the calibrated judge on them, and a dashboard shows the pass rate per version; (3) an A/B test of two prompts is run with pre-registered metrics, an SRM check and a written conclusion with confidence intervals; (4) reviewed production failures are exported into the offline golden set with a new dataset version.

### Quiz: basic

#### 1

uk: Частка thumbs down — 2%. Чому це не можна вважати мірою якості саму по собі?
en: The thumbs-down rate is 2%. Why can it not be treated as a quality measure on its own?

- [ ] uk: Бо thumbs down не можна привʼязати до конкретної відповіді
  en: Because a thumbs down cannot be linked to a specific answer
- [ ] uk: Бо користувачі ставлять оцінки лише правильним відповідям
  en: Because users only rate answers that were correct
- [ ] uk: Бо 2% — завжди в межах статистичної похибки
  en: Because 2% is always within the statistical error
- [x] uk: Бо оцінки ставить мала й нерепрезентативна частка людей
  en: Because a small, unrepresentative share of people leave ratings

why.uk: Більшість користувачів нічого не оцінює, а ті, хто оцінює, відрізняються від решти. Явний feedback корисний як сигнал і джерело кейсів, але частку якісних відповідей оцінюють на випадковій вибірці.
why.en: Most users rate nothing, and those who do differ from the rest. Explicit feedback is useful as a signal and a source of cases, but the share of good answers is estimated on a random sample.

#### 2

uk: Яку одиницю рандомізації обрати для A/B-тесту prompt у чат-асистенті?
en: Which randomisation unit should you pick for a prompt A/B test in a chat assistant?

- [ ] uk: Окремий запит, щоб швидше набрати вибірку
  en: The individual request, to collect the sample faster
- [x] uk: Користувача, щоб досвід був послідовним
  en: The user, so the experience stays consistent
- [ ] uk: День тижня, щоб варіанти чергувались
  en: The day of the week, so variants alternate daily
- [ ] uk: Сервер, на який потрапив запит
  en: The server that handled the request

why.uk: Якщо варіант змінюється між запитами, той самий користувач бачить обидві поведінки, а спостереження стають залежними. Призначення на рівні користувача (чи розмови) дає послідовний досвід і коректну статистику.
why.en: If the variant changes between requests, one user sees both behaviours and observations become dependent. Assignment at the user (or conversation) level gives a consistent experience and valid statistics.

#### 3

uk: Планували розподіл 50/50, а отримали 104 000 і 96 000 користувачів. Що це означає?
en: You planned a 50/50 split but got 104,000 and 96,000 users. What does this mean?

- [x] uk: Sample ratio mismatch: є баг у призначенні чи логуванні
  en: Sample ratio mismatch: there is a bug in assignment or logging
- [ ] uk: Нормальний шум, на таких обсягах він очікуваний
  en: Normal noise, which is expected at such volumes
- [ ] uk: Варіант з більшою групою виграв, бо його обирають частіше
  en: The variant with the larger group won because it is chosen more often
- [ ] uk: Треба зменшити більшу групу до розміру меншої і аналізувати
  en: Trim the larger group down to the smaller one and analyse

why.uk: При 200 000 користувачів стандартне відхилення розміру групи — близько 224, тож відхилення на 4000 — це майже 18 стандартних відхилень, тож випадковістю воно не пояснюється. Результатам не можна довіряти, доки не знайдено причину.
why.en: With 200,000 users the standard deviation of a group's size is about 224, so a deviation of 4,000 is almost 18 standard deviations, so chance cannot explain it. The results cannot be trusted until the cause is found.

#### 4

uk: Аналітик щодня дивиться p-value і зупиняє тест, щойно p < 0.05. Що не так?
en: An analyst checks the p-value daily and stops the test as soon as p < 0.05. What is wrong?

- [ ] uk: Нічого: рання зупинка економить трафік без втрат
  en: Nothing: stopping early saves traffic at no cost
- [ ] uk: P-value можна дивитися лише раз на тиждень
  en: The p-value may only be checked once a week
- [x] uk: Частка хибнопозитивних висновків суттєво зростає
  en: The false positive rate grows substantially
- [ ] uk: Тест втрачає здатність знайти справжній ефект
  en: The test loses the ability to detect a real effect

why.uk: Кожен перегляд — ще одна нагода випадково перетнути поріг, тож реальна частка хибних «перемог» стає значно більшою за 5%. Потрібен фіксований розмір вибірки або методи послідовного аналізу.
why.en: Every look is another chance to cross the threshold by accident, so the real share of false "wins" becomes much larger than 5%. You need a fixed sample size or sequential testing methods.

#### 5

uk: Що з цього є неявним (implicit) сигналом якості відповіді?
en: Which of these is an implicit signal of answer quality?

- [ ] uk: Користувач поставив thumbs down
  en: The user gave a thumbs down
- [ ] uk: Користувач написав скаргу в підтримку
  en: The user wrote a complaint to support
- [ ] uk: Користувач заповнив опитування після сесії
  en: The user filled in a post-session survey
- [x] uk: Користувач натиснув regenerate
  en: The user clicked regenerate

why.uk: Неявні сигнали — це дії, які користувач робить у звичайному сценарії без наміру оцінити відповідь: regenerate, редагування, копіювання, відмова від сесії. Оцінки, скарги й опитування — явний feedback.
why.en: Implicit signals are actions the user takes in the normal flow without intending to rate the answer: regenerate, edits, copying, abandoning the session. Ratings, complaints and surveys are explicit feedback.

#### 6

uk: Навіщо в чергу review додавати випадкові траси, а не лише ті, що мають негативний feedback?
en: Why add random traces to the review queue, not only those with negative feedback?

- [x] uk: Щоб оцінити загальну частку проблем і знайти тихі провали
  en: To estimate the overall failure rate and find silent failures
- [ ] uk: Щоб рецензенти не втомлювалися, бачачи в черзі самі лише проблеми
  en: So reviewers do not get tired of seeing nothing but problems in the queue
- [ ] uk: Щоб зменшити обсяг даних трас, які потрібно довго зберігати
  en: To reduce the amount of trace data that has to be stored long term
- [ ] uk: Бо негативний feedback не можна показувати рецензентам через приватність
  en: Because negative feedback cannot be shown to reviewers for privacy reasons

why.uk: Негативний feedback показує лише ті проблеми, які користувач помітив і про які повідомив. Випадкова вибірка дає незміщену оцінку якості й виявляє помилки, яких користувачі не помітили, наприклад вигадані факти.
why.en: Negative feedback shows only problems the user noticed and reported. A random sample gives an unbiased quality estimate and reveals errors users did not notice, such as made-up facts.

#### 7

uk: Навіщо оцінювати trajectory агента, а не лише фінальну відповідь?
en: Why evaluate an agent's trajectory and not only its final answer?

- [ ] uk: Бо фінальну відповідь агента неможливо оцінити автоматично
  en: Because an agent's final answer cannot be evaluated automatically
- [x] uk: Правильна відповідь може приховувати зайві чи небезпечні кроки
  en: A correct answer can hide redundant or unsafe steps
- [ ] uk: Бо trajectory коротша за відповідь і дешевша для judge
  en: Because the trajectory is shorter than the answer and cheaper to judge
- [ ] uk: Бо користувачі оцінюють лише кількість кроків агента
  en: Because users rate only the number of steps an agent took

why.uk: Агент може дійти до правильного результату через десять зайвих викликів, повторний платіж чи спробу дії без підтвердження. Оцінка trajectory ловить такі проблеми вартості й безпеки, яких не видно у фінальному тексті.
why.en: An agent can reach the right result through ten redundant calls, a duplicate payment or an attempt at an action without approval. Trajectory evaluation catches such cost and safety problems that are invisible in the final text.

### Quiz: advanced

#### 1

uk: Pass rate online judge на production-вибірці за ніч упав з 92% до 85%, деплоїв не було. Що перевірити першим?
en: The online judge's pass rate on the production sample fell from 92% to 85% overnight, with no deploys. What do you check first?

- [ ] uk: Одразу відкотити prompt на попередню версію про всяк випадок, ще до аналізу
  en: Roll the prompt back to the previous version straight away, before any analysis
- [ ] uk: Підняти поріг алерту, бо онлайн-метрики завжди шумні
  en: Raise the alert threshold, because online metrics are always noisy
- [x] uk: Розбити падіння за сегментами входів і звірити версії моделі й залежностей
  en: Break the drop down by input segment and check model and dependency versions
- [ ] uk: Перенавчити judge на свіжих даних, бо він, мабуть, застарів
  en: Retrain the judge on fresh data, because it has probably gone stale

why.uk: Без деплою типові причини — зміна вхідного трафіку (новий клієнт, мова, тип запитів), тихе оновлення моделі в провайдера або зміна upstream-даних. Розбивка за сегментами та звірка версій показує причину раніше, ніж відкат наосліп.
why.en: With no deploy, typical causes are a shift in incoming traffic (a new customer, language or query type), a silent model update at the provider, or a change in upstream data. A segment breakdown and a version check reveal the cause sooner than a blind rollback.

#### 2

uk: Новий prompt підвищив частку thumbs up, але вартість зросла на 40%, а p95 latency — на секунду. Як ухвалити рішення?
en: A new prompt raised the thumbs-up rate, but cost went up 40% and p95 latency by a second. How do you decide?

- [ ] uk: Випускати: основна метрика виграла, а вартість і latency — лише вторинні деталі
  en: Ship it: the primary metric won, and cost and latency are just secondary details
- [x] uk: Порівняти із заздалегідь заданими guardrail-межами та цінністю приросту
  en: Compare against pre-agreed guardrail limits and the value of the gain
- [ ] uk: Відкинути: будь-яке погіршення guardrail-метрики автоматично блокує реліз
  en: Reject it: any degradation of a guardrail metric automatically blocks the release
- [ ] uk: Продовжити тест, доки вартість і latency не стануть кращими
  en: Keep the test running until cost and latency improve

why.uk: Guardrail-метрики і допустимі межі фіксують до запуску, щоб рішення не підганялося під результат. Тоді компроміс між якістю, вартістю та latency оцінюється за наперед узгодженими правилами, а не за враженням.
why.en: Guardrail metrics and acceptable limits are fixed before launch so the decision is not fitted to the result. The trade-off between quality, cost and latency is then judged by rules agreed in advance rather than by impression.

#### 3

uk: Фіча має 200 розмов на день, і A/B-тест для невеликої різниці в якості тривав би місяцями. Яка альтернатива найкраща?
en: A feature has 200 conversations a day, and an A/B test for a small quality difference would take months. What is the best alternative?

- [ ] uk: Запустити A/B лише на тиждень і прийняти результат з порогом p < 0.2
  en: Run the A/B test for just one week and accept any result with p < 0.2
- [ ] uk: Випустити новий варіант усім користувачам і порівняти з попереднім місяцем
  en: Ship the new variant to all users and compare with the previous month's numbers
- [ ] uk: Обрати варіант, який більше сподобався команді на демо
  en: Pick the variant the team liked more in the demo
- [x] uk: Прогнати вибірку production-входів через обидва і порівняти попарно
  en: Replay a sample of production inputs through both and compare pairwise

why.uk: Replay тих самих реальних входів через обидва варіанти дає парне порівняння (відкаліброваним judge або людьми) і потребує набагато менше даних. Порівняння «до/після» змішує ефект зі змінами трафіку, а послаблений поріг значущості дає багато хибних висновків.
why.en: Replaying the same real inputs through both variants gives a paired comparison (by a calibrated judge or by people) and needs far less data. A before/after comparison mixes the effect with traffic changes, and a relaxed significance threshold produces many false conclusions.

#### 4

uk: Нова поведінка асистента в перші дні дала великий приріст engagement, який потім поступово зник. Що найімовірніше?
en: New assistant behaviour gave a large engagement lift in the first days, which then gradually faded. What is most likely?

- [x] uk: Novelty effect; тест вести довше й аналізувати за когортами в часі
  en: A novelty effect; run the test longer and analyse it by cohort over time
- [ ] uk: Модель провайдера деградувала, тож треба перейти на інший snapshot
  en: The provider's model degraded, so switch to another snapshot
- [ ] uk: Sample ratio mismatch, тому результати першого тижня слід відкинути
  en: Sample ratio mismatch, so the first week's results should be discarded
- [ ] uk: Peeking завищив ефект, тому треба перерахувати p-value за весь період
  en: Peeking inflated the effect, so recompute the p-value over the whole period

why.uk: Помітна зміна інтерфейсу чи поведінки спершу привертає увагу, і цей ефект слабне, коли користувачі звикають. Довший тест і розбивка за часом від першого контакту показують сталий ефект.
why.en: A visible change in interface or behaviour attracts attention at first, and that effect fades as users get used to it. A longer test and a breakdown by time since first exposure show the lasting effect.
