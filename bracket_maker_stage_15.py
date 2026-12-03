# === Stage 15: Просмотр истории ===
# Project: BracketMaker
def render_tournament_history(tournament, max_entries=20):
    """Компактный вид истории одной записи «турнир».

    tournament — объект с полями:
      name: str
      format: str
      participants: int
      status: str
      history: list[(date: str, event: str)]

    Возвращает строку с заголовками и строкой истории.
    """
    lines = []
    lines.append("Турнир: {}".format(tournament.name))
    lines.append("Формат: {}".format(tournament.format))
    lines.append("Участники: {}".format(tournament.participants))
    lines.append("Статус: {}".format(tournament.status))
    lines.append("-" * 40)

    history = getattr(tournament, "history", None)
    if not history:
        lines.append("История пуста.")
        return "\n".join(lines)

    shown = history[-max_entries:]
    for index, record in enumerate(shown, start=1):
        if len(record) == 2:
            date, event = record
        else:
            event = record
            date = ""
        lines.append("{:>2}. {} — {}".format(index, date, event))

    total = len(history)
    if total > max_entries:
        lines.append("... всего записей: {}".format(total))
    return "\n".join(lines)


def summarize_tournament(tournament):
    """Однострочное резюме турнира для списков и кратких выводов."""
    return "{name} [{status}] — {participants} участников, {format}".format(
        name=tournament.name,
        status=tournament.status,
        participants=tournament.participants,
        format=tournament.format,
    )
