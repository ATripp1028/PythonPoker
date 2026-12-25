from textual.app import RenderResult
from textual.content import Content
from textual.widget import Widget

from pypoker.model.game import Game


class Sidebar(Widget):
    def __init__(self, id: str, game: Game) -> None:
        super().__init__(id=id)
        self.game: Game = game

    def render(self) -> RenderResult:
        return Content(
            """1x: Pair
2x: Two Pair
3x: Three of a Kind
4x: Straight
6x: Flush
10x: Full House
25x: Four of a Kind
50x: Straight Flush
800x: Royal Flush
            """
        )
