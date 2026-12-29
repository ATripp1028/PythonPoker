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
        poker_hand, ranks, _suit = self.hand.get_poker_hand()

        card_indexes: list[int] = []

        # If the CPU's hand is already excellent and can't reasonably improve,
        # stand without hesitation
        if poker_hand in STAND_HANDS or ranks is None:
            return []

        leftovers = []

        if poker_hand != "High Card":
            leftovers = [card for card in sorted_cards if card.rank not in ranks]
        else:
            if sorted_cards[4].rank>= 11:
                leftovers = [
                    card for card in sorted_cards if card.rank != sorted_cards[4].rank
                ]
            else:
                leftovers = sorted_cards

        for leftover in leftovers:
            card_indexes.append(unsorted_cards.index(leftover))

        return card_indexes
