# === Stage 17: Месячный отчёт ===
# Project: BracketMaker
from collections import defaultdict
from datetime import datetime


def parse_date(value):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(value, fmt).date()
        except (ValueError, TypeError):
            continue
    raise ValueError(f"Не удалось распознать дату: {value!r}")


def month_key(date):
    return (date.year, date.month)


def group_by_month(matches):
    grouped = defaultdict(list)
    for match in matches:
        start = parse_date(match["start"])
        end = parse_date(match.get("end", start))
        groups = set()
        current = start
        while current <= end:
            groups.add(month_key(current))
            current = current.replace(day=1)
            current = datetime(current.year, current.month + 1, 1).date()
        for month in groups:
            grouped[month].append(match)
    return grouped


def summarize_period(matches):
    total = len(matches)
    finished = sum(1 for m in matches if m.get("status") == "finished")
    completed = sum(1 for m in matches if m.get("status") == "completed")
    by_round = defaultdict(int)
    for match in matches:
        by_round[match.get("round", "unknown")] += 1
    return {
        "total": total,
        "finished": finished,
        "completed": completed,
        "rounds": dict(sorted(by_round.items())),
    }


def compare_periods(current, previous):
    current = summarize_period(current)
    previous = summarize_period(previous)
    diff = {}
    for key in ("total", "finished", "completed"):
        diff[key] = current[key] - previous[key]
    diff["rounds"] = {
        round_name: current["rounds"].get(name, 0) - previous["rounds"].get(name, 0)
        for round_name, name in enumerate(current["rounds"])
    }
    return diff


def format_report(tournament, current_period, previous_period):
    summary = summarize_period(current_period)
    diff = compare_periods(current_period, previous_period)
    lines = [
        f"Отчёт за {current_period[0]}-{current_period[1]}",
        f"Турнир: {tournament.get('name', 'без названия')}",
        f"Формат: {tournament.get('format', 'не указан')}",
        f"Матчей: {summary['total']}",
        f"Завершено: {summary['finished']}",
        f"Полностью сыграно: {summary['completed']}",
        f"Изменений по сравнению с прошлым месяцем: {diff}",
        f"Распределение по раундам: {summary['rounds']}",
    ]
    return "\n".join(lines)
