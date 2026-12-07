from random import shuffle

from constants import HAND_SIZE, SUITS, GameStage
from model.card import Card
from model.player import Player


class Game:
    def __init__(self):
        super().__init__()
        self.deck: list[Card] = []
        self.dealer: Player = Player()
        self.player: Player = Player(True)
        self.game_stage = GameStage.INITIAL_DRAW

    def build_deck(self):
        for suit in SUITS:
            for rank in range(2, 15):
                self.deck.append(Card(rank, suit))

        return self.deck

    def shuffle_deck(self):
        shuffle(self.deck)

    def deal_cards(self):
        for _i in range(0, HAND_SIZE):
            self.player.hand.draw_card(self.deck.pop())
            self.dealer.hand.draw_card(self.deck.pop())

        return self.player.hand, self.dealer.hand

    def bet(self, player: Player, chips: int):
        player.chips -= chips
        player.bet_amount += chips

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
