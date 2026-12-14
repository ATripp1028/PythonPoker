from enum import Enum
from typing import Literal

RANKS = ["Ace", "King", "Queen", "Jack", "10", "9", "8", "7", "6", "5", "4", "3", "2"]
SUITS = ["Spades", "Hearts", "Diamonds", "Clubs"]
SUIT_GLYPHS = {
    "Spades": "\u2660",
    "Hearts": "\u2665",
    "Diamonds": "\u2666",
    "Clubs": "\u2663",
}
SUIT_PALETTES = {
    "classic": {
        "Spades": "white",
        "Hearts": "red",
        "Diamonds": "red",
        "Clubs": "white",
    },
    "four_color": {
        "Spades": "white",
        "Hearts": "red",
        "Diamonds": "orange",
        "Clubs": "blue",
    },
}
HAND_SIZE = 5
STARTING_CHIPS = 100
MIN_BET = 1
MAX_BET = 10

class GameStage(Enum):
    INITIAL_DRAW = 0
    ACTIONS = 1
    APPLY_DAMAGE = 2

POKER_HANDS = Literal[
    "High Card",
    "Pair",
    "Two Pair",
    "Three of a Kind",
    "Straight",
    "Flush",
    "Full House",
    "Four of a Kind",
    "Straight Flush",
    "Royal Flush"
]
POKER_HANDS_LIST = [
    "High Card",
    "Pair",
    "Two Pair",
    "Three of a Kind",
    "Straight",
    "Flush",
    "Full House",
    "Four of a Kind",
    "Straight Flush",
    "Royal Flush"
]
FIVE_CARD_HANDS = [
    "Straight",
    "Flush",
    "Full House",
    "Straight Flush",
    "Royal Flush"
]

POKER_HAND_SCORES = {
    "High Card": 1,
    "Pair": 2,
    "Two Pair": 3,
    "Three of a Kind": 4,
    "Straight": 5,
    "Flush": 6,
    "Full House": 10,
    "Four of a Kind": 25,
    "Straight Flush": 50,
    "Royal Flush": 800
}

PAUSE_DELAY = 0.5
