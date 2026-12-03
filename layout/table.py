from textual.containers import Vertical
from textual.widget import Widget

from layout.dealer_panel import DealerPanel
from layout.user_panel import UserPanel
from model.game import Game
from model.player import Player


class Table(Widget):
    DEFAULT_CSS = """
    PlayerPanel     { height: 1fr; border: round; border-title-align: center }
    #game           { height: 1fr; }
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
        with Vertical(id="game"):
            yield DealerPanel(player=self.dealer)
            yield UserPanel(player=self.player)
