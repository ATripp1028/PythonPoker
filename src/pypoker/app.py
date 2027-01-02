from textual.app import App
from textual.binding import Binding
from textual.widgets import Footer, Header

from pypoker.constants import MAX_BET, MIN_BET
from pypoker.layout.game_over_modal import GameOverModal
from pypoker.layout.quit_modal import QuitModal
from pypoker.layout.table import Table
from pypoker.layout.user_panel import UserPanel
from pypoker.model.game import Game
from pypoker.types import GameStage
from pypoker.utils import is_betting_action


class PyPoker(App[bool]):
    CSS = """
    ActionModal     { align: center middle }
    Table           { layers: below above; background: black }
    """
    BINDINGS = [
        Binding("ctrl+q", "request_quit", "Quit"),
        Binding("<,comma,-,left", "decrease_bet", "Decrease Bet"),
        Binding(">,.,+,right", "increase_bet", "Increase Bet"),
        Binding("enter", "submit", "Submit Bet and Discard"),
        Binding("1", "select_card(1)", "Select Card", key_display="[1-5]"),
        Binding("2", "select_card(2)", show=False),
        Binding("3", "select_card(3)", show=False),
        Binding("4", "select_card(4)", show=False),
        Binding("5", "select_card(5)", show=False),
    ]

    def __init__(self):
        super().__init__()
        self.game = Game()
        self.player = self.game.player
        self.dealer = self.game.dealer
        self.game.handle_initial_draw()

    def compose(self):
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

    def action_select_card(self, index: int):
        user_panel: UserPanel = self.query_one("#you", UserPanel)
        user_panel.toggle_select_card(index - 1)

    async def action_submit(self):
        await self.query_one(Table).handle_player_submit()

    def action_request_quit(self):
        def check_quit(quit: bool | None):
            if quit:
                self.exit()

        self.push_screen(QuitModal(), check_quit)

    def on_table_game_over(self, message: Table.GameOver):
        async def check_proceed(proceed: bool | None):
            if proceed:
                await self.restart_game()
                return
            self.exit()

        self.push_screen(GameOverModal(message.is_player_win), check_proceed)

    def check_action(self, action: str, parameters: tuple[object, ...]) -> bool | None:
        if action == "request_quit":
            return True
        if is_betting_action(action) and self.game.game_stage == GameStage.ACTIONS:
            return True
        return False

    async def restart_game(self):
        self.game = Game()
        self.player = self.game.player
        self.dealer = self.game.dealer
        self.game.handle_initial_draw()
        await self.recompose()


def main():
    PyPoker().run()
