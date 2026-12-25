# === Stage 23: Прогноз сроков ===
# Project: BracketMaker
import statistics
from datetime import date, timedelta

DEFAULT_LOOKAHEAD = 90

class BracketForecast:
    def __init__(self, intervals, horizon=None):
        self.intervals = intervals
        self.horizon = horizon or DEFAULT_LOOKAHEAD

    @staticmethod
    def _parse_interval(interval):
        if isinstance(interval, (int, float)):
            return interval
        if isinstance(interval, str):
            parts = interval.split()
            return int(float(parts[0]))
        if isinstance(interval, (list, tuple)):
            return float(interval[0])
        raise ValueError("unsupported interval format")

    def _median(self, values):
        if not values:
            return None
        return statistics.median(values)

    def _mean(self, values):
        if not values:
            return None
        return statistics.mean(values)

    def _predict_from_history(self, values):
        if not values:
            return None
        med = self._median(values)
        mean = self._mean(values)
        if med is not None and mean is not None:
            return round((med + mean) / 2, 2)
        return round(med or mean, 2)

    def forecast_days(self):
        days_values = [self._parse_interval(i) for i in self.intervals]
        return self._predict_from_history(days_values)

    def forecast_date(self):
        if self.forecast_days is None:
            return None
        today = date.today()
        return today + timedelta(days=int(self.forecast_days))

    def summary(self):
        days = self.forecast_days
        if days is None:
            return "Недостаточно данных для прогноза."
        return f"Ожидаемый срок: {self.forecast_date()} ({int(days)} дней)"


def build_forecast(intervals, horizon=None):
    return BracketForecast(intervals, horizon)
