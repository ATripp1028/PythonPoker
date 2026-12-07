from functools import total_ordering

from constants import RANKS, SUITS


@total_ordering
class Card:
    def __init__(self, rank: str, suit: str) -> None:
        self.rank: str = rank
        self.suit: str = suit

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"

    def __eq__(self, other):
        if not isinstance(other, Card):
            return False
        return self.rank == other.rank and self.suit == other.suit

    def __lt__(self, other):
        if not isinstance(other, Card):
            return False
        if RANKS.index(self.rank) > RANKS.index(other.rank):
            return True
        if self.rank == other.rank and SUITS.index(self.suit) > SUITS.index(other.suit):
            return True
        return False
