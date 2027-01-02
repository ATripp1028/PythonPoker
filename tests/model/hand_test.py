import pytest

from pypoker.model.hand import Hand
from tests.example_hands import (
    FLUSH_EXAMPLES,
    FOUR_OF_A_KIND_EXAMPLES,
    FULL_HOUSE_EXAMPLES,
    HIGH_CARD_EXAMPLES,
    PAIR_EXAMPLES,
    ROYAL_FLUSH_EXAMPLES,
    STRAIGHT_EXAMPLES,
    STRAIGHT_FLUSH_EXAMPLES,
    THREE_OF_A_KIND_EXAMPLES,
    TWO_PAIR_EXAMPLES,
)


@pytest.mark.parametrize("hand", HIGH_CARD_EXAMPLES)
def test_identifies_high_card(hand: Hand):
    assert hand.get_poker_hand()[0] == "High Card"


@pytest.mark.parametrize("hand", PAIR_EXAMPLES)
def test_identifies_pair(hand: Hand):
    assert hand.get_poker_hand()[0] == "Pair"


@pytest.mark.parametrize("hand", TWO_PAIR_EXAMPLES)
def test_identifies_two_pair(hand: Hand):
    assert hand.get_poker_hand()[0] == "Two Pair"


@pytest.mark.parametrize("hand", THREE_OF_A_KIND_EXAMPLES)
def test_identifies_three_of_a_kind(hand: Hand):
    assert hand.get_poker_hand()[0] == "Three of a Kind"


@pytest.mark.parametrize("hand", STRAIGHT_EXAMPLES)
def test_identifies_straight(hand: Hand):
    assert hand.get_poker_hand()[0] == "Straight"


@pytest.mark.parametrize("hand", FLUSH_EXAMPLES)
def test_identifies_flush(hand: Hand):
    assert hand.get_poker_hand()[0] == "Flush"


@pytest.mark.parametrize("hand", FULL_HOUSE_EXAMPLES)
def test_identifies_full_house(hand: Hand):
    assert hand.get_poker_hand()[0] == "Full House"


@pytest.mark.parametrize("hand", FOUR_OF_A_KIND_EXAMPLES)
def test_identifies_four_of_a_kind(hand: Hand):
    assert hand.get_poker_hand()[0] == "Four of a Kind"


@pytest.mark.parametrize("hand", STRAIGHT_FLUSH_EXAMPLES)
def test_identifies_straight_flush(hand: Hand):
    assert hand.get_poker_hand()[0] == "Straight Flush"


@pytest.mark.parametrize("hand", ROYAL_FLUSH_EXAMPLES)
def test_identifies_royal_flush(hand: Hand):
    assert hand.get_poker_hand()[0] == "Royal Flush"
