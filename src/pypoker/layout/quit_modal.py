from textual.binding import Binding

from pypoker.layout.action_modal import ActionModal


class QuitModal(ActionModal):
    BINDINGS = [
        Binding("ctrl+q, q", "proceed", "Quit"),
        Binding("escape", "cancel", "Cancel"),
    ]

    def __init__(self):
        super().__init__(
            "quit_modal",
            "Are you sure you want to quit?",
            "(q) Quit",
            "(esc) Cancel",
            "red",
        )
