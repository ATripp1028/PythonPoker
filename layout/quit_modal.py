from textual.binding import Binding
from textual.containers import Grid, Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widget import Widget
from textual.widgets import Button, Label


class QuitModal(ModalScreen[bool]):
    DEFAULT_CSS = """
    #dialog {
        padding: 0 1;
        width: 60;
        height: 11;
        border: round red;
    }

    #question {
        height: 1fr;
        width: 1fr;
        content-align: center middle;
    }
    #buttons    { height: 3 }
    .spacer     { width: 1fr; visibility: hidden }
    """

    BINDINGS = [
        Binding("ctrl+q, q", "quit", "Quit"),
        Binding("escape", "cancel", "Cancel")
    ]

    def compose(self):
        with Vertical(id="dialog"):
            yield Label("Are you sure you want to quit?", id="question")
            with Horizontal(id="buttons"):
                yield Button("(q) Quit", variant="error", id="quit")
                yield Widget(classes="spacer")
                yield Button("(esc) Cancel", variant="primary", id="cancel")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "quit":
            self.dismiss(True)
        else:
            self.dismiss(False)

    def action_quit(self):
        self.dismiss(True)

    def action_cancel(self):
        self.dismiss(False)
