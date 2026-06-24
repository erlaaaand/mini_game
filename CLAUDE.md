# CLAUDE.md

## Top-Down RPG Project Development Protocol

### Version 1.0

---

# 1. PROJECT OVERVIEW

Project ini adalah game **Top-Down 2D RPG** berbasis **Python + Pygame**.

Fokus utama:

* Eksplorasi dunia luas (Procedural World)
* Looting Equipment
* Sistem Equipment (Weapon & Armor)
* Animasi Sprite Sheet 4-Arah
* Kamera Smooth Following
* Inventory System
* Combat System
* Entity-Based Architecture

Asset utama berasal dari:

Craftpix → 4 Direction Character Pack

---

# 2. CORE DEVELOPMENT PRINCIPLES

## 2.1 OOP First

Seluruh fitur wajib mengikuti prinsip OOP.

Gunakan:

* Encapsulation
* Inheritance
* Composition

Hindari:

* Global Variable
* Function Spaghetti
* Hardcoded Logic

---

## 2.2 Single Responsibility Principle

Satu class hanya memiliki satu tugas utama.

Contoh:

Player
→ Mengelola pemain

Camera
→ Mengelola kamera

Inventory
→ Mengelola inventory

MapGenerator
→ Mengelola procedural generation

---

## 2.3 Separation of Concerns

Pisahkan:

Update Logic

```python
def update(self, dt):
```

Render Logic

```python
def draw(self, screen, camera):
```

Jangan pernah mencampur keduanya.

---

## 2.4 Settings as Single Source of Truth

Seluruh konstanta harus berada di:

```text
settings.py
```

Contoh:

```python
SCREEN_WIDTH
SCREEN_HEIGHT

FPS

PLAYER_SPEED

TILE_SIZE

MAP_CHUNK_SIZE

ANIMATION_SPEED

COLORS
```

Dilarang:

```python
self.speed = 7
```

Gunakan:

```python
self.speed = PLAYER_SPEED
```

---

# 3. PROJECT STRUCTURE

Struktur folder yang harus dipertahankan:

```text
project_root/

├── assets/
│
├── entities/
│   ├── player.py
│   ├── enemy.py
│   └── npc.py
│
├── items/
│   ├── weapon.py
│   ├── armor.py
│   └── item.py
│
├── world/
│   ├── camera.py
│   ├── chunk.py
│   ├── map_generator.py
│   └── world.py
│
├── systems/
│   ├── inventory.py
│   ├── combat.py
│   ├── loot.py
│   └── animation.py
│
├── settings.py
├── game.py
└── main.py
```

---

# 4. NAMING CONVENTIONS

## Classes

PascalCase

```python
Player
Enemy
Camera
Inventory
Weapon
```

## Methods

snake_case

```python
load_animation()
generate_chunk()
equip_weapon()
```

## Constants

UPPER_CASE

```python
FPS
PLAYER_SPEED
TILE_SIZE
```

---

# 5. ASSET PROTOCOL (MANDATORY)

Folder:

```text
assets/PNG/

Unarmed/With_shadow/
Sword/With_shadow/
```

---

## Craftpix Sprite Specification

Frame Width

```text
48 px
```

Frame Height

```text
48 px
```

Rows:

```text
0 = Down
1 = Left
2 = Right
3 = Up
```

Columns:

```text
6 Frames
```

---

## Asset Loading Rules

Wajib:

```python
pygame.image.load(path).convert_alpha()
```

Dilarang:

```python
pygame.image.load(path)
```

---

## Sprite Cutting

Wajib menggunakan:

```python
surface.subsurface()
```

Contoh:

```python
frame = sheet.subsurface(
    x,
    y,
    frame_width,
    frame_height
)
```

---

## Scaling

Default:

```python
48x48 -> 96x96
```

Gunakan:

```python
pygame.transform.scale()
```

---

# 6. ANIMATION SYSTEM

Animasi tidak boleh bergantung pada FPS.

Gunakan:

```python
dt
```

atau

```python
animation_timer
```

Contoh:

```python
self.animation_timer += dt

if self.animation_timer >= self.animation_speed:
    self.current_frame += 1
```

---

## Animation States

Minimal:

```text
idle
walk
attack
hurt
death
```

---

## Direction States

```text
down
left
right
up
```

---

# 7. CAMERA SYSTEM

Kamera wajib menggunakan world coordinate.

Objek disimpan pada:

```python
world_x
world_y
```

Render menggunakan:

```python
screen_x = world_x - camera.x
screen_y = world_y - camera.y
```

---

## Smooth Camera

Gunakan interpolation:

```python
lerp()
```

atau

```python
camera += (target - camera) * smoothing
```

---

# 8. COLLISION SYSTEM

Collision menggunakan:

```python
pygame.Rect
```

---

Pisahkan:

Hitbox

```python
self.rect
```

Visual Sprite

```python
self.image
```

Jangan menggunakan ukuran sprite sebagai collision box.

---

# 9. INVENTORY & EQUIPMENT

Inventory wajib menyimpan object.

Contoh:

```python
inventory.add_item(
    Weapon("Iron Sword", 10)
)
```

Bukan:

```python
inventory.append("Sword")
```

---

Equipment Slot:

```text
weapon
helmet
chest
boots
ring
```

---

# 10. PROCEDURAL WORLD RULES

Map harus berbasis chunk.

Contoh:

```text
Chunk Size = 32 x 32 tile
```

---

Chunk harus:

Generate ketika pemain mendekat.

Unload ketika terlalu jauh.

---

Jangan menyimpan seluruh dunia dalam RAM.

Gunakan:

```python
loaded_chunks
```

---

# 11. PERFORMANCE RULES

Target:

```text
60 FPS
```

---

Hindari:

* Load image setiap frame
* Generate map setiap frame
* Membuat object berulang di game loop

---

Wajib:

Cache asset.

Contoh:

```python
AssetManager
```

---

# 12. DEBUGGING PROTOCOL (MANDATORY)

Saat bug dilaporkan, AI wajib mengecek urutan berikut:

## STEP 1

Update Loop

Apakah:

```python
update()
```

dipanggil sebelum:

```python
draw()
```

---

## STEP 2

Camera Offset

Apakah render menggunakan:

```python
world_position - camera_position
```

---

## STEP 3

Sprite Sheet

Apakah:

```text
48 x 48
```

sesuai dengan aset Craftpix.

---

## STEP 4

Collision

Pastikan:

```python
rect.colliderect()
```

menggunakan hitbox yang benar.

---

## STEP 5

Transparency

Pastikan:

```python
convert_alpha()
```

digunakan.

---

## STEP 6

Animation

Pastikan animasi menggunakan:

```python
dt
```

dan bukan FPS.

---

# 13. AI RESPONSE PROTOCOL

Saat memberikan solusi:

1. Jelaskan penyebab masalah.
2. Jelaskan perubahan yang dilakukan.
3. Berikan kode siap copy-paste.
4. Sebutkan file yang harus dimodifikasi.
5. Jangan memberikan pseudocode.

---

Contoh:

✅ BENAR

File:

```text
entities/player.py
```

Perubahan:

* Menambahkan state attack
* Memperbaiki frame reset saat animasi selesai

Kode:

```python
# kode lengkap
```

---

❌ SALAH

"Coba tambahkan logika seperti ini..."

(potongan kode tidak lengkap)

---

# 14. FEATURE IMPLEMENTATION WORKFLOW

Sebelum membuat fitur baru:

1. Analisis struktur project.
2. Cari class yang sudah ada.
3. Integrasikan ke class tersebut.
4. Hindari membuat file baru jika tidak diperlukan.
5. Hindari duplikasi logika.

---

# 15. VERSION ROADMAP

## v0.1.0

* Movement 4 arah
* Camera Follow

---

## v0.2.0

* Sprite Cutter
* Animation System

---

## v0.3.0

* Inventory
* Looting
* Equipment

---

## v0.4.0

* Procedural World
* Chunk Streaming

---

## v0.5.0

* Enemy AI
* Combat System

---

## v0.6.0

* Save & Load System

---

## v1.0.0

* Stable Playable RPG Prototype

---

Dokumen ini merupakan aturan wajib yang harus dipatuhi AI selama membantu pengembangan proyek RPG ini.
