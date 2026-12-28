from random import randint

from pypoker.constants import STAND_HANDS
from pypoker.model.player import Player


class Dealer(Player):
    def __init__(self):
        super().__init__(False)

    def get_cards_to_select(self) -> list[int]:
        """
        Decide which cards the Dealer should discard. Decison making is based on hand.
        5-card hands (and Four of a Kind) will always make the dealer stand,
        while lesser hands will prompt the dealer to try for a better hand
        """
        unsorted_cards = self.hand.cards
        sorted_cards = self.hand.get_sorted_hand()
        poker_hand = self.hand.get_poker_hand()

        card_indexes: list[int] = []

        # If the CPU's hand is already excellent and can't reasonably improve,
        # stand without hesitation
        if poker_hand in STAND_HANDS:
            return []
        if poker_hand == "Three of a Kind":
            middle_card = sorted_cards[2]

        return card_indexes
