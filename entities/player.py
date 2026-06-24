import pygame
from entities.entity import Entity
from settings import ATTACK_COLOR, MAP_SIZE

class Player(Entity):
    def __init__(self, name, hp, base_attack, x, y):
        # Karena kita pakai gambar Sprite, warna kotak kita jadikan None
        super().__init__(name, hp, x, y, 40, 60, None)
        self.base_attack = base_attack
        self.equipments = []
        
        self.is_attacking = False
        self.attack_timer = 0
        self.attack_hitbox = pygame.Rect(0, 0, 0, 0)
        self.score = 0
        
        # Logika Animasi
        self.animations = {"Unarmed": {}, "Sword": {}}
        self.current_frame = 0
        self.animation_speed = 0.2
        self.state = "Idle" # "Idle", "Walk", atau "Attack"
        
        self.load_spritesheets()

    def get_frames(self, sheet, cols, rows, row_index, fw, fh):
        """Sprite Cutter (Pemotong gambar besar menjadi per gerakan)"""
        frames = []
        for col in range(cols):
            x = col * fw
            y = row_index * fh
            if x + fw <= sheet.get_width() and y + fh <= sheet.get_height():
                frame = sheet.subsurface(pygame.Rect(x, y, fw, fh))
                frame = pygame.transform.scale(frame, (fw * 2, fh * 2)) # Skala diperbesar 2x
                frames.append(frame)
        if not frames: frames = [pygame.Surface((fw*2, fh*2))]
        return frames

    def load_spritesheets(self):
        """Memuat gambar berdasarkan path dari assets_tree.txt"""
        fw, fh = 48, 48 # Standar lebar/tinggi pixel per gerakan Craftpix
        cols = 6        # Frame animasi per baris umumnya berjumlah 6
        
        base_path = "assets/PNG"
        try:
            # UNARMED (Tangan Kosong)
            u_idle = pygame.image.load(f"{base_path}/Unarmed/With_shadow/Unarmed_Idle_with_shadow.png").convert_alpha()
            u_walk = pygame.image.load(f"{base_path}/Unarmed/With_shadow/Unarmed_Walk_with_shadow.png").convert_alpha()
            
            self.animations["Unarmed"] = {"Idle": {}, "Walk": {}}
            for i, d in enumerate(["DOWN", "LEFT", "RIGHT", "UP"]):
                self.animations["Unarmed"]["Idle"][d] = self.get_frames(u_idle, cols, 4, i, fw, fh)
                self.animations["Unarmed"]["Walk"][d] = self.get_frames(u_walk, cols, 4, i, fw, fh)
                
            # SWORD (Saat pegang pedang)
            s_idle = pygame.image.load(f"{base_path}/Sword/With_shadow/Sword_Idle_with_shadow.png").convert_alpha()
            s_walk = pygame.image.load(f"{base_path}/Sword/With_shadow/Sword_Walk_with_shadow.png").convert_alpha()
            s_atk = pygame.image.load(f"{base_path}/Sword/With_shadow/Sword_attack_with_shadow.png").convert_alpha()
            
            self.animations["Sword"] = {"Idle": {}, "Walk": {}, "Attack": {}}
            for i, d in enumerate(["DOWN", "LEFT", "RIGHT", "UP"]):
                self.animations["Sword"]["Idle"][d] = self.get_frames(s_idle, cols, 4, i, fw, fh)
                self.animations["Sword"]["Walk"][d] = self.get_frames(s_walk, cols, 4, i, fw, fh)
                self.animations["Sword"]["Attack"][d] = self.get_frames(s_atk, cols, 4, i, fw, fh)
                
        except Exception as e:
            print(f"⚠️ Gagal memuat gambar: {e}. Pastikan folder 'assets' berada di root project.")
            self.generate_fallback()

    def generate_fallback(self):
        fallback = [pygame.Surface((96, 96))]
        self.animations = {
            "Unarmed": {"Idle": {d: fallback for d in ["DOWN", "LEFT", "RIGHT", "UP"]},
                        "Walk": {d: fallback for d in ["DOWN", "LEFT", "RIGHT", "UP"]}},
            "Sword": {"Idle": {d: fallback for d in ["DOWN", "LEFT", "RIGHT", "UP"]},
                      "Walk": {d: fallback for d in ["DOWN", "LEFT", "RIGHT", "UP"]},
                      "Attack": {d: fallback for d in ["DOWN", "LEFT", "RIGHT", "UP"]}}
        }

    def equip(self, equipment):
        self.equipments.append(equipment)
        
    def has_weapon(self):
        """Mengecek apakah player memiliki pedang di inventarisnya"""
        return any(hasattr(e, 'attack') for e in self.equipments)

    def get_total_attack(self):
        return self.base_attack + sum(e.get_attack_bonus() for e in self.equipments)
        
    def get_total_defense(self):
        return sum(e.get_defense_bonus() for e in self.equipments)

    def handle_input(self, keys):
        if self.is_attacking:
            self.vel_x = self.vel_y = 0
            return

        self.vel_x = self.vel_y = 0
        speed = 5

        # Sistem berjalan 4 arah
        if keys[pygame.K_w]:
            self.vel_y = -speed
            self.direction = "UP"
        elif keys[pygame.K_s]:
            self.vel_y = speed
            self.direction = "DOWN"
        if keys[pygame.K_a]:
            self.vel_x = -speed
            self.direction = "LEFT"
        elif keys[pygame.K_d]:
            self.vel_x = speed
            self.direction = "RIGHT"

        # Serang (Hanya bisa serang kalau punya pedang)
        if (keys[pygame.K_j] or keys[pygame.K_SPACE]) and self.attack_timer <= 0:
            if self.has_weapon():
                self.is_attacking = True
                self.attack_timer = 25 # Waktu penyelesaian animasi tebasan
                self.current_frame = 0 

    def update(self, obstacles, loots):
        mode = "Sword" if self.has_weapon() else "Unarmed"
        
        # 1. Update State Gerakan
        if self.vel_x != 0 or self.vel_y != 0:
            self.state = "Walk"
        else:
            self.state = "Idle"
            
        # 2. Update Animasi
        self.current_frame += self.animation_speed
        max_frames = len(self.animations[mode][self.state][self.direction])
        if self.current_frame >= max_frames: self.current_frame = 0

        # 3. Fitur Looting (Sama seperti sebelumnya)
        for loot in loots:
            if self.rect.colliderect(loot.rect):
                self.equip(loot.item)
                loot.is_picked_up = True

        # 4. Tabrakan Rintangan
        self.rect.x += self.vel_x
        for obs in obstacles:
            if self.rect.colliderect(obs):
                if self.vel_x > 0: self.rect.right = obs.left
                elif self.vel_x < 0: self.rect.left = obs.right

        self.rect.y += self.vel_y
        for obs in obstacles:
            if self.rect.colliderect(obs):
                if self.vel_y > 0: self.rect.bottom = obs.top
                elif self.vel_y < 0: self.rect.top = obs.bottom
        
        self.rect.clamp_ip(pygame.Rect(0, 0, MAP_SIZE, MAP_SIZE))

    def draw(self, surface, camera_x, camera_y):
        draw_rect = self.rect.copy()
        draw_rect.x -= camera_x
        draw_rect.y -= camera_y
        
        # Draw Gambar Karakter
        mode = "Sword" if self.has_weapon() else "Unarmed"
        frame_list = self.animations[mode][self.state][self.direction]
        image_to_draw = frame_list[int(self.current_frame)]
        
        # Menyeimbangkan agar karakter berada presisi di tengah Hitbox kakinya
        offset_x = draw_rect.x - (image_to_draw.get_width() - self.rect.width) // 2
        offset_y = draw_rect.y - (image_to_draw.get_height() - self.rect.height) // 2
        
        surface.blit(image_to_draw, (offset_x, offset_y))
        
        # Draw HP Bar
        hp_ratio = max(0, self.hp / self.max_hp)
        pygame.draw.rect(surface, (50, 250, 50), (draw_rect.x, draw_rect.y - 10, draw_rect.width * hp_ratio, 5))