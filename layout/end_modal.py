from textual.widget import Widget
from textual.widgets import Static


class EndModal(Widget):
    DEFAULT_CSS = """
    Static {
        layer: 1;
        position: absolute;
        align: center middle;
        width: 40;
        height: 10;
        border: round gold
    }
    """

    def __init__(self):
        super().__init__()

    def compose(self):
        yield Static("Player Wins!")
