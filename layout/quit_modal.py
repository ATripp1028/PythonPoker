from textual.binding import Binding
from textual.containers import Grid
from textual.screen import ModalScreen
from textual.widgets import Button, Label


class QuitModal(ModalScreen[bool]):
    DEFAULT_CSS = """
    #dialog {
        grid-size: 2;
        grid-gutter: 1 2;
        grid-rows: 1fr 3;
        padding: 0 1;
        width: 60;
        height: 11;
        border: round gold;
    }

    #question {
        column-span: 2;
        height: 1fr;
        width: 1fr;
        content-align: center middle;
    }

    Button {
        width: 100%;
    }
    """

    BINDINGS = [
        Binding("ctrl+q, q", "quit", "Quit"),
        Binding("escape", "cancel", "Cancel")
    ]

    def compose(self):
        yield Grid(
            Label("Are you sure you want to quit?", id="question"),
            Button("(q) Quit", variant="error", id="quit"),
            Button("(esc) Cancel", variant="primary", id="cancel"),
            id="dialog",
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "quit":
            self.dismiss(True)
        else:
            self.dismiss(False)

    def action_quit(self):
        self.dismiss(True)

    def action_cancel(self):
        self.dismiss(False)
