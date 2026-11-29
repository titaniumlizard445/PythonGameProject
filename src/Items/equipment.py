#Stores information and traits of equipment

from src.Items.item import Item, ItemData


class Equipment(Item):

    def __init__(self, item_data, equipment_slot):
        super().__init__(item_data)

        self.equipment_slot = equipment_slot
        self.upgrade_level = 0


    def get_stats(self):
        current_stats = {}

        for stat in self.item_data.stats:
            current_stats[stat] = self.item_data.stats[stat]

            if stat in self.item_data.upgrade_stats:
                current_stats[stat] += (self.item_data.upgrade_stats[stat] * self.upgrade_level)

        return current_stats

    
    def upgrade(self):
        self.upgrade_level += 1

