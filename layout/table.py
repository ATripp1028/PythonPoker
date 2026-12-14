import asyncio

from textual.containers import Horizontal, Vertical
from textual.widget import Widget

from constants import MAX_BET, MIN_BET, PAUSE_DELAY, GameStage
from layout.card_row import CardRow
from layout.dealer_panel import DealerPanel
from layout.sidebar import Sidebar
from layout.user_panel import UserPanel
from model.game import Game
from model.player import Player


class Table(Widget):
    DEFAULT_CSS = """
    PlayerPanel     { height: 1fr; border: round; border-title-align: center }
    #game           { height: 1fr }
    #players        { width: 3fr }
    #dealer         { border: round red }
    #you            { border: round green }
    #sidebar        { width: 1fr; border: round white }
    .hidden         { visibility: hidden }
    .error          { border: round red }
    """

    def __init__(self, game: Game):
        super().__init__()
        self.game: Game = game
        self.dealer: Player = game.dealer
        self.player: Player = game.player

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
        dealer_panel = self.query_one("#dealer", DealerPanel)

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

        bet = self.query_one("#you", UserPanel).bet_amount
        points = self.player.hand.score_hand() * bet

        self.dealer.take_damage(points)
        dealer_panel.update_chips()

    def run_dealer_turn(self):
        pass
