import pygame
import random
from settings import MAP_SIZE
from entities.loot import Loot

class World:
    def __init__(self, num_obstacles=80):
        self.obstacles = []
        self.loots = []
        
        # Generate Rintangan
        for _ in range(num_obstacles):
            w = random.randint(40, 100)
            h = random.randint(40, 100)
            x = random.randint(0, MAP_SIZE - w)
            y = random.randint(0, MAP_SIZE - h)
            self.obstacles.append(pygame.Rect(x, y, w, h))
            
        # Spawn Loot (Equipment)
        for _ in range(10):
            lx = random.randint(100, MAP_SIZE - 100)
            ly = random.randint(100, MAP_SIZE - 100)
            self.loots.append(Loot(lx, ly, level=1))