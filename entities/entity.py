import pygame

class Entity:
    def __init__(self, name, hp, x, y, width, height, color):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        
        self.vel_x = 0
        self.vel_y = 0
        self.direction = "DOWN"
        self.is_dead = False

    def draw(self, surface, camera_x, camera_y):
        draw_rect = self.rect.copy()
        draw_rect.x -= camera_x
        draw_rect.y -= camera_y
        if self.color:
            pygame.draw.rect(surface, self.color, draw_rect)
        
        # HP Bar
        hp_ratio = max(0, self.hp / self.max_hp)
        pygame.draw.rect(surface, (50, 250, 50), (draw_rect.x, draw_rect.y - 10, draw_rect.width * hp_ratio, 5))