# === Stage 20: Серии по дням ===
# Project: BracketMaker
from datetime import date


def _days_between(first: date, last: date) -> int:
    return (last - first).days


def calculate_streaks(actions: list) -> list:
    """Расчёт серий подряд идущих дней с действиями над турниром.

    actions - список кортежей (date, tournament_id, action).
    Возвращает список кортежей (tournament_id, start_date, end_date, count).
    """
    result = []
    for tournament_id, current_streak in sorted(set(actions), key=lambda x: x[0]):
        streak = []
        for entry in actions:
            if entry[1] == tournament_id:
                streak.append(entry[0])
        if streak:
            streak.sort()
            current = streak[0]
            count = 1
            for day in streak[1:]:
                if _days_between(current, day) == 1:
                    current = day
                    count += 1
                else:
                    result.append((tournament_id, current, current, count))
                    current = day
                    count = 1
            result.append((tournament_id, current, current, count))
    return result


def get_streak_summary(actions: list) -> dict:
    """Сводка по сериям: для каждого турнира максимальная серия и общее число дней."""
    summary = {}
    for tournament_id, start_date, end_date, count in calculate_streaks(actions):
        if tournament_id not in summary:
            summary[tournament_id] = {"max_streak": 0, "total_days": 0}
        summary[tournament_id]["max_streak"] = max(
            summary[tournament_id]["max_streak"], count)
        summary[tournament_id]["total_days"] += count
    return summary


def find_active_streaks(actions: list, today: date) -> list:
    """Найти серии, продолжающиеся до указанного дня (включительно)."""
    active = []
    for tournament_id, start_date, end_date, count in calculate_streaks(actions):
        if end_date >= today:
            active.append((tournament_id, start_date, end_date, count))
    return active
