"""Interface strings. The roadmap content itself stays in the language it is written in."""

from __future__ import annotations

LANGUAGES = ("uk", "en")
DEFAULT_LANGUAGE = "uk"

STRINGS: dict[str, dict[str, str]] = {
    "nav.dashboard": {"uk": "Огляд", "en": "Dashboard"},
    "nav.plan": {"uk": "План", "en": "Plan"},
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
    "dashboard.competencies": {"uk": "Компетенції", "en": "Competencies"},
    "dashboard.scale": {"uk": "Шкала оцінок", "en": "Score scale"},
    "dashboard.target": {"uk": "ціль", "en": "target"},
    "dashboard.competency": {"uk": "Компетенція", "en": "Competency"},
    "dashboard.current": {"uk": "Поточна оцінка", "en": "Current score"},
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
