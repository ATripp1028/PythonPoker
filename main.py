from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.widgets import Footer, Header

from constants import MAX_BET, MIN_BET
from layout.table import Table
from layout.user_panel import UserPanel
from model.game import Game


class PyPoker(App):
    CSS = """
    Screen  { background: black; }
    """
    BINDINGS = [
        Binding("ctrl+q", "quit", "Quit"),
        Binding(">,.,+", "increase_bet", "Increase Bet"),
        Binding("<,comma,-", "decrease_bet", "Decrease Bet")
    ]

    def __init__(self):
        super().__init__()
        self.game: Game = Game()
        self.game.build_deck()
        self.game.shuffle_deck()
        self.game.deal_cards()

    def compose(self) -> ComposeResult:
        yield Header()
        yield Table(self.game)
        yield Footer()

    def action_increase_bet(self):
        user_panel = self.query_one("#you", UserPanel)
        if user_panel.bet_amount < MAX_BET:
            user_panel.bet_amount += 1

    def action_decrease_bet(self):
        user_panel = self.query_one("#you", UserPanel)
        if user_panel.bet_amount > MIN_BET:
            user_panel.bet_amount -= 1


if __name__ == "__main__":
    PyPoker().run()
