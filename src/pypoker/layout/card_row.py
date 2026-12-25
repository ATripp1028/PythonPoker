from textual.containers import Horizontal, Vertical
from textual.reactive import reactive
from textual.widget import Widget
from textual.widgets import Placeholder, Static

from pypoker.layout.card_box import CardBox
from pypoker.model.card import Card


class CardRow(Widget):
    DEFAULT_CSS = """
    CardBox     { width: auto; height: auto }
    Placeholder { width: 9; visibility: hidden }
    .card-slot {
        width: auto;
        margin-right: 1
    }
    .card-label { text-align: center }
    .yellow     { color: yellow }
    """

    cards: reactive[list[Card | None]] = reactive(list, recompose=True)

    def __init__(self, cards: list[Card | None], is_human: bool, id: str):
        super().__init__(id=id)
        self.cards = cards
        self.is_human: bool = is_human

    def compose(self):
        with Horizontal(id="cards_and_numbers"):
            for i, card in enumerate(self.cards):
                with Vertical(classes="card-slot"):
                    if card is not None:
                        yield CardBox(card, f"card-{i}", self.is_human)
                    if card is None:
                        yield Placeholder()
                    if self.is_human:
                        yield Static(
                            content=f"[{i + 1}]",
                            id=f"card-{i}-label",
                            classes="card-label",
                        )

    def toggle_select_card(self, index: int):
        self.query_one(f"#card-{index}", CardBox).toggle_select_card()
        self.query_one(f"#card-{index}-label", Static).toggle_class("yellow").refresh()

    def get_selected_cards(self):
        return [
            i
            for i, card in enumerate(self.cards)
            if card is not None and self.query_one(f"#card-{i}", CardBox).is_selected
        ]

    def update_cards(self):
        self.mutate_reactive(CardRow.cards)
