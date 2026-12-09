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

        is_straight = self.is_straight(sorted_cards)
        is_flush = self.is_flush()

        if is_straight and is_flush and card_1.rank == 10:
            return "Royal Flush"
        if is_straight and is_flush:
            return "Straight Flush"
        if card_1.rank == card_4.rank:
            return "Four of a Kind"
        if card_1.rank == card_3.rank and card_4.rank == card_5.rank:
            return "Full House"
        if card_3.rank == card_5.rank and card_1.rank == card_2.rank:
            return "Full House"
        if self.is_flush():
            return "Flush"
        if is_straight:
            return "Straight"
        if card_1.rank == card_3.rank:
            return "Three of a Kind"
        if card_1.rank == card_2.rank and card_3.rank == card_4.rank:
            return "Two Pair"
        if card_1.rank == card_2.rank and card_4.rank == card_5.rank:
            return "Two Pair"
        if self.is_pair(sorted_cards):
            return "Pair"
        return "High Card"

    def is_flush(self):
        return sum(1 for x in self.cards if x.suit == self.cards[0].suit) == 5

    def is_straight(self, sorted_cards: list[Card]):
        prev_rank = sorted_cards[0].rank
        if sorted_cards[0].rank == 14:# if the last card is an Ace, check if its a Ace-5
            for i in range(1,4):
                if sorted_cards[i].rank != i + 1:
                    return False
        for i in range(1, 5):
            if sorted_cards[i].rank != prev_rank + 1:
                return False
        return True

    def is_pair(self, sorted_cards: list[Card]):
        for i in range(1,4):
            if sorted_cards[i].rank == sorted_cards[i - 1].rank:
                return True

        return False
