# === Stage 16: Общая сводка ===
# Project: BracketMaker
from collections import Counter


def summarize_tournaments(tournaments):
    counts = Counter(t["name"] for t in tournaments)
    formats = Counter(t["format"] for t in tournaments)
    latest = sorted(tournaments, key=lambda t: t["updated_at"], reverse=True)
    return counts, formats, latest[:5]


def summary_report(tournaments):
    lines = ["Отчёт по турнирам"]
    lines.append("=" * 40)
    lines.append(f"Всего турниров: {len(tournaments)}")
    if tournaments:
        lines.append(f"Самый свежий: {max(tournaments, key=lambda t: t['updated_at'])['name']}")
    lines.append("")
    lines.append("Распределение по формату:")
    for fmt, count in formats.most_common():
        lines.append(f"  {fmt}: {count}")
    return "\n".join(lines)
