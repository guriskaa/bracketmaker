# === Stage 19: Аномальные значения ===
# Project: BracketMaker
from statistics import mean, pstdev


def find_anomalies(values, threshold=3.0):
    if not values:
        return []

    n = len(values)
    if n < 4:
        return []

    avg = mean(values)
    std = pstdev(values)

    if std == 0:
        return []

    anomalies = []
    for index, value in enumerate(values):
        if abs(value - avg) > threshold * std:
            anomalies.append({
                "index": index,
                "value": value,
                "z_score": (value - avg) / std,
            })

    return anomalies
