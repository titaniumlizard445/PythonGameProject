#handles the visuals of the inventory

import pygame

pygame.font.init()

class InventoryUI:

    def __init__(self, inventory):
        self.inventory = inventory

        self.slot_size = 80
        self.slot_gap = 16

        self.inventory_x = 50
        self.inventory_y = 100

        self.equipment_x = 750
        self.equipment_y = 100

        self.selected_item_slot = None
        self.selected_equipment_slot = None
        self.destination = None

        self.slot_positions = {
            0:(0, 0),
            1:(0, 1),
            2:(0, 2),
            3:(1, 2),
            4:(1, 0),
            5:(2, 0),
            6:(1, 1),
            7:(2, 1)
        }

        self.visible = False

        self.title_font = pygame.font.Font(None, 42)
        self.title_color = (230, 230, 230)


    def draw_inventory(self, screen):
        for slot in self.inventory.items:
            color = (100, 100, 100)
            x = self.inventory_x + (slot % 7) * (self.slot_size + self.slot_gap)
            y = self.inventory_y + (slot // 7) * (self.slot_size + self.slot_gap)

            if slot == self.selected_item_slot:
                color = (50, 150, 50)

            pygame.draw.rect(screen, color, (x, y, self.slot_size, self.slot_size), 2)

            if self.inventory.items[slot] is not None:
                pygame.draw.rect(screen, (40, 80, 70), (x + 10, y + 10, 60, 60))


    def draw_equipment(self, screen):
        #defines the equipment item position via rows and columns (DOES NOT USE PIXELS)
        
        spacing = self.slot_size + self.slot_gap

        for slot in self.inventory.equipment:
            column, row = self.slot_positions[slot]
            screen_coordinates = []
            color = (100, 100, 100)

            screen_coordinates.append(self.equipment_x + column*spacing + min(1, column)*200)
            screen_coordinates.append(self.equipment_y + row*spacing)

            if slot == self.selected_equipment_slot:
                color = (50, 150, 50)

            pygame.draw.rect(screen, color, (screen_coordinates[0], screen_coordinates[1], self.slot_size, self.slot_size), 2)

            if self.inventory.equipment[slot] is not None:
                pygame.draw.rect(screen, (70, 80, 20), (screen_coordinates[0] + 10, screen_coordinates[1] + 10, 60, 60))


    def draw_background(self, screen):
        panel = pygame.Rect(20, 50, 1240, 620)

        pygame.draw.rect(screen, (35, 35, 45), panel)
        pygame.draw.rect(screen, (130, 130, 145), panel, 3)


    def draw_titles(self, screen):
        inventory_text = self.title_font.render("Inventory", True, self.title_color)
        equipment_text = self.title_font.render("Equipment", True, self.title_color)

        screen.blit(inventory_text, (self.inventory_x, 65))
        screen.blit(equipment_text, (self.equipment_x, 65))


    def draw_character_preview(self, screen):
        #player
        player_rect = pygame.Rect(895, 150, 80, 140)
        pygame.draw.rect(screen, (20, 50, 150), player_rect)

        #box
        pygame.draw.rect(screen, (50, 150, 50), (850, 100, 170, 250), 4)

        #text
        preview_text = self.title_font.render("Player", True, self.title_color)
        screen.blit(preview_text, (890, 350))    

    def draw_full(self, screen):
        self.draw_background(screen)
        self.draw_inventory(screen)
        self.draw_equipment(screen)
        self.draw_titles(screen)
        self.draw_character_preview(screen)

    def handle_click(self):
        ms_x, ms_y = pygame.mouse.get_pos()
        
        for slot in self.inventory.items:
            x = self.inventory_x + (slot % 7) * (self.slot_size + self.slot_gap)
            y = self.inventory_y + (slot // 7) * (self.slot_size + self.slot_gap)
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)            
            
            if slot_rect.collidepoint(ms_x, ms_y):
                if slot == self.selected_item_slot:
                    self.selected_item_slot = None
                else:
                    if self.selected_item_slot is None and self.selected_equipment_slot is None:
                        if self.inventory.items[slot] is not None:
                            self.selected_item_slot = slot
                    else:
                        self.destination = ("normal", slot)
                        self.process_selection()

        for slot in self.inventory.equipment:
            column, row = self.slot_positions[slot]
            spacing = self.slot_size + self.slot_gap

            x = self.equipment_x + column*spacing + min(1, column)*200
            y = self.equipment_y + row*spacing
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)            
                    
            if slot_rect.collidepoint(ms_x, ms_y):
                if slot == self.selected_equipment_slot:
                    self.selected_equipment_slot = None
                else:
                    if self.selected_item_slot is None and self.selected_equipment_slot is None:
                        if self.inventory.equipment[slot] is not None:
                            self.selected_equipment_slot = slot
                    else:
                        self.destination = ("equipment", slot)
                        self.process_selection()


    def process_selection(self):
        if self.selected_item_slot is not None or self.selected_equipment_slot is not None:

            if self.destination[0] == "normal" and self.selected_equipment_slot is not None:
                if self.destination[1] in self.inventory.items:
                    success = self.inventory.unequip(self.selected_equipment_slot)

            elif self.destination[0] == "normal":
                if self.destination[1] in self.inventory.items:
                    if self.destination[1] != self.selected_item_slot:
                        item = self.inventory.get_item("normal", self.selected_item_slot)

                        success = self.inventory.move_item(item, ("normal", self.selected_item_slot), self.destination)

            elif self.destination[0] == "equipment" and self.selected_item_slot is not None:
                if self.destination[1] in self.inventory.equipment:
                    success = self.inventory.equip(self.selected_item_slot)

            self.selected_item_slot = None
            self.selected_equipment_slot = None
            self.destination = None


    def toggle_inventory(self):
        self.visible = not self.visible

        if not self.visible:
            self.selected_item_slot = None
            self.selected_equipment_slot = None
            self.destination = None