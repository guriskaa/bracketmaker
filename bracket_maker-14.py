# === Stage 14: История изменений ===
# Project: BracketMaker
from datetime import datetime


class TournamentHistory:
    def __init__(self):
        self.changes = []

    def record(self, action, description, timestamp=None):
        if timestamp is None:
            timestamp = datetime.now()
        self.changes.append({
            "action": action,
            "description": description,
            "timestamp": timestamp,
        })

    def add_entry(self, entry):
        self.changes.append(entry)

    def latest(self):
        return self.changes[-1] if self.changes else None

    def summary(self):
        return ", ".join(
            f"{c['action']}: {c['description']} ({c['timestamp'].isoformat()})"
            for c in self.changes
        ) or "no changes"
