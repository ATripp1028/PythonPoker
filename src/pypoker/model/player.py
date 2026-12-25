from pypoker.model.hand import Hand


class Player:
    def __init__(self, is_human: bool = False):
        self.hand = Hand()
        self.chips: int = 1000
        self.is_human = is_human

    def take_damage(self, damage: int):
        self.chips -= damage
        return self.chips <= 0
