# === Stage 13: Избранное ===
# Project: BracketMaker
from dataclasses import dataclass, field
from typing import List, Set


@dataclass
class Favorite:
    tournament_id: str
    tournament_name: str
    added_at: str = field(default_factory=lambda: __import__("datetime").datetime.now().isoformat())


class FavoriteManager:
    def __init__(self):
        self._favorites: Set[Favorite] = set()

    def add_favorite(self, tournament_id: str, tournament_name: str) -> Favorite:
        favorite = Favorite(tournament_id, tournament_name)
        self._favorites.add(favorite)
        return favorite

    def remove_favorite(self, tournament_id: str) -> bool:
        before = len(self._favorites)
        self._favorites.discard(Favorite(tournament_id, ""))
        return len(self._favorites) != before

    def is_favorite(self, tournament_id: str) -> bool:
        return any(f.tournament_id == tournament_id for f in self._favorites)

    def get_favorites(self) -> List[Favorite]:
        return sorted(
            (f for f in self._favorites if f.tournament_id != ""),
            key=lambda f: f.added_at,
        )

    def __len__(self) -> int:
        return len(self._favorites)
