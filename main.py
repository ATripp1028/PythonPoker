import asyncio
import time

from textual.app import App
from textual.binding import Binding
from textual.widgets import Footer, Header

from constants import MAX_BET, MIN_BET, PAUSE_DELAY, GameStage
from layout.card_box import CardBox
from layout.card_row import CardRow
from layout.dealer_panel import DealerPanel
from layout.table import Table
from layout.user_panel import UserPanel
from model.game import Game
from utils import is_betting_action


class PyPoker(App):
    CSS = """
    Screen  { background: black; }
    """
    BINDINGS = [
        Binding("ctrl+q", "quit", "Quit"),
        Binding("<,comma,-,left", "decrease_bet", "Decrease Bet"),
        Binding(">,.,+,right", "increase_bet", "Increase Bet"),
        Binding("enter", "submit", "Submit Bet and Discard"),
        Binding("1", "select_card(1)", "Select Card", key_display="[1-5]"),
        Binding("2", "select_card(2)", show=False),
        Binding("3", "select_card(3)", show=False),
        Binding("4", "select_card(4)", show=False),
        Binding("5", "select_card(5)", show=False)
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
        user_card_row = self.query_one("#user_card_row", CardRow)
        dealer_panel = self.query_one("#dealer", DealerPanel)

        selected_indexes: list[int] = user_card_row.get_selected_cards()

        for index in selected_indexes:
            self.player.hand.discard_one(index)
            user_card_row.update_cards()
            await asyncio.sleep(PAUSE_DELAY)

        for index in selected_indexes:
            card = self.game.deck.pop()
            self.player.hand.draw_one_card(index, card)
            user_card_row.update_cards()
            await asyncio.sleep(PAUSE_DELAY)

        bet = self.query_one("#you", UserPanel).bet_amount

        points = self.player.hand.score_hand() * bet

        self.dealer.take_damage(points)
        dealer_panel.update_chips()


    def check_action(self, action: str, parameters: tuple[object, ...]) -> bool | None:
        if action == "quit":
            return True
        if (
            is_betting_action(action) and
            self.game.game_stage == GameStage.ACTIONS
        ):
            return True
        return False


if __name__ == "__main__":
    PyPoker().run()
