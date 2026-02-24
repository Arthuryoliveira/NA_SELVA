
import os
import pygame
from settings import (
    ASSETS_DIR, PLAYER_SPRITESHEET, PLAYER_SCALE,
    PLAYER_SPRITE_COLS, PLAYER_SPRITE_ROWS, PLAYER_WALK_ROW,
    PLAYER_IDLE_INDEX, PLAYER_ANIM_FPS,
    GRAVITY, JUMP_SPEED, PLAYER_SPEED
)

class Player:
    def __init__(self, x, ground_y):
        self.ground_y = ground_y
        self.vy = 0.0
        self.on_ground = True

        self.walk_frames = self._load_row(PLAYER_SPRITESHEET, PLAYER_WALK_ROW, PLAYER_SPRITE_COLS, PLAYER_SPRITE_ROWS, PLAYER_SCALE)
        if not self.walk_frames:
            self.walk_frames = [pygame.Surface((48, 48), pygame.SRCALPHA)]
        self.idle_frame = self.walk_frames[min(PLAYER_IDLE_INDEX, len(self.walk_frames) - 1)]

        self.image = self.idle_frame
        self.rect = self.image.get_rect(midbottom=(x, ground_y))

        self.anim_t = 0.0
        self.anim_i = 0

    def _load_row(self, filename, row, cols, rows, scale):
        path = os.path.join(ASSETS_DIR, filename)
        if not os.path.exists(path):
            return []
        sheet = pygame.image.load(path).convert_alpha()
        fw = sheet.get_width() // cols
        fh = sheet.get_height() // rows
        frames = []
        for c in range(cols):
            r = pygame.Rect(c * fw, row * fh, fw, fh)
            frame = pygame.Surface((fw, fh), pygame.SRCALPHA)
            frame.blit(sheet, (0, 0), r)
            if scale != 1.0:
                frame = pygame.transform.scale(frame, (int(fw * scale), int(fh * scale)))
            frames.append(frame)
        return frames

    def update(self, dt, screen_w):
        keys = pygame.key.get_pressed()
        moving = False

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= int(PLAYER_SPEED * dt)
            moving = True
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += int(PLAYER_SPEED * dt)
            moving = True

        if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.on_ground:
            self.vy = -JUMP_SPEED
            self.on_ground = False

        self.vy += GRAVITY * dt
        self.rect.y += int(self.vy * dt)

        if self.rect.bottom >= self.ground_y:
            self.rect.bottom = self.ground_y
            self.vy = 0.0
            self.on_ground = True

        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_w:
            self.rect.right = screen_w

        if moving and self.on_ground:
            self.anim_t += dt
            if self.anim_t >= 1.0 / max(1, PLAYER_ANIM_FPS):
                self.anim_t = 0.0
                self.anim_i = (self.anim_i + 1) % len(self.walk_frames)
            self.image = self.walk_frames[self.anim_i]
        else:
            self.image = self.idle_frame

    def draw(self, screen):
        screen.blit(self.image, self.rect)

