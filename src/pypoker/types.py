from typing import Literal

SUIT = Literal["Spades", "Hearts", "Diamonds", "Clubs"]
POKER_HAND = Literal[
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
