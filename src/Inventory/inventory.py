#Inventory manager

from src.Items.equipment import Equipment
from src.Items.consumable import Consumable

class Inventory:

    def __init__(self):
        self.max_items = 28
        self.max_material_stack = 32
        self.max_material_slots = 15 

        self.items = {}
        for i in range(self.max_items):
            self.items[i] = None

        self.equipment = {}
        for i in range(8):
            self.equipment[i] = None

        self.materials = {}
        for i in range(self.max_material_slots):
            self.materials[i] = {
                "material": None,
                "quantity": 0
            }

        self.runes = {}

        self.skills = {}

        self.boosters = {}

        self.machine_basic = {}
        self.machine_advanced = {}
        
        self.equipment_slots = {
            0: "head",
            1: "body",
            2: "feet",
            3: "shield",
            4: "primary_weapon",
            5: "secondary_weapon",
            6: "item_1",
            7: "item_2"
        }        


    #adds an item to a spot
    def add_item(self, item, inventory, slot):
        if inventory not in ["normal", "equipment"]:
            return False

        inv = self.get_inventory(inventory)

        if inv is None:
            return False
        
        if slot not in inv:
            return False

        if inv[slot] is None:
            inv[slot] = item
            return True

        return False
    
    
    #removes a item from a spot
    def remove_item(self, inventory, slot):
        if inventory not in ["normal", "equipment"]:
            return False
        
        inv = self.get_inventory(inventory)

        if inv is None:
            return False

        if slot not in inv:
            return False

        if inv[slot] is not None:
            inv[slot] = None
            return True

        return False
    
    
    #gets item based on which inventory its in and what slot its in else return None
    def get_item(self, inventory, slot):
        if inventory not in ["normal", "equipment"]:
            return None
        
        inv = self.get_inventory(inventory)

        if inv is None:
            return None

        if slot not in inv:
            return None

        return inv[slot]


    #material specific method
    def add_material(self, material, amount):
        starting_amount = amount
        inv = self.get_inventory("materials")

        if material is None or amount <= 0:
            return 0
        
        #out of all the items in the inventory, is there the same material in there? is there less than 32 in that stack
        for item in inv:
            if amount <= 0:
                break
            
            if inv[item]["material"] == material:
                if inv[item]["quantity"] < self.max_material_stack:
                    previous_quantity= inv[item]["quantity"]
                    inv[item]["quantity"] = min(self.max_material_stack, amount + inv[item]["quantity"])
                    amount -= inv[item]["quantity"] - previous_quantity

        #find a new slot to make a new stack in
        for item in inv:
            if amount <= 0:
                break

            if inv[item]["material"] is None:
                inv[item]["material"] = material
                inv[item]["quantity"] = min(self.max_material_stack, amount)
                amount -= inv[item]["quantity"]

        #if the starting amount is different from amount, find return the difference
        if starting_amount != amount:
            return starting_amount - amount
        
        #we didn't add any materials to any stacks
        return 0


    #material specific method
    def remove_material(self, material, amount):
        starting_amount = amount
        inv = self.get_inventory("materials")
    
        if amount <= 0:
            return 0
            
        for item in inv:
            if amount <= 0:
                break
                
            if inv[item]["material"] == material:    
                previous_quantity= inv[item]["quantity"]
                inv[item]["quantity"] = max(0, inv[item]["quantity"] - amount)
                amount -= previous_quantity - inv[item]["quantity"]

                if inv[item]["quantity"] == 0:
                    inv[item]["material"] = None

        #if the starting amount is different from amount, find return the difference
        if starting_amount != amount:
            return starting_amount - amount
            
        return 0


    #material specific method
    def get_material_quantity(self, material):
        inv = self.get_inventory("materials")
        total = 0

        for item in inv:
            if inv[item]["material"] == material:
                total += inv[item]["quantity"]

        return total


    def move_item(self, item, origin, destination):
        if origin[0] not in ["normal", "equipment"]:
            return False

        if destination[0] not in ["normal", "equipment"]:
            return False
        
        org_inv = self.get_inventory(origin[0])
        dest_inv = self.get_inventory(destination[0])

        if org_inv is None or dest_inv is None:
            return False

        if origin[1] not in org_inv or destination[1] not in dest_inv:
            return False

        if destination[0] not in item.item_data.inventory:
            return False

        if org_inv[origin[1]] != item:
            return False

        if dest_inv[destination[1]] is not None:
            return False

        dest_inv[destination[1]] = item
        org_inv[origin[1]] = None
        return True


    def get_inventory(self, inventory_name):
        if inventory_name == "normal":
            return self.items
            
        elif inventory_name == "equipment":
            return self.equipment
        
        elif inventory_name == "runes":
            return self.runes

        elif inventory_name == "skills":
            return self.skills

        elif inventory_name == "boosters":
            return self.boosters

        elif inventory_name == "machine_basic":
            return self.machine_basic

        elif inventory_name == "machine_advanced":
            return self.machine_advanced

        elif inventory_name == "materials":
            return self.materials

        else:
            return None


    def add_rune(self, rune):
        inv = self.get_inventory("runes")

        for r in inv:
            if r == rune:
                if inv[r] < 5:
                    inv[r] += 1
                    return True

                return False

        inv[rune] = 1
        return True

    
    def remove_rune(self, rune):
        inv = self.get_inventory("runes")

        if rune in inv:
            inv.pop(rune)
            return True

        return False


    def get_rune_level(self, rune):
        inv = self.get_inventory("runes")

        if rune in inv:
            return inv[rune]

        return 0


    def add_skill(self, skill):
        inv = self.get_inventory("skills")

        if skill not in inv:
            inv[skill] = True
            return True

        return False


    def remove_skill(self, skill):
        inv = self.get_inventory("skills")

        if skill in inv:
            inv.pop(skill)
            return True

        return False


    def has_skill(self, skill):
        inv = self.get_inventory("skills")

        if skill in inv:
            return True

        return False


    def add_booster(self, booster):
        inv = self.get_inventory("boosters")
    
        if booster not in inv:
            inv[booster] = True
            return True
    
        return False
    
    
    def has_booster(self, booster):
        inv = self.get_inventory("boosters")
    
        if booster in inv:
            return True
    
        return False


    def add_machine_upgrade(self, machine_upgrade_type, upgrade):
        if machine_upgrade_type != "machine_basic" and machine_upgrade_type != "machine_advanced":
            return False
        
        inv = self.get_inventory(machine_upgrade_type)

        if machine_upgrade_type == "machine_basic":
            if upgrade in inv:
                if inv[upgrade] < 3:
                    inv[upgrade] += 1
                    return True
            else:
                inv[upgrade] = 1
                return True

        else:
            if upgrade not in inv:
                inv[upgrade] = True
                return True
        
        return False
        

    def get_machine_upgrade_level(self, upgrade):
        inv = self.get_inventory("machine_basic")

        if upgrade in inv:
            return inv[upgrade]

        return 0

        
    def has_machine_upgrade(self, upgrade):     
        inv = self.get_inventory("machine_advanced")
        
        if upgrade in inv:
            return True
        
        return False


    #for equiping equipment
    def equip(self, item_slot, equipment_slot):
        item = self.get_item("normal", item_slot)

        if item is None:
            return False

        if isinstance(item, Consumable):
            if equipment_slot not in (6, 7):
                return False

        elif isinstance(item, Equipment):
            if self.equipment_slots[equipment_slot] != item.equipment_slot:
                return False

        else:
            return False

        # Check that the item belongs in that equipment slot
        if isinstance(item, Equipment):
            if self.equipment_slots[equipment_slot] != item.equipment_slot:
                return False

        old_item = self.get_item("equipment", equipment_slot)

        # If something is already equipped, move it into normal inventory
        if old_item is not None:
            empty_slot = None

            for slot in self.items:
                if self.items[slot] is None:
                    empty_slot = slot
                    break

            if empty_slot is None:
                return False

            if not self.move_item(old_item, ("equipment", equipment_slot), ("normal", empty_slot)):
                return False

        return self.move_item(item, ("normal", item_slot), ("equipment", equipment_slot))


    #for unequiping equipment
    def unequip(self, equipment_slot, normal_slot):
        if equipment_slot not in self.equipment:
            return False

        if normal_slot not in self.items:
            return False

        item = self.get_item("equipment", equipment_slot)

        if item is None:
            return False

        return self.move_item(item, ("equipment", equipment_slot), ("normal", normal_slot))


    def use_consumable(self, equipment_slot, player):
        if equipment_slot not in (6, 7):
            return False

        item = self.equipment[equipment_slot]

        if not isinstance(item, Consumable):
            return False

        if item.use(player):
            self.equipment[equipment_slot] = None
            return True

        return False


    def add_world_item(self, item):
        for slot, i in self.items.items():
            if i == None:
                self.add_item(item, "normal", slot)
                return True
        return False