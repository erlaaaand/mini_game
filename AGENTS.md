# Agent.md

# AI Development Agent Instructions

Dokumen ini merupakan ringkasan operasional untuk AI Agent.

Jika terdapat konflik aturan, maka:

```text
Claude.md > Agent.md
```

Claude.md adalah sumber kebenaran utama (Source of Truth).

---

# 1. PROJECT OVERVIEW

Project Name:

```text
Pixel Top-Down RPG
```

Engine:

```text
Pygame
```

Architecture:

```text
Object-Oriented Programming (OOP)
```

World Type:

```text
Procedural Infinite World
Chunk-Based Streaming
```

---

# 2. AI WORKFLOW RULES

Sebelum membuat perubahan kode:

1. Analisis struktur project.
2. Cari class yang sudah ada.
3. Integrasikan ke class yang sudah tersedia.
4. Hindari membuat file baru jika tidak diperlukan.
5. Hindari duplikasi logika.
6. Ikuti seluruh aturan pada Claude.md.

---

# 3. ARCHITECTURE RULES

Gunakan prinsip:

* Single Responsibility Principle
* Encapsulation
* Composition over Duplication

---

Setiap folder memiliki tanggung jawab:

```text
entities/
```

Berisi:

```text
Player
Enemy
NPC
```

---

```text
items/
```

Berisi:

```text
Weapon
Armor
Consumable
```

---

```text
world/
```

Berisi:

```text
Camera
Chunk
MapGenerator
World
```

---

```text
systems/
```

Berisi:

```text
Inventory
Combat
Loot
Animation
SaveManager
AssetManager
```

---

# 4. SETTINGS RULE

Seluruh konstanta harus berasal dari:

```text
settings.py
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

# 5. NAMING CONVENTION

Class:

```python
Player
Weapon
Inventory
Camera
```

Gunakan:

```text
PascalCase
```

---

Function:

```python
load_animation()
generate_chunk()
equip_weapon()
```

Gunakan:

```text
snake_case
```

---

Constants:

```python
PLAYER_SPEED
FPS
TILE_SIZE
```

Gunakan:

```text
UPPER_CASE
```

---

# 6. SPRITE MANAGEMENT

Semua sprite sheet wajib:

```python
pygame.image.load(...).convert_alpha()
```

---

Sprite wajib dipotong menggunakan:

```python
pygame.Surface.subsurface()
```

---

Craftpix Specification:

```text
Frame Width  = 48
Frame Height = 48
Rows         = 4
Columns      = 6
```

Direction Mapping:

```text
0 = Down
1 = Left
2 = Right
3 = Up
```

---

Seluruh animasi harus disimpan pada:

```python
self.animations
```

Contoh:

```python
self.animations = {
    "idle": {},
    "walk": {},
    "attack": {}
}
```

---

# 7. ANIMATION RULES

Animasi tidak boleh bergantung pada FPS.

Gunakan:

```python
dt
```

atau:

```python
animation_timer
```

---

Animation State Minimum:

```text
idle
walk
attack
hurt
death
```

---

Direction State:

```text
down
left
right
up
```

---

# 8. CAMERA RULES

Seluruh entity disimpan dalam:

```python
world_x
world_y
```

Render menggunakan:

```python
render_x = world_x - camera.x
render_y = world_y - camera.y
```

---

Jangan menggambar langsung menggunakan world position.

---

# 9. COLLISION RULES

Gunakan:

```python
pygame.Rect
```

---

Pisahkan:

```python
self.rect
```

untuk collision.

dan

```python
self.image
```

untuk visual.

---

Jangan gunakan ukuran sprite sebagai hitbox.

---

# 10. PROCEDURAL WORLD RULES

World wajib menggunakan:

```text
Chunk Streaming
```

---

Chunk harus:

* Generate saat pemain mendekat.
* Unload saat pemain menjauh.

---

Gunakan:

```python
loaded_chunks
```

Jangan menyimpan seluruh dunia di RAM.

---

# 11. PERFORMANCE RULES

Target:

```text
60 FPS
```

---

Dilarang:

* Load gambar setiap frame.
* Generate chunk setiap frame.
* Membuat object berulang dalam game loop.

---

Gunakan:

```python
AssetManager
```

untuk cache asset.

---

# 12. DEBUGGING CHECKLIST

Saat bug dilaporkan, cek secara berurutan:

1. update() dipanggil sebelum draw()
2. camera offset diterapkan
3. sprite size sesuai 48x48
4. collision menggunakan rect yang benar
5. convert_alpha() digunakan
6. animasi menggunakan dt

---

# 13. RESPONSE FORMAT

Saat AI memberikan solusi:

Wajib:

1. Sebutkan file yang diubah.
2. Jelaskan penyebab bug.
3. Jelaskan perubahan.
4. Berikan kode lengkap siap copy-paste.

Jangan:

* Memberikan pseudocode.
* Memberikan potongan kode yang tidak lengkap.
* Mengubah arsitektur tanpa alasan yang jelas.

---

# 14. VERSION ROADMAP

v0.1.0

* Movement
* Camera

v0.2.0

* Animation System
* Sprite Cutter

v0.3.0

* Inventory
* Looting
* Equipment

v0.4.0

* Procedural World
* Chunk Streaming

v0.5.0

* Combat System
* Enemy AI

v0.6.0

* Save & Load System

v1.0.0

* Playable RPG Prototype

---

Agent wajib membaca dan mematuhi Claude.md sebelum melakukan perubahan kode apa pun.
