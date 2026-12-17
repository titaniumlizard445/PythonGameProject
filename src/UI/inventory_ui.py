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

        self.dragging = False
        self.dragged_item = None
        self.dragged_from = None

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

        self.preview_x = 895
        self.preview_y = 150
        self.preview_width = 80
        self.preview_height = 140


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
        player_rect = pygame.Rect(self.preview_x, self.preview_y, self.preview_width, self.preview_height)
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


    def start_drag(self):
        ms_x, ms_y = pygame.mouse.get_pos()

        for slot in self.inventory.items:
            x = self.inventory_x + (slot % 7) * (self.slot_size + self.slot_gap)
            y = self.inventory_y + (slot // 7) * (self.slot_size + self.slot_gap)
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)

            if slot_rect.collidepoint(ms_x, ms_y):
                if self.inventory.items[slot] is not None:
                    self.dragging = True
                    self.dragged_item = self.inventory.items[slot]
                    self.dragged_from = ("normal", slot)
                    return

        for slot in self.inventory.equipment:
            column, row = self.slot_positions[slot]
            spacing = self.slot_size + self.slot_gap
        
            x = self.equipment_x + column*spacing + min(1, column)*200
            y = self.equipment_y + row*spacing
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)    

            if slot_rect.collidepoint(ms_x, ms_y):
                if self.inventory.equipment[slot] is not None:
                    self.dragging = True
                    self.dragged_item = self.inventory.equipment[slot]
                    self.dragged_from = ("equipment", slot)
                    return

        self.dragging = False
        self.dragged_item = None
        self.dragged_from = None


    def finish_drag(self):
        ms_x, ms_y = pygame.mouse.get_pos()
        self.destination = None
        
        for slot in self.inventory.items:
            x = self.inventory_x + (slot % 7) * (self.slot_size + self.slot_gap)
            y = self.inventory_y + (slot // 7) * (self.slot_size + self.slot_gap)
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)

            if slot_rect.collidepoint(ms_x, ms_y):
                self.destination = ("normal", slot)
                return

        for slot in self.inventory.equipment:
            column, row = self.slot_positions[slot]
            spacing = self.slot_size + self.slot_gap
        
            x = self.equipment_x + column*spacing + min(1, column)*200
            y = self.equipment_y + row*spacing
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)    

            if slot_rect.collidepoint(ms_x, ms_y):
                self.destination = ("equipment", slot)
                return


    def process_drag(self):
        if self.dragging:
            if self.destination is not None:
                if self.destination[0] == self.dragged_from[0]:
                    if self.destination[1] == self.dragged_from[1]:
                        return

                if self.destination[0] == "normal" and self.dragged_from[0] == "normal":
                    item = self.inventory.get_item("normal", self.dragged_from[1])
                    self.inventory.move_item(item, self.dragged_from, self.destination)

                elif self.destination[0] == "equipment" and self.dragged_from[0] == "equipment":
                    item = self.inventory.get_item("equipment", self.dragged_from[1])
                    self.inventory.move_item(item, self.dragged_from, self.destination)

                elif self.destination[0] == "equipment" and self.dragged_from[0] == "normal":
                    self.inventory.equip(self.dragged_from[1], self.destination[1])
                
                elif self.destination[0] == "normal" and self.dragged_from[0] == "equipment":
                    self.inventory.unequip(self.dragged_from[1], self.destination[1])

        self.dragging = False
        self.dragged_item = None
        self.dragged_from = None
        self.destination = None


    def toggle_inventory(self):
        self.visible = not self.visible

        if not self.visible:
            self.selected_item_slot = None
            self.selected_equipment_slot = None
            self.destination = None