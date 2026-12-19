#handles the visuals of the inventory

import pygame
from src.Items.consumable import Consumable
from src.Items.equipment import Equipment

pygame.font.init()

class InventoryUI:

    def __init__(self, inventory, player):
        self.inventory = inventory
        self.player = player

        self.slot_size = 80
        self.slot_gap = 16

        self.inventory_x = 50
        self.inventory_y = 100

        self.equipment_x = 750
        self.equipment_y = 100

        self.materials_x = 800
        self.materials_y = 450

        self.material_slot_size = 55
        self.material_slot_gap = 10
        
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

        self.description_font = pygame.font.Font(None, 24)
        self.description_color = (180, 180, 180)

        self.preview_x = 895
        self.preview_y = 150
        self.preview_width = 80
        self.preview_height = 140

        self.rarity_colors = {
            "Common": (150, 150, 150),
            "Uncommon": (255, 255, 255),
            "Rare": (60, 130, 255),
            "Legendary": (170, 60, 220)
        }


    def draw_inventory(self, screen):
        for slot in self.inventory.items:
            color = (100, 100, 100)
            x = self.inventory_x + (slot % 7) * (self.slot_size + self.slot_gap)
            y = self.inventory_y + (slot // 7) * (self.slot_size + self.slot_gap)

            if slot == self.selected_item_slot:
                color = (50, 150, 50)

            pygame.draw.rect(screen, color, (x, y, self.slot_size, self.slot_size), 2, border_radius=8)

            if self.inventory.items[slot] is not None:
                pygame.draw.rect(screen, (40, 80, 70), (x + 10, y + 10, 60, 60), border_radius=8)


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

            pygame.draw.rect(screen, color, (screen_coordinates[0], screen_coordinates[1], self.slot_size, self.slot_size), 2, border_radius=8)

            if self.inventory.equipment[slot] is not None:
                pygame.draw.rect(screen, (70, 80, 20), (screen_coordinates[0] + 10, screen_coordinates[1] + 10, 60, 60), border_radius=8)


    def draw_background(self, screen):
        panel = pygame.Rect(20, 50, 1240, 620)

        pygame.draw.rect(screen, (35, 35, 45), panel, border_radius=8)
        pygame.draw.rect(screen, (130, 130, 145), panel, 3, border_radius=8)


    def draw_titles(self, screen):
        inventory_text = self.title_font.render("Inventory", True, self.title_color)
        equipment_text = self.title_font.render("Equipment", True, self.title_color)
        materials_text = self.title_font.render("Materials", True, self.title_color)

        screen.blit(inventory_text, (self.inventory_x, 65))
        screen.blit(equipment_text, (self.equipment_x, 65))
        screen.blit(materials_text, (self.materials_x, 420))


    def draw_character_preview(self, screen):
        #player
        player_rect = pygame.Rect(self.preview_x, self.preview_y, self.preview_width, self.preview_height)
        pygame.draw.rect(screen, (20, 50, 150), player_rect)

        #box
        pygame.draw.rect(screen, (50, 150, 50), (850, 100, 170, 250), 4, border_radius=8)

        #text
        preview_text = self.title_font.render("Player", True, self.title_color)
        screen.blit(preview_text, (890, 350))    

    def draw_full(self, screen):
        self.draw_background(screen)
        self.draw_inventory(screen)
        self.draw_equipment(screen)
        self.draw_titles(screen)
        self.draw_character_preview(screen)
        self.draw_materials(screen)
        self.draw_dragged_item(screen)

        hovered = self.get_hovered_item()

        if isinstance(hovered, dict):
            self.draw_material_tooltip(screen, hovered)
        else:
            self.draw_item_tooltip(screen, self.get_hovered_item())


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
                        self.dragging = False
                        self.dragged_item = None
                        self.dragged_from = None
                        self.destination = None
                        return

                if self.destination[0] == "normal" and self.dragged_from[0] == "normal":
                    item = self.inventory.get_item("normal", self.dragged_from[1])
                    self.inventory.move_item(item, self.dragged_from, self.destination)

                elif self.destination[0] == "equipment" and self.dragged_from[0] == "equipment":
                    origin_slot = self.dragged_from[1]
                    destination_slot = self.destination[1]

                    drag_item = self.inventory.equipment[origin_slot]
                    target_item = self.inventory.equipment[destination_slot]

                    if isinstance(drag_item, Consumable):
                        if origin_slot in (6, 7) and destination_slot in (6, 7):

                            self.inventory.equipment[destination_slot] = drag_item
                            self.inventory.equipment[origin_slot] = target_item

                    elif drag_item.equipment_slot == self.inventory.equipment_slots[destination_slot]:

                        if target_item is None:
                            self.inventory.equipment[destination_slot] = drag_item
                            self.inventory.equipment[origin_slot] = None

                        elif target_item.equipment_slot == self.inventory.equipment_slots[origin_slot]:
                            self.inventory.equipment[origin_slot] = target_item
                            self.inventory.equipment[destination_slot] = drag_item

                    self.player.update_equipment_stats(self.inventory)

                elif self.destination[0] == "equipment" and self.dragged_from[0] == "normal":
                    success = self.inventory.equip(self.dragged_from[1], self.destination[1])

                    if success:
                        self.player.update_equipment_stats(self.inventory)
                
                elif self.destination[0] == "normal" and self.dragged_from[0] == "equipment":
                    success = self.inventory.unequip(self.dragged_from[1], self.destination[1])

                    if success:
                        self.player.update_equipment_stats(self.inventory)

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


    def get_hovered_item(self):
        ms_x, ms_y = pygame.mouse.get_pos()

        for slot in self.inventory.items:
            x = self.inventory_x + (slot % 7) * (self.slot_size + self.slot_gap)
            y = self.inventory_y + (slot // 7) * (self.slot_size + self.slot_gap)
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)
        
            if slot_rect.collidepoint(ms_x, ms_y):
                if self.inventory.items[slot] is not None:
                    return self.inventory.items[slot]
        
        for slot in self.inventory.equipment:
            column, row = self.slot_positions[slot]
            spacing = self.slot_size + self.slot_gap
                
            x = self.equipment_x + column*spacing + min(1, column)*200
            y = self.equipment_y + row*spacing
            slot_rect = pygame.Rect(x, y, self.slot_size, self.slot_size)    
        
            if slot_rect.collidepoint(ms_x, ms_y):
                if self.inventory.equipment[slot] is not None:
                    return self.inventory.equipment[slot]

        for slot in self.inventory.materials:

            x = self.materials_x + (slot % 5) * (self.material_slot_size + self.material_slot_gap)
            y = self.materials_y + (slot // 5) * (self.material_slot_size + self.material_slot_gap)

            slot_rect = pygame.Rect(x, y, self.material_slot_size, self.material_slot_size)

            if slot_rect.collidepoint(ms_x, ms_y):
                material = self.inventory.materials[slot]

                if material["material"] is not None:
                    return material

        return None


    def draw_item_tooltip(self, screen, item):
        if item is None:
            return

        ms_x, ms_y = pygame.mouse.get_pos()

        tooltip_x = ms_x + 20
        tooltip_y = ms_y + 20

        tooltip_width = 350
        tooltip_height = 250
        
        
        desc_lines = self.wrap_text(item.item_data.description, self.description_font, 255)
        stats = item.get_stats()

        # Calculate description height
        description_height = len(desc_lines) * 20

        # Calculate number of stat columns and rows
        stat_count = len(stats)
        stat_columns = (stat_count + 5) // 6
        stat_rows = min(stat_count, 6)

        # Calculate tooltip dimensions
        tooltip_width = max(350, 40 + stat_columns * 140)
        tooltip_height = 90 + description_height + stat_rows * 20

        #outside of screen checks
        if tooltip_x + tooltip_width > screen.get_width():
            tooltip_x = ms_x - tooltip_width - 20

        if tooltip_y + tooltip_height > screen.get_height():
            tooltip_y = ms_y - tooltip_height - 20

        tooltip_x = max(0, min(tooltip_x, screen.get_width() - tooltip_width))
        tooltip_y = max(0, min(tooltip_y, screen.get_height() - tooltip_height))

        stats_y = tooltip_y + 50 + description_height

        rarity_color = self.rarity_colors[item.item_data.rarity]

        tooltip_rect = pygame.Rect(tooltip_x, tooltip_y, tooltip_width, tooltip_height)

        #draw the box
        pygame.draw.rect(screen, (30, 30, 35), tooltip_rect, border_radius=8)
        pygame.draw.rect(screen, (180, 180, 180), tooltip_rect, 3, border_radius=8)

        inner_rect = tooltip_rect.inflate(-16, -16)

        #rarity rectangle
        pygame.draw.rect(screen, rarity_color, inner_rect, 2, border_radius=8)

        #fancy line stuff
        line_end = tooltip_x + tooltip_width - 25
        pygame.draw.line(screen, (255, 255, 255), (tooltip_x + 20, tooltip_y + 40), (line_end, tooltip_y + 40), 3)
        pygame.draw.line(screen, (255, 255, 255), (tooltip_x + 20, stats_y), (line_end, stats_y), 3)
        pygame.draw.circle(screen, (255, 255, 255), (tooltip_x + 20, tooltip_y + 40), 1.5)
        pygame.draw.circle(screen, (255, 255, 255), (line_end + 1, tooltip_y + 40), 1.5)
        pygame.draw.circle(screen, (255, 255, 255), (tooltip_x + 20, stats_y), 1.5)
        pygame.draw.circle(screen, (255, 255, 255), (line_end + 1, stats_y), 1.5)

        #text stuff
        name_text = self.description_font.render(item.item_data.name, True, self.title_color)
        screen.blit(name_text, (tooltip_x + 20, tooltip_y + 20))

        for number, line in enumerate(desc_lines):
            desc_text = self.description_font.render(line, True, self.description_color)
            screen.blit(desc_text, (tooltip_x + 20, tooltip_y + 50 + number * 20))

        stat_name_text = self.description_font.render("Stats", True, self.title_color)
        screen.blit(stat_name_text, (tooltip_x + 20, stats_y + 5))

        for number, stat in enumerate(stats):
            stat_text = self.description_font.render(str(stat).capitalize() + " " + str(stats[stat]), True, self.description_color)
            
            column = number // 6
            row = number % 6

            stat_x = tooltip_x + 20 + column * 140
            stat_y = stats_y + 30 + row * 20

            screen.blit(stat_text, (stat_x, stat_y))


    def wrap_text(self, text, font, max_width):
        words = text.split(" ")
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + word + " "

            if font.size(test_line)[0] <= max_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word + " "

        lines.append(current_line)

        return lines


    def draw_materials(self, screen):
        for slot in self.inventory.materials:

            x = self.materials_x + (slot % 5) * (self.material_slot_size + self.material_slot_gap)
            y = self.materials_y + (slot // 5) * (self.material_slot_size + self.material_slot_gap)

            color = (100, 100, 100)

            pygame.draw.rect(screen, color, (x, y, self.material_slot_size, self.material_slot_size), 2, border_radius=8)

            material = self.inventory.materials[slot]

            if material["material"] is not None:
                pygame.draw.rect(screen, (40, 80, 70), (x + 5, y + 5, self.material_slot_size - 10, self.material_slot_size - 10), border_radius=6)

                quantity_text = self.description_font.render(str(material["quantity"]), True, (255, 255, 255))

                screen.blit(quantity_text, (x + self.material_slot_size - quantity_text.get_width() - 5, y + self.material_slot_size - quantity_text.get_height() - 3))


    def draw_material_tooltip(self, screen, material):

        if material is None:
            return

        ms_x, ms_y = pygame.mouse.get_pos()

        tooltip_x = ms_x + 20
        tooltip_y = ms_y + 20

        tooltip_width = 220
        tooltip_height = 85

        if tooltip_x + tooltip_width > screen.get_width():
            tooltip_x = ms_x - tooltip_width - 20

        if tooltip_y + tooltip_height > screen.get_height():
            tooltip_y = ms_y - tooltip_height - 20

        tooltip_x = max(0, min(tooltip_x, screen.get_width() - tooltip_width))
        tooltip_y = max(0, min(tooltip_y, screen.get_height() - tooltip_height))

        tooltip_rect = pygame.Rect(tooltip_x, tooltip_y, tooltip_width, tooltip_height)

        pygame.draw.rect(screen, (30, 30, 35), tooltip_rect, border_radius=8)
        pygame.draw.rect(screen, (180, 180, 180), tooltip_rect, 2, border_radius=8)

        name_text = self.description_font.render(str(material["material"]), True, self.title_color)

        quantity_text = self.description_font.render("Quantity: " + str(material["quantity"]), True, self.description_color)

        screen.blit(name_text, (tooltip_x + 12, tooltip_y + 12))
        screen.blit(quantity_text, (tooltip_x + 12, tooltip_y + 45))


    def draw_dragged_item(self, screen):
        if self.dragging and self.dragged_item is not None:
            mouse_x, mouse_y = pygame.mouse.get_pos()

            item_rect = pygame.Rect(mouse_x - 30, mouse_y - 30, 60, 60)

            pygame.draw.rect(screen, (180, 180, 80), item_rect, border_radius=8)