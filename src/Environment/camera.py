#Contains camera and drawing preferences

import settings

class Camera:

    def __init__(self, left_limit, right_limit):
        self.x = 0
        self.left_limit = left_limit
        self.right_limit = right_limit
        self.combat_area = None

        self.follow_speed = 5
        self.offset_x = 0


    def update(self, player, dt):
        target_x = player.x - settings.screen_width / 2

        difference = target_x - self.x
        self.x += difference * min(1, self.follow_speed * dt)

        if self.combat_area is not None:
            left_limit = self.combat_area.left
            right_limit = self.combat_area.right - settings.screen_width

            if right_limit < left_limit:
                left_limit = (self.combat_area.left + self.combat_area.right - settings.screen_width) /2
                right_limit = left_limit

        else:
            left_limit = self.left_limit
            right_limit = self.right_limit
        
        self.x = max(left_limit, min(right_limit, self.x))

    def set_cba(self, combat_area):
        self.combat_area = combat_area