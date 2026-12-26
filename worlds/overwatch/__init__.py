from ..AutoWorld import World
from .Items import load_items

HERO_ID_START = 1000
MAP_ID_START = 2000

heroes = {HERO_ID_START + i: hero for i, hero in enumerate(load_items("heroes"), 1)}
maps = {MAP_ID_START + i: level for i, level in enumerate(load_items("maps"), 1)}

class Overwatch(World):
    """
    Overwatch is a hero shooter
    """

    game = "Overwatch"

    item_name_to_id = (
        {hero.name: i for i, hero in heroes.items()} |
        {level.name: i for i, level in maps.items()}
    )
    location_name_to_id = {}

    def __init__(self, world, player: int):
        super(Overwatch, self).__init__(world, player)

    def create_item(self) -> None:
        pass