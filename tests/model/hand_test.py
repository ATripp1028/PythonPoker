from tests.example_hands import (
    FLUSH_EXAMPLE,
    FOUR_OF_A_KIND_EXAMPLE_1,
    FOUR_OF_A_KIND_EXAMPLE_2,
    FULL_HOUSE_EXAMPLE_1,
    FULL_HOUSE_EXAMPLE_2,
    HIGH_CARD_EXAMPLE,
    PAIR_EXAMPLE_1,
    PAIR_EXAMPLE_2,
    PAIR_EXAMPLE_3,
    PAIR_EXAMPLE_4,
    ROYAL_FLUSH_EXAMPLE,
    STRAIGHT_EXAMPLE_1,
    STRAIGHT_EXAMPLE_2,
    STRAIGHT_EXAMPLE_3,
    STRAIGHT_FLUSH_EXAMPLE,
    THREE_OF_A_KIND_EXAMPLE_1,
    THREE_OF_A_KIND_EXAMPLE_2,
    THREE_OF_A_KIND_EXAMPLE_3,
    TWO_PAIR_EXAMPLE_1,
    TWO_PAIR_EXAMPLE_2,
    TWO_PAIR_EXAMPLE_3,
)


def test_identifies_high_card():
    assert HIGH_CARD_EXAMPLE.get_poker_hand() == "High Card"


def test_identifies_pair():
    assert PAIR_EXAMPLE_1.get_poker_hand() == "Pair"
    assert PAIR_EXAMPLE_2.get_poker_hand() == "Pair"
    assert PAIR_EXAMPLE_3.get_poker_hand() == "Pair"
    assert PAIR_EXAMPLE_4.get_poker_hand() == "Pair"


def test_identifies_two_pair():
    assert TWO_PAIR_EXAMPLE_1.get_poker_hand() == "Two Pair"
    assert TWO_PAIR_EXAMPLE_2.get_poker_hand() == "Two Pair"
    assert TWO_PAIR_EXAMPLE_3.get_poker_hand() == "Two Pair"


def test_identifies_three_of_a_kind():
    assert THREE_OF_A_KIND_EXAMPLE_1.get_poker_hand() == "Three of a Kind"
    assert THREE_OF_A_KIND_EXAMPLE_2.get_poker_hand() == "Three of a Kind"
    assert THREE_OF_A_KIND_EXAMPLE_3.get_poker_hand() == "Three of a Kind"


def test_identifies_straight():
    assert STRAIGHT_EXAMPLE_1.get_poker_hand() == "Straight"
    assert STRAIGHT_EXAMPLE_2.get_poker_hand() == "Straight"
    assert STRAIGHT_EXAMPLE_3.get_poker_hand() == "Straight"


def test_identifies_flush():
    assert FLUSH_EXAMPLE.get_poker_hand() == "Flush"


def test_identifies_full_house():
    assert FULL_HOUSE_EXAMPLE_1.get_poker_hand() == "Full House"
    assert FULL_HOUSE_EXAMPLE_2.get_poker_hand() == "Full House"


def test_identifies_four_of_a_kind():
    assert FOUR_OF_A_KIND_EXAMPLE_1.get_poker_hand() == "Four of a Kind"
    assert FOUR_OF_A_KIND_EXAMPLE_2.get_poker_hand() == "Four of a Kind"


def test_identifies_straight_flush():
    assert STRAIGHT_FLUSH_EXAMPLE.get_poker_hand() == "Straight Flush"


def test_identifies_royal_flush():
    assert ROYAL_FLUSH_EXAMPLE.get_poker_hand() == "Royal Flush"
