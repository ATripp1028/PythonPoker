from model.card import Card
from model.hand import Hand

PAIR_EXAMPLE: list[Card | None] | None = [
    Card(2, "Clubs"),
    Card(2, "Hearts"),
    Card(3, "Clubs"),
    Card(4, "Clubs"),
    Card(5, "Clubs"),
]


def test_identifies_pair():
    assert Hand(PAIR_EXAMPLE).get_poker_hand() == "Pair"
