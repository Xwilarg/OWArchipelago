from ..AutoWorld import World
from .Items import load_heroes, load_maps

class Overwatch(World):
    """
    Overwatch is a hero shooter
    """

    game = "Overwatch"

    def __init__(self, world, player: int):
        super(Overwatch, self).__init__(world, player)

    def create_item(self) -> None:
        heroes = load_heroes()