from AbstractBuilder import HouseBuilder


class ConcreteHouseBuilder(HouseBuilder):
    def __init__(self):
        self.reset()

    def reset(self): self._house = "Casa: "

    def build_walls(self): self._house += "Paredes de concreto, "

    def build_roof(self): self._house += "Techo de tejas."

    def get_result(self): return self._house

class Director:
    def construct_luxury_house(self, builder):
        builder.build_walls()
        builder.build_roof()