from textual.containers import Horizontal, Vertical
from textual.widget import Widget
from textual.widgets import Static

from layout.card_box import CardBox
from model.card import Card


class CardRow(Widget):
    DEFAULT_CSS = """
    CardBox     { width: auto; height: auto }
    .card-slot {
        width: auto;
        margin-right: 1
    }
    .card-label { text-align: center }
    .yellow     { color: yellow }
    """
    def __init__(self, cards: list[Card], is_human: bool, id: str):
        super().__init__(id=id)
        self.cards: list[Card] = cards
        self.is_human: bool = is_human

    def compose(self):
        with Horizontal(id="cards_and_numbers"):
            for i, card in enumerate(self.cards):
                with Vertical(classes="card-slot"):
                    yield CardBox(card, f"card-{i + 1}", self.is_human)
                    if self.is_human:
                        yield Static(
                            content=f"[{i + 1}]",
                            id=f"card-{i + 1}-label",
                            classes="card-label"
                        )

    def toggle_select_card(self, index: int):
        self.query_one(f"#card-{index}", CardBox).toggle_select_card()
        self.query_one(f"#card-{index}-label", Static).toggle_class("yellow").refresh()
