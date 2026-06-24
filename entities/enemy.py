import pygame
import random
from entities.entity import Entity
from settings import ENEMY_COLOR

class Enemy(Entity):
    def __init__(self, name, hp, damage, x, y):
        super().__init__(name, hp, x, y, 40, 40, ENEMY_COLOR)
        self.damage = damage
        self.is_invincible = False
        self.invincible_timer = 0
        self.speed = random.choice([2, 3])

    def take_damage(self, amount):
        self.hp -= amount
        self.is_invincible = True
        self.invincible_timer = 15

    def update(self, obstacles, player):
        if self.invincible_timer > 0:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.is_invincible = False

        # AI Mengejar Pemain secara Top-Down
        if not self.is_invincible:
            if self.rect.x < player.rect.x: self.rect.x += self.speed
            elif self.rect.x > player.rect.x: self.rect.x -= self.speed
                
            if self.rect.y < player.rect.y: self.rect.y += self.speed
            elif self.rect.y > player.rect.y: self.rect.y -= self.speed

        # Tabrakan (Damage ke Pemain)
        if self.rect.colliderect(player.rect) and not self.is_invincible:
            player.hp -= max(1, self.damage - player.get_total_defense())
            
            # Efek Mundur saat menabrak
            self.rect.x -= self.speed * 10
            self.rect.y -= self.speed * 10