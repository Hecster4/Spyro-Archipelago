from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World

from .client.Levels import levels
from . import items, locations, regions, rules, web_world
from . import options as spyro_options  # rename due to a name conflict with World.options

class SpyroWorld(World):
    game = "Spyro the Dragon (DuckStation)"
    
    web = web_world.SpyroWebWorld()
    
    options_dataclass = spyro_options.SpyroOptions
    options: spyro_options.SpyroOptions
    
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID
    
    origin_region_name = "Artisans"
    
    def create_regions(self) -> None:
        self.shuffled_portals = regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)
        
    def create_item(self, name: str) -> items.SpyroItem:
        return items.create_item_with_correct_classification(self, name)
    
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)
    
    def write_spoiler(self, spoiler_handle):
        if self.options.portal_shuffle:
            spoiler_handle.write("\nShuffled Portals:\n")
            for shuffled_portal in self.shuffled_portals:
                spoiler_handle.write(f'{levels[shuffled_portal].name.title()}: {levels[self.shuffled_portals[shuffled_portal]].name.title()}\n')
    
    def interpret_slot_data(self, slot_data):
        return slot_data
    
    def fill_slot_data(self) -> Mapping[str, Any]:
        # If you need access to the player's chosen options on the client side, there is a helper for that.
        slot_data = self.options.as_dict(
            "deathlink", "portal_locks", "starting_portals", "include_gnastys_loot", "life_chest_checks", "portal_shuffle"
        )
        slot_data["shuffled_portals"] = self.shuffled_portals
        return slot_data
