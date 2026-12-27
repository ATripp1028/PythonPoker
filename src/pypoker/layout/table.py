import asyncio

from textual.containers import Horizontal, Vertical
from textual.message import Message
from textual.widget import Widget

from pypoker.constants import PAUSE_DELAY
from pypoker.layout.card_row import CardRow
from pypoker.layout.dealer_panel import DealerPanel
from pypoker.layout.sidebar import Sidebar
from pypoker.layout.user_panel import UserPanel
from pypoker.model.dealer import Dealer
from pypoker.model.game import Game
from pypoker.model.user import User


class Table(Widget):
    DEFAULT_CSS = """
    PlayerPanel     { height: 1fr; border: round; border-title-align: center }
    #game           { height: 1fr; width: 1fr }
    #players        { width: 3fr }
    #dealer         { border: round red }
    #you            { border: round green }
    #sidebar        { width: 1fr; border: round white }
    .hidden         { visibility: hidden }
    .error          { border: round red }
    .victory        { border: round gold }
    """

    class GameOver(Message):
        def __init__(self, is_player_win: bool):
            super().__init__()
            self.is_player_win = is_player_win

    def __init__(self, game: Game):
        super().__init__()
        self.game: Game = game
        self.dealer: Dealer = game.dealer
        self.player: User = game.player

    def compose(self):
        with Horizontal(id="game"):
            with Vertical(id="players"):
                yield DealerPanel(player=self.dealer)
                yield UserPanel(player=self.player)
            yield Sidebar("sidebar", game=self.game)

    def update(self):
        self.query_one("#sidebar", Sidebar).refresh()

    async def handle_player_submit(self):
        user_card_row = self.query_one("#user_card_row", CardRow)
        selected_indexes: list[int] = user_card_row.get_selected_cards()

        for index in selected_indexes:
            self.player.hand.discard_one(index)
            user_card_row.update_cards()
            await asyncio.sleep(PAUSE_DELAY)

        for index in selected_indexes:
            card = self.game.deck.pop()
            self.player.hand.draw_one_card(index, card)
            user_card_row.update_cards()
            await asyncio.sleep(PAUSE_DELAY)

        await self.run_dealer_turn()

    async def run_dealer_turn(self):
        dealer_panel = self.query_one("#dealer", DealerPanel)

        dealer_panel.handle_dealer_turn()
        await self.settle_round_winner()

    async def settle_round_winner(self):
        is_player_win = self.game.compare_hands()
        dealer_panel = self.query_one("#dealer", DealerPanel)
        player_panel = self.query_one("#you", UserPanel)

        if is_player_win is True:
            bet = player_panel.bet_amount
            points = self.player.hand.score_hand() * bet

            if self.dealer.take_damage(points):
                self.declare_winner(is_player_win)

            dealer_panel.update_chips()

        elif is_player_win is False:
            bet = dealer_panel.bet_amount
            points = self.dealer.hand.score_hand() * bet

            if self.player.take_damage(points):
                self.declare_winner(is_player_win)

            player_panel.update_chips()

        await self.reshuffle_deck()

    def declare_winner(self, is_player_win: bool):
        self.post_message(self.GameOver(is_player_win))

    async def reshuffle_deck(self):
        self.game.rebuild_deck()
        self.game.shuffle_deck()
        self.game.redeal_hands()

        await self.recompose()
