from model.card import Card
from model.hand import Hand

HIGH_CARD_EXAMPLE = Hand(
    [
        Card(2, "Clubs"),
        Card(7, "Hearts"),
        Card(3, "Clubs"),
        Card(4, "Clubs"),
        Card(5, "Clubs"),
    ]
)

PAIR_EXAMPLE_1 = Hand(
    [
        Card(2, "Clubs"),
        Card(2, "Hearts"),
        Card(3, "Clubs"),
        Card(4, "Clubs"),
        Card(5, "Clubs"),
    ]
)

PAIR_EXAMPLE_2 = Hand(
    [
        Card(2, "Clubs"),
        Card(3, "Hearts"),
        Card(3, "Clubs"),
        Card(4, "Clubs"),
        Card(5, "Clubs"),
    ]
)

PAIR_EXAMPLE_3 = Hand(
    [
        Card(2, "Clubs"),
        Card(3, "Hearts"),
        Card(4, "Clubs"),
        Card(4, "Clubs"),
        Card(5, "Clubs"),
    ]
)

PAIR_EXAMPLE_4 = Hand(
    [
        Card(2, "Clubs"),
        Card(3, "Hearts"),
        Card(4, "Clubs"),
        Card(5, "Clubs"),
        Card(5, "Clubs"),
    ]
)

TWO_PAIR_EXAMPLE_1 = Hand(
    [
        Card(2, "Clubs"),
        Card(2, "Hearts"),
        Card(3, "Clubs"),
        Card(3, "Clubs"),
        Card(5, "Clubs"),
    ]
)

TWO_PAIR_EXAMPLE_2 = Hand(
    [
        Card(2, "Clubs"),
        Card(6, "Hearts"),
        Card(6, "Clubs"),
        Card(2, "Clubs"),
        Card(5, "Clubs"),
    ]
)

TWO_PAIR_EXAMPLE_3 = Hand(
    [
        Card(2, "Clubs"),
        Card(6, "Hearts"),
        Card(6, "Clubs"),
        Card(5, "Clubs"),
        Card(5, "Clubs"),
    ]
)

THREE_OF_A_KIND_EXAMPLE_1 = Hand(
    [
        Card(2, "Clubs"),
        Card(2, "Hearts"),
        Card(2, "Clubs"),
        Card(3, "Clubs"),
        Card(5, "Clubs"),
    ]
)

THREE_OF_A_KIND_EXAMPLE_2 = Hand(
    [
        Card(3, "Clubs"),
        Card(3, "Hearts"),
        Card(2, "Clubs"),
        Card(3, "Clubs"),
        Card(5, "Clubs"),
    ]
)

THREE_OF_A_KIND_EXAMPLE_3 = Hand(
    [
        Card(5, "Clubs"),
        Card(5, "Hearts"),
        Card(2, "Clubs"),
        Card(3, "Clubs"),
        Card(5, "Clubs"),
    ]
)

STRAIGHT_EXAMPLE_1 = Hand(
    [
        Card(2, "Clubs"),
        Card(3, "Hearts"),
        Card(5, "Clubs"),
        Card(4, "Clubs"),
        Card(6, "Clubs"),
    ]
)

STRAIGHT_EXAMPLE_2 = Hand(
    [
        Card(2, "Clubs"),
        Card(3, "Hearts"),
        Card(14, "Clubs"),
        Card(4, "Clubs"),
        Card(5, "Clubs"),
    ]
)

STRAIGHT_EXAMPLE_3 = Hand(
    [
        Card(10, "Clubs"),
        Card(12, "Hearts"),
        Card(14, "Clubs"),
        Card(13, "Clubs"),
        Card(11, "Clubs"),
    ]
)

FLUSH_EXAMPLE = Hand(
    [
        Card(7, "Clubs"),
        Card(7, "Clubs"),
        Card(14, "Clubs"),
        Card(13, "Clubs"),
        Card(11, "Clubs"),
    ]
)

FULL_HOUSE_EXAMPLE_1 = Hand(
    [
        Card(2, "Clubs"),
        Card(2, "Hearts"),
        Card(2, "Clubs"),
        Card(3, "Clubs"),
        Card(3, "Clubs"),
    ]
)

FULL_HOUSE_EXAMPLE_2 = Hand(
    [
        Card(5, "Clubs"),
        Card(5, "Hearts"),
        Card(3, "Clubs"),
        Card(3, "Clubs"),
        Card(5, "Clubs"),
    ]
)

FOUR_OF_A_KIND_EXAMPLE_1 = Hand(
    [
        Card(2, "Clubs"),
        Card(2, "Hearts"),
        Card(2, "Clubs"),
        Card(2, "Clubs"),
        Card(3, "Clubs"),
    ]
)

FOUR_OF_A_KIND_EXAMPLE_2 = Hand(
    [
        Card(5, "Clubs"),
        Card(5, "Hearts"),
        Card(3, "Clubs"),
        Card(5, "Clubs"),
        Card(5, "Clubs"),
    ]
)

STRAIGHT_FLUSH_EXAMPLE = Hand(
    [
        Card(2, "Clubs"),
        Card(3, "Clubs"),
        Card(5, "Clubs"),
        Card(4, "Clubs"),
        Card(6, "Clubs"),
    ]
)

ROYAL_FLUSH_EXAMPLE = Hand(
    [
        Card(10, "Clubs"),
        Card(12, "Clubs"),
        Card(14, "Clubs"),
        Card(13, "Clubs"),
        Card(11, "Clubs"),
    ]
)
