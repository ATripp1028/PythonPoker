from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widget import Widget
from textual.widgets import Button, Label


class ActionModal(ModalScreen[bool]):
    DEFAULT_CSS = """
    #dialog {
        padding: 0 1;
        width: 60;
        height: 11;
    }
    #question {
        height: 1fr;
        width: 1fr;
        content-align: center middle;
    }
    #buttons    { height: 3 }
    .spacer     { width: 1fr; visibility: hidden }
    .green      { border: round green }
    .red        { border: round red }
    """

    def __init__(
        self,
        id: str,
        question: str,
        action_label: str,
        cancel_label: str,
        border_color: str,
    ):
        super().__init__(id=id)
        self.question = question
        self.action_label = action_label
        self.cancel_label = cancel_label
        self.border_color = border_color

    def compose(self):
        with Vertical(id="dialog", classes=self.border_color):
            yield Label(self.question, id="question")
            with Horizontal(id="buttons"):
                yield Button(self.action_label, variant="error", id="proceed")
                yield Widget(classes="spacer")
                yield Button(self.cancel_label, variant="primary", id="cancel")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "proceed":
            self.dismiss(True)
        else:
            self.dismiss(False)

    def action_proceed(self):
        self.dismiss(True)

    def action_cancel(self):
        self.dismiss(False)
