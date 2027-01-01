from ..AutoWorld import World
from BaseClasses import Region, Location, ItemClassification, Item
from .Items import OverwatchItem, load_items
from worlds.LauncherComponents import Component, SuffixIdentifier, Type, components, launch_subprocess

HERO_ID_START = 1000
MAP_ID_START = 2000
INCREASE_STARTING_HEALTH = 8000

raw_heroes = load_items("heroes")
raw_maps = load_items("maps")

class Overwatch(World):
    """
    Overwatch is a hero shooter
    """

    game = "Overwatch"
    origin_region_name = "Overwatch"
    base_region: Region

    heroes = {HERO_ID_START + i: hero for i, hero in enumerate(raw_heroes, 1)}
    maps = {MAP_ID_START + i: level for i, level in enumerate(raw_maps, 1)}

    progression_item_names = [x.name for x in raw_heroes + raw_maps]

    item_id_to_item = {}
    item_name_to_id = (
        {hero.name: i for i, hero in heroes.items()} |
        {level.name: i for i, level in maps.items()} |
        {"+5% health": INCREASE_STARTING_HEALTH}
    )
    location_name_to_id = (
        {f"Win as {hero.name}": i for i, hero in heroes.items()} |
        {f"Win on {level.name}": i for i, level in maps.items()}
    )
    item_name_groups = {
        "Heroes": [hero.name for hero in heroes.values()],
        "Maps": [map.name for map in maps.values()]
    }

    def __init__(self, world, player: int):
        super(Overwatch, self).__init__(world, player)

    def create_item(self, name: str) -> OverwatchItem:
        if name in self.progression_item_names:
            return OverwatchItem(name, ItemClassification.progression, self.item_name_to_id[name], self.player)
        return OverwatchItem(name, ItemClassification.useful, self.item_name_to_id[name], self.player)

    def create_items(self) -> None:
        self.item_id_to_item = { i: self.create_item(item) for item, i in self.item_name_to_id.items() }

        # We start with a random hero and a random map unlocked
        starting_hero_id = self.random.choice(list(self.heroes.keys()))
        starting_map_id = self.random.choice(list(self.maps.keys()))
        self.multiworld.push_precollected(self.item_id_to_item[starting_hero_id])
        self.multiworld.push_precollected(self.item_id_to_item[starting_map_id])

        # Create item pool
        items = {i: item for i, item in self.item_id_to_item.items() if i != starting_hero_id and i != starting_map_id}
        self.multiworld.itempool.extend(items.values())

        # Since we took 2 starting items we are now lacking two and are creating 2 fillers to compensate
        # We already have one in item_name_to_id so we just need to add a 2nd one
        self.multiworld.itempool.append(self.create_item("+5% health"))

    def create_regions(self) -> None:
        # We don't have regions so we just make a default one called Overwatch
        self.base_region = Region("Overwatch", self.player, self.multiworld)
        self.multiworld.regions.append(self.base_region)

        self.base_region.locations.extend(OverwatchLocation(self.player, loc, i, self.base_region) for loc, i in self.location_name_to_id.items())

    def set_rules(self) -> None:
        # Link locations with their own items to check unlocks
        for loc in self.base_region.locations:
            loc.access_rule = lambda state, loc=loc: state.has(self.item_id_to_name[self.location_name_to_id[loc.name]], self.player)

        # TODO: For now we just need to win with 20 heroes, to change
        self.multiworld.completion_condition[self.player] = lambda state: state.has_group("Heroes", self.player, 20)

class OverwatchLocation(Location):
    game: str = Overwatch.game

def launch_client(*args: str) -> None:
    from .client import main
    launch_subprocess(main, name="Overwatch Client", args=args)


components.insert(
    0,
    Component(
        display_name="Overwatch Client",
        description="Archipelago client for Overwatch",
        func=launch_client,
        component_type=Type.CLIENT,
        game_name="Overwatch",
    )
)