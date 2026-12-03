from textual.containers import Horizontal, Vertical
from textual.widget import Widget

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
