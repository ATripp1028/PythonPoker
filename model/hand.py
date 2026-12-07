from model.card import Card


class Hand:
    def __init__(self) -> None:
        self.cards: list[Card] = []

    def __str__(self) -> str:
        card_names: list[str] = []
        for card in self.cards:
            card_names.append(str(card))
        return ", ".join(card_names)

    def draw_card(self, card: Card):
        self.cards.append(card)

    def get_poker_hand(self):
        sorted_cards = sorted(self.cards)

        card_1 = sorted_cards[0]
        card_2 = sorted_cards[1]
        card_3 = sorted_cards[2]
        card_4 = sorted_cards[3]
        card_5 = sorted_cards[4]

        if card_1.rank == card_4.rank:
            return "Four of a Kind"
        if card_1.rank == card_3.rank and card_4.rank == card_5.rank:
            return "Full House"
        if card_3.rank == card_5.rank and card_1.rank == card_2.rank:
            return "Full House"
        if card_1.rank == card_3.rank:
            return "Three of a Kind"
        if card_1.rank == card_2.rank and card_3.rank == card_4.rank:
            return "Two Pair"
        if card_1.rank == card_2.rank and card_4.rank == card_5.rank:
            return "Two Pair"
        return "High Card"

    def get_high_card(self):
        return sorted(self.cards)[4]

    def is_pair(self):
        for card in self.cards:
            if sum(1 for x in self.cards if x.rank == card.rank) >= 2:
                return True
        return False

    def is_three_of_a_kind(self):
        for card in self.cards:
            if sum(1 for x in self.cards if x.rank == card.rank) >= 3:
                return True
        return False

    def is_four_of_a_kind(self):
        for card in self.cards:
            if sum(1 for x in self.cards if x.rank == card.rank) >= 4:
                return True
        return False

    def is_two_pair(self):
        pairs = 0
        for card in self.cards:
            if sum(1 for x in self.cards if x.rank == card.rank) >= 2:
                pairs += 1
            if pairs >= 2:
                return True
        return False

    def is_flush(self):
        return sum(1 for x in self.cards if x.suit == self.cards[0].suit) == 5

    def is_full_house(self):
        # There are only 2 possible ranks for cards in a valid full house, and this
        # strategy takes advantage of that.
        sorted_cards = sorted(self.cards)
        rank_1 = sorted_cards[0].rank
        rank_2 = sorted_cards[4].rank

        middle_card_rank = sorted_cards[2].rank

        if middle_card_rank == rank_1:# TOAK is in front, check for pair in back
            return sorted_cards[3].rank == rank_2
        if middle_card_rank == rank_2:# TOAK is in back, check for pair in front
            return sorted_cards[1].rank == rank_1
        # if the middle card is not the same rank as either the first or last card, then
        # then there is no TOAK, which means this isn't a full house
        return False

    def is_straight(self):
        sorted_cards = sorted(self.cards)
        prev_rank = sorted_cards[0].rank
        for i, card in enumerate(sorted_cards, 1):
            pass
        return False

    def is_straight_flush(self):
        return self.is_flush() and self.is_straight()

    def is_royal_flush(self):
        return self.is_straight_flush() and sorted(self.cards)[0].rank == "10"
