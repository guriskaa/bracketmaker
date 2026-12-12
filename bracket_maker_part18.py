# === Stage 18: Скользящее среднее ===
# Project: BracketMaker
from statistics import mean


def moving_average(values, window):
    values = list(values)
    if window <= 0:
        raise ValueError("window должен быть положительным")
    if window > len(values):
        raise ValueError("окно больше, чем количество значений")
    result = []
    for i in range(len(values) - window + 1):
        result.append(mean(values[i:i + window]))
    return result


def trailing_average(values, window):
    values = list(values)
    if window <= 0:
        raise ValueError("window должен быть положительным")
    if not values:
        return []
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        result.append(mean(values[start:i + 1]))
    return result


class BracketMetric:
    def __init__(self, indicator):
        self.indicator = indicator

    def rolling(self, values, window):
        return moving_average(values, window)

    def trailing(self, values, window):
        return trailing_average(values, window)


def average_of_series(series, weights=None):
    if weights is None:
        weights = [1.0] * len(series)
    if not series:
        return 0.0
    total_weight = sum(weights)
    if total_weight == 0:
        raise ValueError("сумма весов не может быть нулевой")
    weighted_sum = sum(s * w for s, w in zip(series, weights))
    return weighted_sum / total_weight


def detect_trend(values, window=3, threshold=0.0):
    averages = trailing_average(values, window)
    if len(averages) < 2:
        return "insufficient"
    diff = averages[-1] - averages[0]
    if diff > threshold:
        return "up"
    if diff < -threshold:
        return "down"
    return "flat"
