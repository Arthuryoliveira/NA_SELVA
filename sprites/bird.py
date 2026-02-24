
import os
import random
import pygame
from settings import (
    ASSETS_DIR, WORLD_SPEED,
    BIRD_FLY_SPRITESHEET,
    BIRD_SPRITE_COLS, BIRD_SPRITE_ROWS, BIRD_ROW,
    BIRD_SCALE, BIRD_SPEED_FACTOR,
    BIRD_HITBOX_SHRINK,
    BIRD_Y_MIN, BIRD_Y_MAX
)

class Bird(pygame.sprite.Sprite):
    def __init__(self, screen_w):
        super().__init__()
        self.frames = self._load_row(BIRD_FLY_SPRITESHEET)
        self.anim_t = 0.0
        self.anim_i = 0
        self.anim_speed = 0.08

        y = random.randint(BIRD_Y_MIN, BIRD_Y_MAX)
        self.image = self.frames[0]
        self.rect = self.image.get_rect(midleft=(screen_w + 120, y))
        self._update_hitbox()

        self.speed = WORLD_SPEED * BIRD_SPEED_FACTOR

    def _load_row(self, filename):
        path = os.path.join(ASSETS_DIR, filename)
        if not os.path.exists(path):
            surf = pygame.Surface((48, 48), pygame.SRCALPHA)
            return [surf]
        sheet = pygame.image.load(path).convert_alpha()
        fw = sheet.get_width() // BIRD_SPRITE_COLS
        fh = sheet.get_height() // BIRD_SPRITE_ROWS
        frames = []
        for c in range(BIRD_SPRITE_COLS):
            r = pygame.Rect(c * fw, BIRD_ROW * fh, fw, fh)
            frame = pygame.Surface((fw, fh), pygame.SRCALPHA)
            frame.blit(sheet, (0, 0), r)
            if BIRD_SCALE != 1.0:
                frame = pygame.transform.scale(frame, (int(fw * BIRD_SCALE), int(fh * BIRD_SCALE)))
            frames.append(frame)
        return frames

    def _update_hitbox(self):
        self.hitbox = self.rect.copy()
        self.hitbox.inflate_ip(-BIRD_HITBOX_SHRINK * 2, -BIRD_HITBOX_SHRINK * 2)

    def update(self, dt):
        self.rect.x -= int(self.speed * dt)

        self.anim_t += dt
        if self.anim_t >= self.anim_speed:
            self.anim_t = 0.0
            self.anim_i = (self.anim_i + 1) % len(self.frames)
            self.image = self.frames[self.anim_i]

        self._update_hitbox()

        if self.rect.right < 0:
            self.kill()
