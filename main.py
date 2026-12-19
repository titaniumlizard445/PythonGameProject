import pygame
import settings
import random
from src.Player.player import Player
from src.Environment.platform import Platform
from src.Environment.wall import Wall
from src.Environment.renderer import Renderer
from src.Enemies.enemy import Enemy
from src.Environment.slope import Slope
from src.Environment.combat_area import CombatArea
from src.Environment.camera import Camera
from src.Inventory.inventory import Inventory
from src.Items.item import ItemData
from src.Items.equipment import Equipment
from src.UI.inventory_ui import InventoryUI
from src.Items.consumable import Consumable
from src.World.world_item import WorldItem
from src.Items.loot import Loot

# Create item data

sword_data = ItemData("Iron Sword", "A basic iron sword.", "Common", ["normal", "equipment"], "equipment", {"damage": 10, "reach": 100}, {"damage": 2})

helmet_data = ItemData("Iron Helmet", "A basic iron helmet.", "Rare", ["normal", "equipment"], "equipment", {"defense": 5}, {"defense": 1})

chest_data = ItemData("Iron Chestplate", "A basic iron chestplate.", "Uncommon", ["normal", "equipment"], "equipment", {"defense": 10}, {"defense": 2})

shield_data = ItemData("Iron Shield", "A basic iron shield.", "Legendary", ["normal", "equipment"], "equipment", {"defense": 8}, {"defense": 2})


# Short description, few stats
ring_data = ItemData("Traveler's Ring", "A simple ring worn by wandering explorers.", "Common", ["normal", "equipment"], "equipment", {"vitality": 5, "luck": 2},{})

# Longer description, several stats
boots_data = ItemData( "Moonweave Boots", "Woven from enchanted threads found deep within the ancient forest. They are surprisingly light and seem to carry their wearer effortlessly.", "Rare", ["normal", "equipment"], "equipment", {"speed": 12, "stamina": 8, "vitality": 5, "luck": 3, "mana": 10 }, {})

# Long description, many stats
pendant_data = ItemData("Pendant of the Forgotten", "An ancient pendant discovered beneath the ruins of a forgotten kingdom. Its surface glows faintly whenever powerful magic is nearby.", "Legendary", ["normal", "equipment"], "equipment", {"vitality": 15, "stamina": 10, "mana": 20, "speed": 5, "luck": 8, "defense": 12, "strength": 10, "intelligence": 15, "resistance": 8, "cooldown": 6}, {})

# Uncommon item with a medium description
cloak_data = ItemData("Cloak of Embers", "A warm cloak that retains the faint glow of a dying campfire.", "Uncommon", ["normal", "equipment"], "equipment", {"vitality": 8, "resistance": 12, "mana": 5}, {})

hp_pot_data = ItemData("Health Potion", "A simple health-restoring device.", "Common", ["normal", "equipment"], "equipment", {"restores": 25}, {})
stam_pot_data = ItemData("Stamina Potion", "A simple Stamina-restoring device.", "Common", ["normal", "equipment"], "equipment", {"restores": 25}, {})
mana_pot_data = ItemData("Mana Potion", "A simple Mana-restoring device.", "Common", ["normal", "equipment"], "equipment", {"restores": 25}, {})

# Create individual items

sword_1 = Equipment(sword_data, "primary_weapon")
sword_2 = Equipment(sword_data, "secondary_weapon")

helmet = Equipment(helmet_data, "head")
chestplate = Equipment(chest_data, "body")
shield = Equipment(shield_data, "shield")

ring = Equipment(ring_data, "item_1")
boots = Equipment(boots_data, "feet")
pendant = Equipment(pendant_data, "item_2")
cloak = Equipment(cloak_data, "body")

health_potion = Consumable(hp_pot_data, "health", hp_pot_data.stats["restores"])
stamina_potion = Consumable(stam_pot_data, "stamina", stam_pot_data.stats["restores"])
mana_potion = Consumable(mana_pot_data, "mana", mana_pot_data.stats["restores"])


# Create inventory

inventory = Inventory()

inventory.add_material("Iron Ore", 45)
inventory.add_material("Wood", 12)
inventory.add_material("Stone", 8)

inventory.add_item(sword_1, "normal", 0)
inventory.add_item(sword_2, "normal", 1)
inventory.add_item(helmet, "normal", 2)
inventory.add_item(chestplate, "normal", 3)
inventory.add_item(shield, "normal", 4)

inventory.add_item(ring, "normal", 5)
inventory.add_item(boots, "normal", 6)
inventory.add_item(pendant, "normal", 7)
inventory.add_item(cloak, "normal", 8)
inventory.add_item(health_potion, "normal", 9)
inventory.add_item(stamina_potion, "normal", 10)
inventory.add_item(mana_potion, "normal", 11)

pygame.init()

death_font = pygame.font.Font(None, 90)

#window
screen = pygame.display.set_mode((settings.screen_width, settings.screen_height))

pygame.display.set_caption(settings.window_title)

#frames
clock = pygame.time.Clock()

running = True

#Object Creation

r = Renderer()
c = Camera(0, 2000)
l = Loot()

cba = CombatArea(0, 1100, 200, 800)

player = Player()

inventory_ui = InventoryUI(inventory, player)

platform = Platform(200, 500, 30, 400, 0, 40)
platforms = [platform]

wall = Wall(200, 500, 0, 400, 30, 40)
walls = [wall]

slope = Slope(700, 500, 0, 100, 80, 200)
slope2 = Slope(500, 400, 50, 100, 50, 200, direction=-1)
slopes = [slope, slope2]

enemy = Enemy("basic", 400, 300, behavior="opportunist")
enemy2 = Enemy("fast", 500, 300)
enemy3 = Enemy("heavy", 600, 300, behavior="opportunist")
enemy4 = Enemy("fast", 400, 600)
enemy5 = Enemy("basic", 500, 600, z=0, boss=True)
enemy6 = Enemy("heavy", 600, 600)
enemy7 = Enemy("basic", 700, 450)
enemy8 = Enemy("basic", 900, 300)
enemy9 = Enemy("heavy", 900, 600)
enemies = [enemy, enemy2, enemy3, enemy4, enemy5, enemy6, enemy7, enemy8, enemy9]

world_items = []

world_items.append(WorldItem(health_potion, 350, 300, 0))
world_items.append(WorldItem(health_potion, 450, 700, 0))
world_items.append(WorldItem(health_potion, 650, 300, 0))

#AUTOMATICALLY KILLS ENEMIES FOR OTHER FEATURE TESTING ###################################################################

#for enemy in enemies:
#    enemy.health = 0

while running:

    #event handler
    for event in pygame.event.get():

        #player closes window 
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.request_jump()

            elif event.key == pygame.K_j:
                player.attack()

            elif event.key == pygame.K_i:
                inventory_ui.toggle_inventory()

            elif event.key == pygame.K_n:
                inventory.use_consumable(6, player)

            elif event.key == pygame.K_m:
                inventory.use_consumable(7, player)

            elif event.key == pygame.K_e:
                for i in world_items:
                    if i.in_range(player):
                        if inventory.add_world_item(i.item):
                            world_items.remove(i)
                        break

        if inventory_ui.visible:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                inventory_ui.start_drag()

            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                inventory_ui.finish_drag()
                inventory_ui.process_drag()
 
    #Fps step
    dt = clock.tick(settings.fps) / 1000

    #background
    screen.fill(settings.bg_color)

    #Character Controls
    keys = pygame.key.get_pressed()
    player.update(keys, dt, platforms, walls, slopes, enemies)

    if cba.active and not cba.completed:
        cba.keep_player_inside(player)

    if cba.is_player_inside(player):
        cba.active = True


    if cba.active and not cba.completed:
        c.set_cba(cba)
    else:
        c.set_cba(None)

    c.update(player, dt)

    #enemy updates
    for enemy in enemies:
        other_enemies = []
        for other in enemies:
            if other != enemy:
                other_enemies.append(other)

        enemy.update(dt, player, walls, other_enemies, slopes, cba)

    surviving = []
    for enemy in enemies:
        if enemy.alive:
            surviving.append(enemy)
        else:
            world_items.extend(l.generate_enemy_loot(enemy))

    enemies = surviving
    
    if cba.active and len(enemies) == 0:
        cba.completed = True

    # Build environment

    r.draw_scene(screen, player, platforms, walls, enemies, slopes, c.x, world_items)

    #draw inventory over environment if it is toggled
    if inventory_ui.visible:
        inventory_ui.draw_full(screen)
    
    if player.currently_attacking:
        atk_hitbox = player.get_attack_hitbox()

        player.draw_attack(screen, atk_hitbox, c.x)

        for enemy in enemies:
            if enemy not in player.hit_enemies:
                if enemy.invuln_t <= 0 and enemy.check_col(atk_hitbox):
                    player.hit_enemies.add(enemy)
                    enemy.been_hit = True

                    crit_chance = min(0.5, 0.05 + player.luck * 0.005)
                    is_crit = random.random() < crit_chance

                    if is_crit:
                        damage = player.damage * 2
                    else:
                        damage = player.damage

                    enemy.health -= damage
                    enemy.invuln_t = enemy.invuln_dur

                    enemy.receive_hit(player.attack_direction)
    
    for enemy in enemies:
        if enemy.alive:
            atk_hitbox = enemy.get_attack_hitbox()
            enemy.draw_attack_hitbox(screen, c.x)

            if atk_hitbox is not None:
                if enemy.current_attack != "charge":
                    if player.invuln_t <= 0 and player.check_col(atk_hitbox):
                        player.take_damage(enemy.attack_damage, enemy.x + enemy.width / 2, enemy.y + enemy.width / 2)

    if not player.alive:
        death_text = death_font.render("YOU DIED", True, (220, 30, 30))
        death_rect = death_text.get_rect(center=(settings.screen_width // 2, settings.screen_height // 2))
        screen.blit(death_text, death_rect)

    #display update
    pygame.display.flip()


pygame.quit()