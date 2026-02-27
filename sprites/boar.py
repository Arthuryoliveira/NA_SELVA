
import os
import pygame
from settings import (
    ASSETS_DIR, WORLD_SPEED,
    BOAR_RUN_SPRITESHEET, BOAR_ATTACK_SPRITESHEET, BOAR_DEAD_SPRITESHEET,
    BOAR_SPRITE_COLS, BOAR_SPRITE_ROWS, BOAR_ROW,
    BOAR_DEAD_COLS, BOAR_DEAD_ROWS, BOAR_DEAD_ROW,
    BOAR_SCALE, BOAR_SPEED_FACTOR,
    BOAR_SPEED_INCREASE_EVERY, BOAR_SPEED_STEP, BOAR_SPEED_MAX_MULT,
    BOAR_HITBOX_SHRINK,
    BOAR_DEAD_TIME
)

class Boar(pygame.sprite.Sprite):
    def __init__(self, ground_y, screen_w, game_time):
        super().__init__()
        self.ground_y = ground_y
        self.screen_w = screen_w

        self.state = "run"
        self.timer = 0.0
        self.anim_t = 0.0
        self.anim_i = 0
        self.anim_speed = 0.07

        self.run_frames = self._load_row(BOAR_RUN_SPRITESHEET)
        self.attack_frames = self._load_row(BOAR_ATTACK_SPRITESHEET) or self.run_frames
        self.dead_frames = self._load_row_custom(
            BOAR_DEAD_SPRITESHEET, BOAR_DEAD_COLS, BOAR_DEAD_ROWS, BOAR_DEAD_ROW
        ) or self.run_frames

        self.frames = self.run_frames
        self.image = self.frames[0]
        self.rect = self.image.get_rect(midbottom=(screen_w + 120, ground_y))
        self._update_hitbox()

        # -------------------------
        # VELOCIDADE PROGRESSIVA
        # -------------------------

        # quantos "níveis" de dificuldade já passaram
        levels = int(game_time // BOAR_SPEED_INCREASE_EVERY)

        # multiplicador baseado no tempo
        time_mult = 1.0 + (levels * BOAR_SPEED_STEP)

        # limita a velocidade máxima
        time_mult = min(time_mult, BOAR_SPEED_MAX_MULT)

        self.speed = WORLD_SPEED * BOAR_SPEED_FACTOR * time_mult

    def _load_row(self, filename):
        path = os.path.join(ASSETS_DIR, filename)
        if not os.path.exists(path):
            surf = pygame.Surface((64, 64), pygame.SRCALPHA)
            return [surf]
        sheet = pygame.image.load(path).convert_alpha()
        fw = sheet.get_width() // BOAR_SPRITE_COLS
        fh = sheet.get_height() // BOAR_SPRITE_ROWS
        frames = []
        for c in range(BOAR_SPRITE_COLS):
            r = pygame.Rect(c * fw, BOAR_ROW * fh, fw, fh)
            frame = pygame.Surface((fw, fh), pygame.SRCALPHA)
            frame.blit(sheet, (0, 0), r)
            if BOAR_SCALE != 1.0:
                frame = pygame.transform.scale(frame, (int(fw * BOAR_SCALE), int(fh * BOAR_SCALE)))
            frames.append(frame)
        return frames

    def _load_row_custom(self, filename, cols, rows, row):
        path = os.path.join(ASSETS_DIR, filename)
        if not os.path.exists(path):
            surf = pygame.Surface((64, 64), pygame.SRCALPHA)
            return [surf]

        sheet = pygame.image.load(path).convert_alpha()
        fw = sheet.get_width() // cols
        fh = sheet.get_height() // rows

        # segurança: se row inválida, usa 0
        if row < 0 or row >= rows:
            row = 0

        frames = []
        for c in range(cols):
            r = pygame.Rect(c * fw, row * fh, fw, fh)
            frame = pygame.Surface((fw, fh), pygame.SRCALPHA)
            frame.blit(sheet, (0, 0), r)

            if BOAR_SCALE != 1.0:
                frame = pygame.transform.scale(
                    frame, (int(fw * BOAR_SCALE), int(fh * BOAR_SCALE))
                )

            frames.append(frame)

        return frames



    def _update_hitbox(self):
        self.hitbox = self.rect.copy()
        self.hitbox.inflate_ip(-BOAR_HITBOX_SHRINK * 2, -BOAR_HITBOX_SHRINK * 2)

    def set_dead(self):
        if self.state != "dead":
            self.state = "dead"
            self.image = self.dead_frames[0]
            self.frames = [self.image]
            self.anim_i = 0
            self.anim_t = 0.0

    def set_attack(self):
        if self.state != "attack":
            self.state = "attack"
            self.timer = 0.0
            self.frames = self.attack_frames
            self.anim_i = 0
            self.anim_t = 0.0

    def update(self, dt):
        if self.state == "run":
            self.rect.x -= int(self.speed * dt)
        elif self.state == "attack":
            self.rect.x -= int(self.speed * 0.3 * dt)
        elif self.state == "dead":
            pass

        self.anim_t += dt
        if self.anim_t >= self.anim_speed:
            self.anim_t = 0.0
            if self.state == "dead":
                if self.anim_i < len(self.frames) - 1:
                    self.anim_i += 1
            else:
                self.anim_i = (self.anim_i + 1) % len(self.frames)
            self.image = self.frames[self.anim_i]

        self._update_hitbox()

        if self.state == "dead":
            self.timer += dt
            if self.timer >= BOAR_DEAD_TIME:
                self.kill()

        if self.rect.right < 0:
            self.kill()


