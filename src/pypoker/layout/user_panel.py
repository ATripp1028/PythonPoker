from textual.containers import Horizontal, Vertical
from textual.widgets import Label

from pypoker.layout.card_row import CardRow
from pypoker.layout.player_panel import PlayerPanel
from pypoker.model.player import Player


class UserPanel(PlayerPanel):
    def __init__(self, player: Player):
        super().__init__(player, "you", "You")

    def compose(self):
        with Vertical(id="panel"):
            with Horizontal(id="user_status"):
                yield Label(f"Bet: {self.bet_amount}", id="bet")
                yield Label(f"Chips: {self.player.chips}", id="chips")
            yield CardRow(self.player.hand.cards, True, id="user_card_row")

    def toggle_select_card(self, index: int):
        self.query_one("#user_card_row", CardRow).toggle_select_card(index)
