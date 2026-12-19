#general one use consumable class

from src.Items.item import Item


class Consumable(Item):

    def __init__(self, item_data, effect_type, effect_amount):
        super().__init__(item_data)

        self.effect_type = effect_type
        self.effect_amount = effect_amount


    def use(self, player):
        if self.effect_type == "health":
            if player.health >= player.max_health:
                return False

            player.health = min(player.max_health, player.health + self.effect_amount)

        elif self.effect_type == "stamina":
            if player.stamina >= player.max_stamina:
                return False

            player.stamina = min(player.max_stamina, player.stamina + self.effect_amount)

        elif self.effect_type == "mana":
            if player.mana >= player.max_mana:
                return False

            player.mana = min(player.max_mana, player.mana + self.effect_amount)

        else:
            return False
        
        return True


    def get_stats(self):
        return {
            "effect": self.effect_type,
            "amount": self.effect_amount
        }