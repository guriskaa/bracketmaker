# === Stage 22: Текстовая гистограмма ===
# Project: BracketMaker
def render_participants_histogram(data, block_char="█", space_char="·", label="участники", min_width=5):
    if not data:
        return f"{label:>10} | {space_char * min_width}"
    counts = {}
    for value in data:
        key = value if isinstance(value, str) else str(value)
        counts[key] = counts.get(key, 0) + 1
    sorted_items = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    max_count = max(counts.values())
    bar_width = max(5, max_count)
    lines = [f"{label:>10} |"]
    for key, count in sorted_items:
        filled = count
        empty = bar_width - count
        bar = block_char * filled + space_char * empty
        lines.append(f"{key:>8} | {bar}")
    total = sum(counts.values())
    lines.append(f"{'total':>10} | {block_char * total}")
    return "\n".join(lines)

def build_participants_histogram(tournament):
    participants = tournament.get("участники", [])
    values = [p.get("значение", p.get("value", p)) for p in participants]
    return render_participants_histogram(values)

def summarize_participants_distribution(tournament):
    participants = tournament.get("участники", [])
    values = [p.get("значение", p.get("value", p)) for p in participants]
    if not values:
        return "Участники: пусто"
    min_value = min(values)
    max_value = max(values)
    mid_value = (min_value + max_value) // 2 if isinstance(values[0], int) else (min_value + max_value) / 2
    distribution = {
        "минимум": min_value,
        "максимум": max_value,
        "середина": mid_value,
        "среднее": sum(values) / len(values),
        "количество": len(values),
    }
    return distribution
