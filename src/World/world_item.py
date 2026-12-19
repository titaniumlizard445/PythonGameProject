#Handles properties of dropped items in the world

import pygame

class WorldItem:

    def __init__(self, item, x, y, z):
        self.item = item
        
        self.x = x
        self.y = y
        self.z = z

        self.width = 50
        self.height = 50
        self.depth = 20

        self.pickup_range = 50


    def in_range(self, player):

        if player.x + 0.5*player.width >= self.x - self.pickup_range and player.x + player.width*0.5 <= self.x + self.pickup_range:
            if player.y - 0.5*player.depth >= self.y - self.pickup_range and player.y - player.depth*0.5 <= self.y + self.pickup_range:
                if player.z - 10 <= self.z + 10 and player.z + 10 >= self.z - 10:
                    return True

        return False


    def draw(self, screen, camera_x):
        pygame.draw.rect(screen, (240, 200, 100), (self.x - camera_x, self.y - self.z - self.height, self.width, self.height), border_radius=8)


    @property
    def depth_sort(self):
        return self.y - self.depth / 2