from ..AutoWorld import World
from BaseClasses import Region, Location, ItemClassification
from .Items import OverwatchItem, load_items

HERO_ID_START = 1000
MAP_ID_START = 2000

raw_heroes = load_items("heroes")
raw_maps = load_items("maps")
heroes = {HERO_ID_START + i: hero for i, hero in enumerate(raw_heroes, 1)}
maps = {MAP_ID_START + i: level for i, level in enumerate(raw_maps, 1)}

class Overwatch(World):
    """
    Overwatch is a hero shooter
    """

    game = "Overwatch"
    origin_region_name = "Overwatch"


    item_name_to_id = (
        {hero.name: i for i, hero in heroes.items()} |
        {level.name: i for i, level in maps.items()}
    )
    location_name_to_id = (
        {f"Win as {hero.name}": i for i, hero in heroes.items()} |
        {f"Win on {level.name}": i for i, level in maps.items()}
    )

    def __init__(self, world, player: int):
        super(Overwatch, self).__init__(world, player)

    def create_item(self, name: str) -> OverwatchItem:
        return OverwatchItem(name, ItemClassification.progression, self.item_name_to_id[name], self.player)

    def create_regions(self) -> None:
        base_region = Region("Overwatch", self.player, self.multiworld)
        self.multiworld.regions.append(base_region)

        base_region.locations.extend(OverwatchLocation(self.player, loc, i, base_region) for loc, i in self.location_name_to_id.items())


class OverwatchLocation(Location):
    game: str = Overwatch.game