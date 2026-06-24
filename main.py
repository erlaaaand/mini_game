import pygame
import sys
from settings import *
from entities.player import Player
from world import World

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pixel Art Top-Down RPG")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("Arial", 18, bold=True)

    world = World()
    
    # Karakter sengaja diciptakan TANPA EQUIP (Hanya HP & Base Attack)
    # Ini agar Anda bisa melihat fitur pergerakan "Unarmed" terlebih dahulu
    player = Player("Hero", hp=100, base_attack=5, x=MAP_SIZE//2, y=MAP_SIZE//2)

    camera_x, camera_y = 0, 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Kamera Mengejar Pemain
        target_cam_x = player.rect.centerx - WIDTH // 2
        target_cam_y = player.rect.centery - HEIGHT // 2
        camera_x += (target_cam_x - camera_x) * 0.1
        camera_y += (target_cam_y - camera_y) * 0.1
        
        # Kamera tidak tembus batas map
        camera_x = max(0, min(camera_x, MAP_SIZE - WIDTH))
        camera_y = max(0, min(camera_y, MAP_SIZE - HEIGHT))

        if player.hp > 0:
            keys = pygame.key.get_pressed()
            player.handle_input(keys)

            # Update player tanpa musuh
            player.update(world.obstacles, world.loots) 
            
            # Hapus loot yang diambil
            world.loots = [l for l in world.loots if not l.is_picked_up]

        # MULAI RENDER VISUAL
        screen.fill(BG_COLOR)
        
        for obs in world.obstacles:
            draw_obs = obs.copy()
            draw_obs.x -= camera_x
            draw_obs.y -= camera_y
            if draw_obs.colliderect(screen.get_rect()):
                pygame.draw.rect(screen, OBSTACLE_COLOR, draw_obs)

        for loot in world.loots:
            loot.draw(screen, camera_x, camera_y)
            
        if player.hp > 0:
            player.draw(screen, camera_x, camera_y)
            
            ui_stats = font.render(f"HP: {player.hp} | ATK: {player.get_total_attack()} | SCORE: {player.score}", True, TEXT_COLOR)
            ui_equip = font.render("Arahkan karakter ambil Balok Kuning (Loot) untuk mendapat Pedang!", True, LOOT_COLOR)
            screen.blit(ui_stats, (20, 20))
            if not player.has_weapon():
                screen.blit(ui_equip, (20, 50))
        else:
            go_text = font.render(f"GAME OVER. SCORE: {player.score}", True)
            screen.blit(go_text, (WIDTH//2 - 100, HEIGHT//2))

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()