"""Interface strings. The roadmap content stays in Ukrainian; the skill tree is bilingual."""

from __future__ import annotations

LANGUAGES = ("uk", "en")
DEFAULT_LANGUAGE = "uk"

STRINGS: dict[str, dict[str, str]] = {
    "nav.dashboard": {"uk": "Огляд", "en": "Dashboard"},
    "nav.plan": {"uk": "План", "en": "Plan"},
    "nav.tree": {"uk": "Дерево вмінь", "en": "Skill tree"},
    "nav.reference": {"uk": "Довідник", "en": "Reference"},
    "status.Not started": {"uk": "Не почато", "en": "Not started"},
    "status.In progress": {"uk": "У роботі", "en": "In progress"},
    "status.Blocked": {"uk": "Заблоковано", "en": "Blocked"},
    "status.Done": {"uk": "Виконано", "en": "Done"},
    "stat.weeks": {"uk": "Завершено тижнів", "en": "Weeks done"},
    "stat.tasks": {"uk": "Задачі плану", "en": "Plan tasks"},
    "stat.current_week": {"uk": "Поточний тиждень", "en": "Current week"},
    "stat.projects": {"uk": "Практичні проєкти", "en": "Practical projects"},
    "stat.stage": {"uk": "Поточний етап", "en": "Current stage"},
    "stat.dod": {"uk": "Definition of Done", "en": "Definition of Done"},
    "dashboard.stages": {"uk": "Етапи й тижні", "en": "Stages and weeks"},
    "tree.title": {"uk": "Дерево вмінь", "en": "Skill tree"},
    "tree.ranking": {"uk": "Готовність за напрямами", "en": "Readiness by direction"},
    "tree.ranking_hint": {
        "uk": "Частка цільових рівнів Middle та Senior, підтверджених виконаною роботою.",
        "en": "Share of the Middle and Senior target levels backed by completed work.",
    },
    "tree.direction": {"uk": "Напрям", "en": "Direction"},
    "tree.overview": {"uk": "Стовбур і напрями", "en": "Trunk and directions"},
    "tree.graph_hint": {
        "uk": "Стрілки ведуть від потрібного вміння до того, що на ньому будується. "
        "Натисни на вузол, щоб відкрити його.",
        "en": "Arrows lead from a prerequisite to the skill built on it. Click a node to open it.",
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
    "step.tasks": {"uk": "Виконати всі практичні задачі", "en": "Complete every practice task"},
    "step.project": {
        "uk": "Зробити проєкт і додати посилання на код",
        "en": "Build the project and link the code",
    },
    "step.advanced": {
        "uk": "Пройти квіз на trade-offs і написати пояснення",
        "en": "Pass the trade-offs quiz and write the explanation",
    },
    "step.max": {"uk": "Максимальний рівень", "en": "Top level"},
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
        "uk": "Питання й варіанти щоразу перемішуються. Прохідний бал — {p}%.",
        "en": "Questions and options are shuffled every time. The pass mark is {p}%.",
    },
    "quiz.submit": {"uk": "Перевірити", "en": "Check answers"},
    "quiz.passed": {"uk": "Квіз пройдено", "en": "Quiz passed"},
    "quiz.failed": {"uk": "Не пройдено, потрібно {p}%", "en": "Not passed, {p}% needed"},
    "quiz.again": {"uk": "Пройти ще раз", "en": "Try again"},
    "quiz.back": {"uk": "До вміння", "en": "Back to the skill"},
    "quiz.answer_all": {"uk": "Дай відповідь на всі питання.", "en": "Answer every question."},
    "tracker.metric": {"uk": "Метрика", "en": "Metric"},
    "tracker.value": {"uk": "Значення", "en": "Value"},
    "tracker.planned": {"uk": "Заплановано годин", "en": "Planned hours"},
    "week.stage": {"uk": "Етап", "en": "Stage"},
    "week.week": {"uk": "Тиждень", "en": "Week"},
    "week.status": {"uk": "Статус", "en": "Status"},
    "week.tasks": {"uk": "Задачі", "en": "Tasks"},
    "week.plan_hours": {"uk": "План", "en": "Planned"},
    "week.checkpoint": {"uk": "Контрольна точка", "en": "Checkpoint"},
    "week.prev": {"uk": "Попередній", "en": "Previous"},
    "week.next": {"uk": "Наступний", "en": "Next"},
    "review.title": {"uk": "Тижневий журнал", "en": "Weekly review"},
    "review.empty": {"uk": "Журнал ще не заповнено.", "en": "No review yet."},
    "review.create": {"uk": "Заповнити з шаблону", "en": "Start from template"},
    "review.edit": {"uk": "Редагувати", "en": "Edit"},
    "review.save": {"uk": "Зберегти", "en": "Save"},
    "review.cancel": {"uk": "Скасувати", "en": "Cancel"},
    "review.hint": {
        "uk": "Markdown. Порожній текст видаляє журнал.",
        "en": "Markdown. Saving empty text deletes the review.",
    },
    "reference.title": {"uk": "Довідник", "en": "Reference"},
    "reference.contents": {"uk": "Зміст", "en": "Contents"},
    "common.hours_short": {"uk": "год", "en": "h"},
    "common.save_failed": {"uk": "Не вдалося зберегти", "en": "Could not save"},
    "common.saved": {"uk": "Збережено", "en": "Saved"},
    "common.language": {"uk": "English", "en": "Українська"},
    "common.source": {
        "uk": "Дані зберігаються в PostgreSQL.",
        "en": "Data is stored in PostgreSQL.",
    },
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
