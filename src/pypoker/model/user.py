from pypoker.model.player import Player


class User(Player):
    def __init__(self):
        super().__init__(True)
