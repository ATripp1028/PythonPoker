from functools import total_ordering

from pypoker.constants import SUITS
from pypoker.types import Suit


@total_ordering
class Card:
    def __init__(self, rank: int, suit: Suit) -> None:
        self.rank: int = rank
        self.suit: Suit = suit

    def __str__(self) -> str:
        return f"{self.get_rank_name()} of {self.suit}"

    def __eq__(self, other: object):
        if not isinstance(other, Card):
            return False
        return self.rank == other.rank and self.suit == other.suit

    def __lt__(self, other: object):
        if not isinstance(other, Card):
            return False
        if self.rank < other.rank:
            return True
        if self.rank == other.rank and SUITS.index(self.suit) > SUITS.index(other.suit):
            return True
        return False

    def get_rank_name(self):
        match self.rank:
            case 11:
                return "Jack"
            case 12:
                return "Queen"
            case 13:
                return "King"
            case 14:
                return "Ace"
            case _:
                return str(self.rank)
