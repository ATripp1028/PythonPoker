from textual.reactive import reactive
from textual.widget import Widget
from textual.widgets import Static

from constants import SUIT_GLYPHS, SUIT_PALETTES
from model.card import Card


class CardBox(Widget):
    DEFAULT_CSS = """
    Static          { width: 9; text-align: center }
    .red            { color: red }
    .white          { color: white }
    .orange         { color: darkorange }
    .blue           { color: dodgerblue }
    .yellow-border  { border: round yellow }
    .white-border   { border: round white }
    """

    is_selected = reactive(False)

    def __init__(self, card: Card, id: str, is_visible: bool):
        super().__init__()
        self.card: Card = card
        self.id: str = id
        self.is_visible: bool = is_visible

    def compose(self):
        suit_symbol = SUIT_GLYPHS[self.card.suit]
        short_rank = self.get_short_rank()
        color = self.get_box_color()
        body: str = ""
        if self.is_visible:
            body = "\n".join([
                f"{short_rank}      ",
                "",
                f"{suit_symbol}",
                "",
                f"     {'' if short_rank == '10' else ' '}{short_rank}"
            ])
        else:
            body = "\n".join([
                "",
                "",
                "?",
                "",
                ""
            ])
        yield Static(
            content=body,
            id="card-body",
            classes=f"{color}"
        )

    def get_box_color(self):
        if self.is_visible:
            return SUIT_PALETTES['classic'][self.card.suit]
        return "white"

    def get_short_rank(self) -> str:
        rank_str = self.card.get_rank_name()
        match rank_str:
            case "Ace":
                return "A"
            case "King":
                return "K"
            case "Queen":
                return "Q"
            case "Jack":
                return "J"
            case _:
                return rank_str

    def toggle_select_card(self):
        self.is_selected = not self.is_selected

    def watch_is_selected(self, val: bool):
        self.query_one(f".{self.get_box_color()}", Static).update_classes(
            { "yellow-border": val, "white-border": not val }
        )
