from pypoker.types import PokerHand, Suit

SUITS: list[Suit] = ["Spades", "Hearts", "Diamonds", "Clubs"]
SUIT_GLYPHS: dict[Suit, str] = {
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
MAX_BET = 5

POKER_HANDS_LIST: list[PokerHand] = [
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
FIVE_CARD_HANDS: list[PokerHand] = [
    "Straight",
    "Flush",
    "Full House",
    "Straight Flush",
    "Royal Flush"
]
# Hands that the dealer will automatically stand on
STAND_HANDS: list[PokerHand] = [
    *FIVE_CARD_HANDS,
    "Four of a Kind"
]
POKER_HAND_SCORES: dict[PokerHand, int] = {
    "High Card": 1,
    "Pair": 2,
    "Two Pair": 3,
    "Three of a Kind": 4,
    "Straight": 5,
    "Flush": 6,
    "Full House": 10,
    "Four of a Kind": 25,
    "Straight Flush": 50,
    "Royal Flush": 800,
}

PAUSE_DELAY: float = 0.5
