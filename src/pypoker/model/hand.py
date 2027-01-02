from pypoker.constants import FIVE_CARD_HANDS, POKER_HAND_SCORES
from pypoker.model.card import Card
from pypoker.types import PokerHand, Suit


class Hand:
    def __init__(self, cards: list[Card | None] | None = None) -> None:
        self.cards: list[Card | None] = cards if cards is not None else []
        self.sorted_cards: list[Card] = []
        self.reset_sorted_hand()

    def __str__(self) -> str:
        card_names: list[str] = []
        for card in self.cards:
            card_names.append(str(card))
        return ", ".join(card_names)

    def reset_sorted_hand(self):
        self.sorted_cards = sorted(card for card in self.cards if card is not None)

    def draw_card(self, card: Card):
        self.cards.append(card)
        if len(self.cards) >= 5:
            self.reset_sorted_hand()

    def discard_one(self, index: int):
        self.cards[index] = None

    def draw_one_card(self, index: int, card: Card):
        self.cards[index] = card

    def get_poker_hand(self) -> tuple[PokerHand, list[int] | None, Suit | None]:
        card_1 = self.sorted_cards[0]
        card_2 = self.sorted_cards[1]
        card_3 = self.sorted_cards[2]
        card_4 = self.sorted_cards[3]
        card_5 = self.sorted_cards[4]

        pair_index = self.get_pair_start_index()
        is_pair = pair_index is not None
        is_straight = not is_pair and self.is_straight()
        is_flush = self.is_flush()

        # Hands are checked in reverse order of value, so highest value takes priority
        if is_straight and is_flush and card_1.rank == 10:
            return ("Royal Flush", None, card_1.suit)
        if is_straight and is_flush:
            return ("Straight Flush", [card_1.rank, card_5.rank], card_1.suit)
        if card_1.rank == card_4.rank:
            return ("Four of a Kind", [card_1.rank], None)
        if card_2.rank == card_5.rank:
            return ("Four of a Kind", [card_2.rank], None)
        if card_1.rank == card_3.rank and card_4.rank == card_5.rank:
            return ("Full House", [card_1.rank, card_5.rank], None)
        if card_3.rank == card_5.rank and card_1.rank == card_2.rank:
            return ("Full House", [card_1.rank, card_5.rank], None)
        if is_flush:
            return ("Flush", None, card_1.suit)
        if is_straight:
            return ("Straight", [card_1.rank, card_5.rank], None)
        if not is_pair:  # Everything less than straight is a superset of a pair
            return ("High Card", [card_5.rank], card_5.suit)
        if card_1.rank == card_3.rank:
            return ("Three of a Kind", [card_1.rank], None)
        if card_2.rank == card_4.rank:
            return ("Three of a Kind", [card_2.rank], None)
        if card_3.rank == card_5.rank:
            return ("Three of a Kind", [card_3.rank], None)
        if card_1.rank == card_2.rank and card_3.rank == card_4.rank:
            return ("Two Pair", [card_1.rank, card_3.rank], None)
        if card_1.rank == card_2.rank and card_4.rank == card_5.rank:
            return ("Two Pair", [card_1.rank, card_4.rank], None)
        if card_2.rank == card_3.rank and card_4.rank == card_5.rank:
            return ("Two Pair", [card_2.rank, card_4.rank], None)
        if is_pair:
            return ("Pair", [self.sorted_cards[pair_index].rank], None)
        return ("High Card", [card_5.rank], card_5.suit)

    def is_flush(self):
        return (
            sum(
                1
                for card in self.sorted_cards
                if card.suit == self.sorted_cards[0].suit
            )
            == 5
        )

    def is_straight(self):
        if self.sorted_cards[4].rank == 14:
            # if the last card is an Ace, check if its a Ace-5 straight
            for i in range(0, 4):
                # [0,1,2,3] => [2,3,4,5]
                if self.sorted_cards[i].rank != i + 2:
                    break
                if i == 3:  # loop never broke, hand is ace-5 straight
                    return True

        prev_rank = self.sorted_cards[0].rank

        for i in range(1, 5):
            if self.sorted_cards[i].rank != prev_rank + 1:
                return False
            prev_rank = self.sorted_cards[i].rank
        return True

    def get_pair_start_index(self):
        for i in range(1, 5):
            if self.sorted_cards[i].rank == self.sorted_cards[i - 1].rank:
                return i

        return None

    def score_hand(self):
        poker_hand, _ranks, _suit = self.get_poker_hand()

        if poker_hand == "High Card":
            return self.sorted_cards[4].rank
        if poker_hand in FIVE_CARD_HANDS:
            return (
                sum(card.rank for card in self.sorted_cards)
                * POKER_HAND_SCORES[poker_hand]
            )
        if poker_hand == "Two Pair":
            score = 0
            for i in range(1, 5):
                if self.sorted_cards[i].rank == self.sorted_cards[i - 1].rank:
                    score += self.sorted_cards[i].rank + self.sorted_cards[i - 1].rank
                    i += 1

            return score * POKER_HAND_SCORES["Two Pair"]

        score = 0
        score_in_bank = 0
        for i in range(1, 5):
            if self.sorted_cards[i].rank == self.sorted_cards[i - 1].rank:
                score += self.sorted_cards[i - 1].rank
                score_in_bank = self.sorted_cards[i].rank

        score += score_in_bank

        return score * POKER_HAND_SCORES[poker_hand]
