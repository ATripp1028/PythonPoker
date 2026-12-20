from textual.containers import Grid
from textual.screen import ModalScreen
from textual.widgets import Button, Label


class EndModal(ModalScreen[bool]):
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

    def __init__(self):
        super().__init__()

    def compose(self):
        yield Grid(
            Label("Congradulations! You Win!", id="question"),
            Button("Play Again", variant="error", id="play_again"),
            Button("Quit", variant="primary", id="quit"),
            id="dialog",
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "quit":
            self.app.exit()
        else:
            self.app.pop_screen()
