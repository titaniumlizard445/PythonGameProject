
import random
from src.World.world_item import WorldItem
from src.Items.equipment import Equipment
from src.Items.consumable import Consumable
from src.Items.item import ItemData

class Loot:

    def __init__(self):
        self.sword_data = ItemData("Iron Sword", "A basic iron sword.", "Common", ["normal", "equipment"], "equipment", {"damage": 10, "reach": 100}, {"damage": 2})
        self.helmet_data = ItemData("Iron Helmet", "A basic iron helmet.", "Rare", ["normal", "equipment"], "equipment", {"defense": 5}, {"defense": 1})
        self.chest_data = ItemData("Iron Chestplate", "A basic iron chestplate.", "Uncommon", ["normal", "equipment"], "equipment", {"defense": 10}, {"defense": 2})
        self.shield_data = ItemData("Iron Shield", "A basic iron shield.", "Legendary", ["normal", "equipment"], "equipment", {"defense": 8}, {"defense": 2})
        self.ring_data = ItemData("Traveler's Ring", "A simple ring worn by wandering explorers.", "Common", ["normal", "equipment"], "equipment", {"vitality": 5, "luck": 2},{})
        self.boots_data = ItemData( "Moonweave Boots", "Woven from enchanted threads found deep within the ancient forest. They are surprisingly light and seem to carry their wearer effortlessly.", "Rare", ["normal", "equipment"], "equipment", {"speed": 12, "stamina": 8, "vitality": 5, "luck": 3, "mana": 10 }, {})
        self.pendant_data = ItemData("Pendant of the Forgotten", "An ancient pendant discovered beneath the ruins of a forgotten kingdom. Its surface glows faintly whenever powerful magic is nearby.", "Legendary", ["normal", "equipment"], "equipment", {"vitality": 15, "stamina": 10, "mana": 20, "speed": 5, "luck": 8, "defense": 12, "strength": 10, "intelligence": 15, "resistance": 8, "cooldown": 6}, {})
        self.cloak_data = ItemData("Cloak of Embers", "A warm cloak that retains the faint glow of a dying campfire.", "Uncommon", ["normal", "equipment"], "equipment", {"vitality": 8, "resistance": 12, "mana": 5}, {})
        self.hp_pot_data = ItemData("Health Potion", "A simple health-restoring device.", "Common", ["normal", "equipment"], "equipment", {"restores": 25}, {})
        self.stam_pot_data = ItemData("Stamina Potion", "A simple Stamina-restoring device.", "Common", ["normal", "equipment"], "equipment", {"restores": 25}, {})
        self.mana_pot_data = ItemData("Mana Potion", "A simple Mana-restoring device.", "Common", ["normal", "equipment"], "equipment", {"restores": 25}, {})


        self.items = {
            "sword_1": lambda: Equipment(self.sword_data, "primary_weapon"),
            "sword_2": lambda: Equipment(self.sword_data, "secondary_weapon"),
            "helmet": lambda: Equipment(self.helmet_data, "head"),
            "chestplate": lambda: Equipment(self.chest_data, "body"),
            "shield": lambda: Equipment(self.shield_data, "shield"),
            "ring": lambda: Equipment(self.ring_data, "item_1"),
            "boots": lambda: Equipment(self.boots_data, "feet"),
            "pendant": lambda: Equipment(self.pendant_data, "item_2"),
            "cloak": lambda: Equipment(self.cloak_data, "body"),
            "health potion": lambda: Consumable(self.hp_pot_data, "health", self.hp_pot_data.stats["restores"]),
            "stamina potion": lambda: Consumable(self.stam_pot_data, "stamina", self.stam_pot_data.stats["restores"]),
            "mana potion": lambda: Consumable(self.mana_pot_data, "mana", self.mana_pot_data.stats["restores"])
        }


    def generate_enemy_loot(self, enemy):
        drops = []
        dropped_items = []

        for i in range(random.randint(0, 3)):
            drops.append(random.choices(list(enemy.loot_table.keys()), weights=list(enemy.loot_table.values()))[0])

        for i in drops:
            dropped_items.append(WorldItem(self.items[i](), enemy.x + random.randint(-30, 30), enemy.y + random.randint(-30, 30), enemy.z))

        return dropped_items