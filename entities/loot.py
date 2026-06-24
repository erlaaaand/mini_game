import pygame
import random
from settings import LOOT_COLOR
from items.weapon import Weapon

class Loot:
    def __init__(self, x, y, level=1):
        self.rect = pygame.Rect(x, y, 20, 20)
        self.is_picked_up = False
        self.item = Weapon(f"Iron Sword Lv.{level}", attack=random.randint(15, 25) * level)

    def draw(self, surface, camera_x, camera_y):
        draw_rect = self.rect.copy()
        draw_rect.x -= camera_x
        draw_rect.y -= camera_y
        pygame.draw.rect(surface, LOOT_COLOR, draw_rect)