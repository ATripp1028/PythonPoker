from textual.containers import Vertical

from layout.card_row import CardRow
from layout.player_panel import PlayerPanel
from model.player import Player


class DealerPanel(PlayerPanel):
    def __init__(self, player: Player):
        super().__init__(player, "dealer", "Dealer")

    def compose(self):
        with Vertical(id="panel"):
            yield CardRow(self.player.hand.cards, False)
