from textual.containers import Horizontal, Vertical
from textual.reactive import reactive
from textual.widgets import Label

from layout.card_row import CardRow
from layout.player_panel import PlayerPanel
from model.player import Player


class UserPanel(PlayerPanel):
    bet_amount: reactive[int] = reactive(5, init=False)
    DEFAULT_CSS = """
    #user_status        { height: auto }
    """

    def __init__(self, player: Player):
        super().__init__(player, "you", "You")

    def compose(self):
        with Vertical(id="panel"):
            with Horizontal(id="user_status"):
                yield Label(f"Bet: {self.bet_amount}", id="bet")
            yield CardRow(self.player.hand.cards, True)

    def watch_bet_amount(self):
        self.query_one("#bet", Label).update(f"Bet: {self.bet_amount}")
