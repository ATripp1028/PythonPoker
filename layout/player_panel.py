from textual.reactive import reactive
from textual.widget import Widget
from textual.widgets import Label

from model.player import Player


class PlayerPanel(Widget):
    DEFAULT_CSS = """
    #cards_and_numbers  { align: center top; height: 12 }
    #user_status        { height: auto }
    #dealer_status      { height: auto }
    CardRow             { height: auto }
    """

    bet_amount: reactive[int] = reactive(5, init=False)

    def __init__(self, player: Player, id: str, title: str):
        super().__init__(id=id)
        self.player: Player = player
        self.chips: int = player.chips
        self.bet: int = 0
        self.border_title: str = title

    def watch_bet_amount(self):
        self.query_one("#bet", Label).update(f"Bet: {self.bet_amount}")
