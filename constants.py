from enum import Enum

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
