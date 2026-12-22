# === Stage 21: Топ записей ===
# Project: BracketMaker
def top_n_records(records, field, n):
    """
    Возвращает список из первых N записей турнира, отсортированных
    по указанному полю в порядке убывания.
    """
    sorted_records = sorted(records, key=lambda r: r.get(field, 0), reverse=True)
    return sorted_records[:n]


def top_n_records_with_tiebreaker(records, primary_field, secondary_field, n):
    """
    Возвращает список из первых N записей турнира, отсортированных
    сначала по первичному показателю, затем по вторичному (на случай ничьих).
    """
    sorted_records = sorted(
        records,
        key=lambda r: (r.get(primary_field, 0), r.get(secondary_field, 0)),
        reverse=True,
    )
    return sorted_records[:n]


def top_n_records_by_seed(records, seed_field, n):
    """
    Возвращает список из первых N записей турнира, отсортированных
    по посеву (чем ниже номер посева, тем выше ранг участника).
    """
    sorted_records = sorted(
        records,
        key=lambda r: r.get(seed_field, float("inf")),
    )
    return sorted_records[:n]
