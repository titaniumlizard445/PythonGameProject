#maintains area where combat is done

class CombatArea:

    def __init__(self, left, right, top, bottom):
        self.left = left
        self.right = right
        self.top = top
        self.bottom = bottom
        self.active = False
        self.completed = False


    def is_player_inside(self, player):
        if player.x > self.left and player.x + player.width < self.right:
            return True
        else:
            return False


    def keep_player_inside(self, player):
        if player.x < self.left:
            player.x = self.left

        if player.x + player.width > self.right:
            player.x = self.right - player.width