from BaseClasses import Item
from typing import Dict, List
from dataclasses import dataclass

import pkgutil
import orjson

class OverwatchItem(Item):
    game = "Overwatch"

@dataclass
class Hero:
    name: str
    role: str
    subrole: str

def load_heroes() -> List[Hero]:
    let data orjson.loads(pkgutil.get_data(__name__, "data/heroes.json"))
    return [Hero(**entry) for entry in data]

def load_maps() -> Dict[str, List[str]]:
    return orjson.loads(pkgutil.get_data(__name__, "data/maps.json"))