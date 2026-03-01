import os
import random
import pygame
from settings import (
    ASSETS_DIR, WORLD_SPEED,
    BIRD_FLY_SPRITESHEET,
    BIRD_SCALE, BIRD_SPEED_FACTOR,
    BIRD_HITBOX_SHRINK,
    BIRD_Y_FIXED,
    BIRD_SPAWN_X_MIN, BIRD_SPAWN_X_MAX
)

class Bird(pygame.sprite.Sprite):
    def __init__(self, screen_w):
        super().__init__()

        # imagem única (sem animação)
        path = os.path.join(ASSETS_DIR, BIRD_FLY_SPRITESHEET)
        if os.path.exists(path):
            img = pygame.image.load(path).convert_alpha()
        else:
            img = pygame.Surface((48, 48), pygame.SRCALPHA)  # fallback

        if BIRD_SCALE != 1.0:
            w, h = img.get_width(), img.get_height()
            img = pygame.transform.scale(img, (int(w * BIRD_SCALE), int(h * BIRD_SCALE)))

        self.image = img

        # Y fixo (não varia)
        y = int(BIRD_Y_FIXED)

        # X pode variar só na "distância de entrada"
        spawn_offset_x = random.randint(int(BIRD_SPAWN_X_MIN), int(BIRD_SPAWN_X_MAX))
        self.rect = self.image.get_rect(midleft=(screen_w + spawn_offset_x, y))

        self.speed = WORLD_SPEED * BIRD_SPEED_FACTOR
        self._update_hitbox()

    def _update_hitbox(self):
        self.hitbox = self.rect.copy()
        self.hitbox.inflate_ip(-BIRD_HITBOX_SHRINK * 2, -BIRD_HITBOX_SHRINK * 2)

    def update(self, dt):
        self.rect.x -= int(self.speed * dt)
        self._update_hitbox()

        if self.rect.right < 0:
            self.kill()