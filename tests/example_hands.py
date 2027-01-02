from pypoker.model.card import Card
from pypoker.model.hand import Hand

HIGH_CARD_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(7, "Hearts"),
            Card(3, "Clubs"),
            Card(4, "Clubs"),
            Card(5, "Clubs"),
        ]
    )
]

# One example per possible pair position in sorted hand
PAIR_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(2, "Hearts"),
            Card(3, "Clubs"),
            Card(4, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(2, "Clubs"),
            Card(3, "Hearts"),
            Card(3, "Clubs"),
            Card(4, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(2, "Clubs"),
            Card(3, "Hearts"),
            Card(4, "Clubs"),
            Card(4, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(2, "Clubs"),
            Card(3, "Hearts"),
            Card(4, "Clubs"),
            Card(5, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
]

# One example per possible two pair position in sorted hand
TWO_PAIR_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(2, "Hearts"),
            Card(3, "Clubs"),
            Card(3, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(2, "Clubs"),
            Card(6, "Hearts"),
            Card(6, "Clubs"),
            Card(2, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(2, "Clubs"),
            Card(6, "Hearts"),
            Card(6, "Clubs"),
            Card(5, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
]

# One example per possible three of a kind position in sorted hand
THREE_OF_A_KIND_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(2, "Hearts"),
            Card(2, "Clubs"),
            Card(3, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(3, "Clubs"),
            Card(3, "Hearts"),
            Card(2, "Clubs"),
            Card(3, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(5, "Clubs"),
            Card(5, "Hearts"),
            Card(2, "Clubs"),
            Card(3, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
]

# examples for 2-6, A-5, and 10-A
STRAIGHT_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(3, "Hearts"),
            Card(5, "Clubs"),
            Card(4, "Clubs"),
            Card(6, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(2, "Clubs"),
            Card(3, "Hearts"),
            Card(14, "Clubs"),
            Card(4, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(10, "Clubs"),
            Card(12, "Hearts"),
            Card(14, "Clubs"),
            Card(13, "Clubs"),
            Card(11, "Clubs"),
        ]
    ),
]

FLUSH_EXAMPLES = [
    Hand(
        [
            Card(7, "Clubs"),
            Card(7, "Clubs"),
            Card(14, "Clubs"),
            Card(13, "Clubs"),
            Card(11, "Clubs"),
        ]
    )
]

FULL_HOUSE_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(2, "Hearts"),
            Card(2, "Clubs"),
            Card(3, "Clubs"),
            Card(3, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(5, "Clubs"),
            Card(5, "Hearts"),
            Card(3, "Clubs"),
            Card(3, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
]

FOUR_OF_A_KIND_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(2, "Hearts"),
            Card(2, "Clubs"),
            Card(2, "Clubs"),
            Card(3, "Clubs"),
        ]
    ),
    Hand(
        [
            Card(5, "Clubs"),
            Card(5, "Hearts"),
            Card(3, "Clubs"),
            Card(5, "Clubs"),
            Card(5, "Clubs"),
        ]
    ),
]

STRAIGHT_FLUSH_EXAMPLES = [
    Hand(
        [
            Card(2, "Clubs"),
            Card(3, "Clubs"),
            Card(5, "Clubs"),
            Card(4, "Clubs"),
            Card(6, "Clubs"),
        ]
    )
]

ROYAL_FLUSH_EXAMPLES = [
    Hand(
        [
            Card(10, "Clubs"),
            Card(12, "Clubs"),
            Card(14, "Clubs"),
            Card(13, "Clubs"),
            Card(11, "Clubs"),
        ]
    )
]
