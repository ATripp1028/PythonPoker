from random import shuffle

from pypoker.constants import HAND_SIZE, POKER_HANDS_LIST, SUITS
from pypoker.model.card import Card
from pypoker.model.dealer import Dealer
from pypoker.model.hand import Hand
from pypoker.model.user import User
from pypoker.types import GameStage


class Game:
    def __init__(self):
        super().__init__()
        self.deck: list[Card] = []
        self.dealer: Dealer = Dealer()
        self.player: User = User()
        self.game_stage = GameStage.INITIAL_DRAW

    def build_deck(self):
        for suit in SUITS:
            for rank in range(2, 15):
                self.deck.append(Card(rank, suit))

        return self.deck

    def rebuild_deck(self):
        self.deck = self.build_deck()

    def shuffle_deck(self):
        shuffle(self.deck)

    def deal_cards(self):
        for _i in range(0, HAND_SIZE):
            self.player.hand.draw_card(self.deck.pop())
            self.dealer.hand.draw_card(self.deck.pop())

        return self.player.hand, self.dealer.hand

    def handle_game_stage(self):
        if self.game_stage == GameStage.INITIAL_DRAW:
            self.handle_initial_draw()
        if self.game_stage == GameStage.ACTIONS:
            pass
        if self.game_stage == GameStage.APPLY_DAMAGE:
            pass

    def handle_initial_draw(self):
        self.build_deck()
        self.shuffle_deck()
        self.deal_cards()
        self.game_stage = GameStage.ACTIONS

    def compare_hands(self):
        # returns true if player wins, false if dealer wins, None in a true tie
        player_hand, _ranks, _suit = self.player.hand.get_poker_hand()
        dealer_hand, _ranks, _suit = self.dealer.hand.get_poker_hand()

        hands_are_equal = POKER_HANDS_LIST.index(player_hand) == POKER_HANDS_LIST.index(
            dealer_hand
        )

        if POKER_HANDS_LIST.index(player_hand) < POKER_HANDS_LIST.index(dealer_hand):
            return False
        elif POKER_HANDS_LIST.index(player_hand) > POKER_HANDS_LIST.index(dealer_hand):
            return True

        player_score = self.player.hand.score_hand()
        dealer_score = self.dealer.hand.score_hand()

        if hands_are_equal and player_score > dealer_score:
            return True
        elif hands_are_equal and player_score < dealer_score:
            return False
        return None

    def redeal_hands(self):
        self.dealer.hand = Hand()
        self.player.hand = Hand()

        self.deal_cards()
