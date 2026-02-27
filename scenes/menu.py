import os
import pygame
from settings import (
    ASSETS_DIR, MENU_WIDTH, MENU_HEIGHT,
    COLOR_TEXT, COLOR_SELECTED, FONT_SIZE_MENU
)

class MenuScene:
    def __init__(self, game):
        self.game = game
        self.options = ["Iniciar", "Score", "Sair"]
        self.index = 0
        self.font = pygame.font.Font(None, FONT_SIZE_MENU)
        self.bg = None
        path = os.path.join(ASSETS_DIR, "menu_bg.png")
        if os.path.exists(path):
            img = pygame.image.load(path).convert_alpha()
            self.bg = pygame.transform.scale(img, (MENU_WIDTH, MENU_HEIGHT))

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.KEYDOWN:
                if e.key in (pygame.K_UP, pygame.K_w):
                    self.index = (self.index - 1) % len(self.options)
                elif e.key in (pygame.K_DOWN, pygame.K_s):
                    self.index = (self.index + 1) % len(self.options)
                elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    self.confirm()

    def confirm(self):
        choice = self.options[self.index]

        if choice == "Iniciar":
            from scenes.level import LevelScene
            self.game.change_scene(LevelScene(self.game))

        elif choice == "Score":
            from scenes.score import ScoreScene
            self.game.change_scene(ScoreScene(self.game))

        elif choice == "Sair":
            self.game.running = False

    def update(self, dt):
        pass

    def draw(self, screen):
        if self.bg:
            screen.blit(self.bg, (0, 0))
        else:
            screen.fill((15, 25, 20))

        cx = screen.get_width() // 2
        base_y = int(screen.get_height() * 0.62)

        for i, text in enumerate(self.options):
            color = COLOR_SELECTED if i == self.index else COLOR_TEXT
            surf = self.font.render(text, True, color)
            rect = surf.get_rect(center=(cx, base_y + i * 60))
            screen.blit(surf, rect)
