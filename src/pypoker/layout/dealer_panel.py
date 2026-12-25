from textual.containers import Horizontal, Vertical
from textual.widgets import Label

from pypoker.layout.card_row import CardRow
from pypoker.layout.player_panel import PlayerPanel
from pypoker.model.player import Player


class DealerPanel(PlayerPanel):
    def __init__(self, player: Player):
        super().__init__(player, "dealer", "Dealer")

    def compose(self):
        with Vertical(id="panel"):
            with Horizontal(id="dealer_status"):
                yield Label(f"Bet: {self.bet_amount}", id="bet")
                yield Label(f"Chips: {self.player.chips}", id="chips")
            yield CardRow(self.player.hand.cards, False, id="dealer-card-row")

    def handle_dealer_turn(self):
        # TODO: implement algorithm for selecting cards and bet
        pass
