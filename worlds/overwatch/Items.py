from BaseClasses import Item
from typing import Dict, List, Optional
from dataclasses import dataclass

import pkgutil
import orjson

class OverwatchItem(Item):
    game = "Overwatch"

@dataclass
class DataItem:
    name: str
    category: str
    subcategory: Optional[str] = None

def load_items(name: str) -> List[DataItem]:
    data = orjson.loads(pkgutil.get_data(__name__, "data/" + name + ".json"))
    return [DataItem(**entry) for entry in data]