#Parent Item class

import uuid

class Item:

    def __init__(self, item_data):
        self.item_id = uuid.uuid4()
        self.item_data = item_data



class ItemData:

    def __init__(self, name, description, rarity, inventory, category, stats, upgrade_stats):
        self.name = name
        self.description = description
        self.rarity = rarity
        self.inventory = inventory
        self.category = category
        self.stats = stats
        self.upgrade_stats = upgrade_stats
