"""Interface strings. Content (skill tree, portfolio) is bilingual in the database."""

from __future__ import annotations

LANGUAGES = ("uk", "en")
DEFAULT_LANGUAGE = "uk"

STRINGS: dict[str, dict[str, str]] = {
    "app.title": {"uk": "AI Engineer Learning Tracker", "en": "AI Engineer Learning Tracker"},
    "app.subtitle": {
        "uk": "Від Senior Ruby Backend до AI Engineer: "
        "рівні вмінь підтверджуються виконаною роботою.",
        "en": "From Senior Ruby Backend to AI Engineer: skill levels are backed by completed work.",
    },
    "nav.dashboard": {"uk": "Огляд", "en": "Dashboard"},
    "nav.tree": {"uk": "Дерево вмінь", "en": "Skill tree"},
    "nav.portfolio": {"uk": "Портфоліо", "en": "Portfolio"},
    "nav.journal": {"uk": "Журнал", "en": "Journal"},
    "stat.skills": {"uk": "Вміння з рівнем", "en": "Skills with a level"},
    "stat.levels": {"uk": "Рівні вмінь", "en": "Skill levels"},
    "stat.streak": {"uk": "Серія днів", "en": "Day streak"},
    "stat.longest": {"uk": "найдовша", "en": "longest"},
    "stat.portfolio": {"uk": "Портфоліо", "en": "Portfolio"},
    "stat.this_week": {"uk": "Цього тижня", "en": "This week"},
    "stat.last_week": {"uk": "минулого", "en": "last week"},
    "dashboard.main": {"uk": "Основний напрям", "en": "Main direction"},
    "dashboard.main_hint": {
        "uk": "Змінити можна в списку напрямів нижче.",
        "en": "Change it in the list of directions below.",
    },
    "dashboard.make_main": {"uk": "Зробити основним", "en": "Make main"},
    "dashboard.next_skills": {"uk": "За що взятись", "en": "What to take up next"},
    "dashboard.next_skills_hint": {
        "uk": "Вміння поза основним напрямом на будь-якому рівні: спершу ті, що в роботі, "
        "потім нові, де всі пререквізити вже на рівні 2 або вище.",
        "en": "Skills outside the main direction at any level: those in progress first, "
        "then new ones whose prerequisites are all at level 2 or higher.",
    },
    "dashboard.next_steps": {"uk": "Що можна підтвердити", "en": "Evidence to add next"},
    "dashboard.next_steps_hint": {
        "uk": "Вміння основного напряму: наступний крок у тих, що в роботі, "
        "або базовий квіз доступного нового.",
        "en": "Skills of the main direction: the next step of those in progress, "
        "or the basic quiz of an available new one.",
    },
    "dashboard.nothing": {"uk": "Поки нічого.", "en": "Nothing yet."},
    "dashboard.projects": {"uk": "Проєкти портфоліо", "en": "Portfolio projects"},
    "dashboard.projects_unlocked": {"uk": "Можна брати в роботу", "en": "Ready to start"},
    "dashboard.projects_none_unlocked": {
        "uk": "Поки жоден: підніми навички, яких бракує.",
        "en": "None yet: raise the missing skills.",
    },
    "dashboard.projects_closest": {
        "uk": "Найближчі до розблокування",
        "en": "Closest to unlocking",
    },
    "dashboard.recent": {"uk": "Останнє в журналі", "en": "Latest in the journal"},
    "portfolio.title": {"uk": "Портфоліо", "en": "Portfolio"},
    "portfolio.hint": {
        "uk": "Проєкт розблоковано, коли кожна його навичка досягла потрібного рівня. "
        "Він у роботі з першої виконаної вимоги або доданого репозиторію і завершений, "
        "коли виконано всі вимоги й додано посилання на репозиторій.",
        "en": "A project is unlocked when each of its skills reaches the level it needs. "
        "It is in progress from the first requirement done or the repository linked, and "
        "complete when every requirement is done and the repository is linked.",
    },
    "portfolio.status.blocked": {"uk": "Заблоковано", "en": "Locked"},
    "portfolio.status.unlocked": {"uk": "Розблоковано", "en": "Unlocked"},
    "portfolio.status.in_progress": {"uk": "В роботі", "en": "In progress"},
    "portfolio.status.done": {"uk": "Завершено", "en": "Complete"},
    "portfolio.need_hint": {"uk": "Поточний рівень / потрібний", "en": "Current level / needed"},
    "portfolio.requirements": {"uk": "Вимоги", "en": "Requirements"},
    "portfolio.common": {"uk": "Спільні вимоги", "en": "Common requirements"},
    "portfolio.skills": {"uk": "Вміння", "en": "Skills"},
    "portfolio.repo": {"uk": "Репозиторій", "en": "Repository"},
    "portfolio.job": {"uk": "Пошук роботи", "en": "Job search"},
    "portfolio.projects_done": {"uk": "проєктів завершено", "en": "projects complete"},
    "portfolio.empty": {
        "uk": "Портфоліо ще не завантажене: запусти `tracker import`.",
        "en": "The portfolio is not loaded yet: run `tracker import`.",
    },
    "journal.title": {"uk": "Журнал", "en": "Journal"},
    "journal.activity": {"uk": "Активність", "en": "Activity"},
    "journal.heatmap_hint": {
        "uk": "Виконана робота й нотатки за день.",
        "en": "Work done and notes per day.",
    },
    "journal.active_days": {"uk": "Активних днів за 30", "en": "Active days of 30"},
    "journal.tasks_30": {"uk": "Задач за 30 днів", "en": "Tasks in 30 days"},
    "journal.levels_30": {"uk": "Рівнів за 30 днів", "en": "Levels in 30 days"},
    "journal.quizzes": {"uk": "Квізів пройдено", "en": "Quizzes passed"},
    "journal.quiz_average": {"uk": "середній бал", "en": "average score"},
    "journal.top": {
        "uk": "Найактивніші напрями за 30 днів",
        "en": "Most active directions in 30 days",
    },
    "journal.feed": {"uk": "Стрічка", "en": "Feed"},
    "journal.new_note": {"uk": "Нова нотатка", "en": "New note"},
    "journal.note_hint": {
        "uk": "Markdown. Що вивчив, що було складно, що вже можеш сам, "
        "питання на потім, посилання на PR.",
        "en": "Markdown. What you learned, what was hard, what you can now do alone, "
        "open questions, PR links.",
    },
    "journal.note_skills": {"uk": "Вміння (необовʼязково)", "en": "Skills (optional)"},
    "journal.add": {"uk": "Додати", "en": "Add"},
    "journal.edit": {"uk": "Редагувати", "en": "Edit"},
    "journal.delete": {"uk": "Видалити", "en": "Delete"},
    "journal.delete_confirm": {"uk": "Точно видалити?", "en": "Delete for sure?"},
    "journal.empty": {"uk": "Журнал порожній.", "en": "The journal is empty."},
    "act.skill_task.on": {"uk": "Задачу виконано", "en": "Task done"},
    "act.skill_task.off": {"uk": "Задачу знято", "en": "Task unchecked"},
    "act.quiz": {"uk": "Квіз", "en": "Quiz"},
    "act.project.on": {"uk": "Проєкт виконано", "en": "Project done"},
    "act.project.off": {"uk": "Проєкт знято", "en": "Project unmarked"},
    "act.explanation": {"uk": "Пояснення збережено", "en": "Explanation saved"},
    "act.level": {"uk": "Рівень", "en": "Level"},
    "act.portfolio_item.on": {"uk": "Вимогу виконано", "en": "Requirement done"},
    "act.portfolio_item.off": {"uk": "Вимогу знято", "en": "Requirement unchecked"},
    "act.portfolio_repo": {"uk": "Репозиторій", "en": "Repository"},
    "act.note": {"uk": "Нотатка", "en": "Note"},
    "tree.title": {"uk": "Дерево вмінь", "en": "Skill tree"},
    "tree.ranking": {"uk": "Готовність за напрямами", "en": "Readiness by direction"},
    "tree.ranking_hint": {
        "uk": "Частка цільових рівнів Middle та Senior, підтверджених виконаною роботою.",
        "en": "Share of the Middle and Senior target levels backed by completed work.",
    },
    "tree.direction": {"uk": "Напрям", "en": "Direction"},
    "tree.overview": {"uk": "Усі вміння", "en": "All skills"},
    "tree.available": {"uk": "можна вчити зараз", "en": "can learn now"},
    "tree.locked": {
        "uk": "заблоковано: передумови ще нижче L2",
        "en": "locked: prerequisites still below L2",
    },
    "tree.needs": {"uk": "спершу підтягни до", "en": "first bring to"},
    "tree.graph_hint": {
        "uk": "Стрілки ведуть від потрібного вміння до того, що на ньому будується. "
        "Наведи на вузол, щоб підсвітити його зв'язки; натисни, щоб відкрити.",
        "en": "Arrows lead from a prerequisite to the skill built on it. "
        "Hover a node to highlight its links; click to open it.",
    },
    "tree.legend": {"uk": "Рівні", "en": "Levels"},
    "tree.middle_met": {"uk": "ціль Middle досягнута", "en": "Middle target met"},
    "tree.senior_met": {"uk": "ціль Senior досягнута", "en": "Senior target met"},
    "tree.all": {"uk": "Усі напрями", "en": "All directions"},
    "tree.skills": {"uk": "Вміння напряму", "en": "Skills of the direction"},
    "tree.empty": {
        "uk": "Дерево ще не завантажене: запусти `tracker import`.",
        "en": "The tree is not loaded yet: run `tracker import`.",
    },
    "level.0": {"uk": "Не знаю", "en": "Don't know"},
    "level.1": {"uk": "Розумію теоретично", "en": "Understand the theory"},
    "level.2": {
        "uk": "Можу реалізувати за документацією",
        "en": "Can implement following the docs",
    },
    "level.3": {"uk": "Можу реалізувати самостійно", "en": "Can implement independently"},
    "level.4": {
        "uk": "Можу пояснити архітектуру, trade-offs та production limitations",
        "en": "Can explain architecture, trade-offs and production limitations",
    },
    "step.basic_quiz": {"uk": "Пройти базовий квіз", "en": "Pass the basic quiz"},
    "step.tasks": {
        "uk": "Виконати всі практичні задачі (опційні не обовʼязкові)",
        "en": "Complete every practice task (optional ones are not required)",
    },
    "step.project": {
        "uk": "Зробити проєкт і додати посилання на код",
        "en": "Build the project and link the code",
    },
    "step.advanced": {
        "uk": "Пройти квіз на trade-offs і написати пояснення",
        "en": "Pass the trade-offs quiz and write the explanation",
    },
    "step.max": {"uk": "Максимальний рівень", "en": "Top level"},
    "step.passed": {"uk": "Пройдено", "en": "Done"},
    "step.current": {"uk": "Наступний крок", "en": "Up next"},
    "skill.skill": {"uk": "Вміння", "en": "Skill"},
    "skill.level": {"uk": "Рівень", "en": "Level"},
    "skill.next": {"uk": "Наступний крок", "en": "Next step"},
    "skill.description": {"uk": "Опис", "en": "Description"},
    "skill.sources": {"uk": "Джерела", "en": "Sources"},
    "skill.requires": {"uk": "Спирається на", "en": "Builds on"},
    "skill.used_in": {"uk": "Цілі в напрямах", "en": "Targets in directions"},
    "skill.ladder": {"uk": "Шлях до рівня 4", "en": "Path to level 4"},
    "skill.tasks": {"uk": "Практичні задачі", "en": "Practice tasks"},
    "skill.project": {"uk": "Проєкт", "en": "Project"},
    "skill.project_url": {
        "uk": "Посилання на код (repo або PR)",
        "en": "Link to the code (repo or PR)",
    },
    "skill.exercise": {"uk": "Заготовка в репо з вправами", "en": "Starter in the exercises repo"},
    "skill.project_done": {"uk": "Позначити виконаним", "en": "Mark as done"},
    "skill.project_undo": {"uk": "Скасувати виконання", "en": "Mark as not done"},
    "skill.project_done_at": {"uk": "Виконано", "en": "Done"},
    "skill.explanation": {
        "uk": "Пояснення архітектури та trade-offs",
        "en": "Explanation of the architecture and trade-offs",
    },
    "skill.explanation_hint": {
        "uk": "Markdown, щонайменше {n} символів: як би ти спроєктував рішення, які "
        "trade-offs і production limitations бачиш. Порожній текст видаляє пояснення.",
        "en": "Markdown, at least {n} characters: how you would design the solution and "
        "which trade-offs and production limitations you see. Empty text deletes it.",
    },
    "skill.chars": {"uk": "символів", "en": "characters"},
    "skill.best": {"uk": "Найкращий результат", "en": "Best score"},
    "skill.no_attempts": {"uk": "Ще не проходив", "en": "Not taken yet"},
    "skill.start_quiz": {"uk": "Пройти квіз", "en": "Take the quiz"},
    "skill.attempts": {"uk": "Спроби", "en": "Attempts"},
    "quiz.basic": {"uk": "Базовий квіз", "en": "Basic quiz"},
    "quiz.advanced": {"uk": "Квіз на trade-offs", "en": "Trade-offs quiz"},
    "quiz.hint": {
        "uk": "{n} випадкових питань із {m}; питання й варіанти щоразу перемішуються. "
        "Прохідний бал — {p}%.",
        "en": "{n} random questions out of {m}; questions and options are shuffled every time. "
        "The pass mark is {p}%.",
    },
    "quiz.keys": {
        "uk": "Клавіші: 1–9 і 0 — перейти до питання, ← → — попереднє й наступне, "
        "A B C D — відповідь.",
        "en": "Keys: 1–9 and 0 go to a question, ← → to the previous and next one, "
        "A B C D pick an answer.",
    },
    "quiz.questions": {"uk": "Питання", "en": "Questions"},
    "quiz.prev": {"uk": "Попереднє", "en": "Previous"},
    "quiz.next": {"uk": "Наступне", "en": "Next"},
    "quiz.submit": {"uk": "Перевірити всі", "en": "Check all answers"},
    "quiz.passed": {"uk": "Квіз пройдено", "en": "Quiz passed"},
    "quiz.failed": {"uk": "Не пройдено, потрібно {p}%", "en": "Not passed, {p}% needed"},
    "quiz.again": {"uk": "Пройти ще раз", "en": "Try again"},
    "quiz.back": {"uk": "До вміння", "en": "Back to the skill"},
    "quiz.answer_all": {"uk": "Дай відповідь на всі питання.", "en": "Answer every question."},
    "common.save": {"uk": "Зберегти", "en": "Save"},
    "common.cancel": {"uk": "Скасувати", "en": "Cancel"},
    "common.save_failed": {"uk": "Не вдалося зберегти", "en": "Could not save"},
    "common.saved": {"uk": "Збережено", "en": "Saved"},
    "hint.paid_api": {
        "uk": "Часто можна обійтися локальною моделлю через Ollama (OpenAI-сумісний API на "
        "localhost:11434/v1) безкоштовно. Задачі про можливості конкретного провайдера "
        "(prompt caching, Batch API, Citations, Realtime, web search) потребують саме його.",
        "en": "A local model through Ollama (an OpenAI-compatible API at localhost:11434/v1) "
        "often works for free. Tasks about a specific provider's features (prompt caching, "
        "Batch API, Citations, Realtime, web search) need that provider.",
    },
    "common.language": {"uk": "English", "en": "Українська"},
}


def translate(key: str, lang: str) -> str:
    entry = STRINGS.get(key)
    if entry is None:
        return key
    return entry.get(lang) or entry[DEFAULT_LANGUAGE]


def pick(value: dict[str, str] | None, lang: str) -> str:
    """The text of a bilingual content value ({"uk": ..., "en": ...}) in lang."""
    if not value:
        return ""
    return value.get(lang) or value.get(DEFAULT_LANGUAGE) or ""
