from textual.containers import Vertical
from textual.widget import Widget

from layout.card_row import CardRow
from model.player import Player


class PlayerPanel(Widget):
    DEFAULT_CSS = """
    #cards_and_numbers  { align: center top; height: 12 }
    CardRow             { height: auto }
    """
    def __init__(self, player: Player, id: str, title: str):
        super().__init__(id=id)
        self.player: Player = player
        self.chips: int = player.chips
        self.bet: int = 0
        self.border_title: str = title

    def compose(self):
        with Vertical(id="panel"):
            yield CardRow(self.player.hand.cards, False)
