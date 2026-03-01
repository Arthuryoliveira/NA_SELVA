
import pygame
from settings import COLOR_TEXT, MENU_WIDTH, MENU_HEIGHT

class GameOverScene:
    def __init__(self, game, time_seconds=0, kills=0):
        self.game = game
        self.time_seconds = int(time_seconds)
        self.kills = int(kills)
        self.font_big = pygame.font.Font(None, 64)
        self.font = pygame.font.Font(None, 32)

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.KEYDOWN and e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                from scenes.menu import MenuScene
                self.game.set_window(MENU_WIDTH, MENU_HEIGHT)
                self.game.change_scene(MenuScene(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((0, 0, 0))
        cx = screen.get_width() // 2
        cy = screen.get_height() // 2

        t = self.font_big.render("GAME OVER", True, (255, 80, 80))
        screen.blit(t, t.get_rect(center=(cx, cy - 80)))

        info = self.font.render(f"Tempo: {self.time_seconds}s   Javalis: {self.kills}", True, COLOR_TEXT)
        screen.blit(info, info.get_rect(center=(cx, cy)))

        hint = self.font.render("ENTER - Voltar ao menu", True, COLOR_TEXT)
        screen.blit(hint, hint.get_rect(center=(cx, cy + 70)))

