from textual.binding import Binding

from pypoker.layout.action_modal import ActionModal


class GameOverModal(ActionModal):
    BINDINGS = [
        Binding("enter", "proceed", "Play again"),
        Binding("escape, ctrl+q, q", "cancel", "Quit")
    ]

    def __init__(self, is_player_win: bool):
        question = "You win. Play again?" if is_player_win else "You Lose. Play again?"
        border_color = "green" if is_player_win else "red"
        super().__init__(
            "game_over_modal",
            question,
            "(enter) Rematch",
            "(q/esc) Quit",
            border_color
        )
