from enum import Enum
from typing import Literal

PokerHand = Literal[
    "High Card",
    "Pair",
    "Two Pair",
    "Three of a Kind",
    "Straight",
    "Flush",
    "Full House",
    "Four of a Kind",
    "Straight Flush",
    "Royal Flush",
]
Suit = Literal["Spades", "Hearts", "Diamonds", "Clubs"]


class GameStage(Enum):
    INITIAL_DRAW = 0
    ACTIONS = 1
    APPLY_DAMAGE = 2
