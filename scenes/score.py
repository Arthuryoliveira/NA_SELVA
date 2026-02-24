
import pygame
from settings import COLOR_TEXT, FONT_SIZE_SCORE, TOP_N, MENU_WIDTH, MENU_HEIGHT

class ScoreScene:
    def __init__(self, game):
        self.game = game
        self.font = pygame.font.Font(None, FONT_SIZE_SCORE)
        self.title_font = pygame.font.Font(None, FONT_SIZE_SCORE + 12)

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.KEYDOWN and e.key in (pygame.K_ESCAPE, pygame.K_RETURN, pygame.K_KP_ENTER):
                from scenes.menu import MenuScene
                self.game.set_window(MENU_WIDTH, MENU_HEIGHT)
                self.game.change_scene(MenuScene(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((10, 10, 12))
        cx = screen.get_width() // 2

        title = self.title_font.render("TOP 3", True, COLOR_TEXT)
        screen.blit(title, title.get_rect(center=(cx, 70)))

        rows = self.game.db.top_n(TOP_N)
        y = 140
        for idx in range(TOP_N):
            if idx < len(rows):
                r = rows[idx]
                name = r["name"]
                t = int(r["time_seconds"])
                kills = int(r["boars_killed"])
                line = f"{idx+1}. {name}  Tempo: {t}s  Javali: {kills}"
            else:
                line = f"{idx+1}. ----  Tempo: --  Javali: --"

            surf = self.font.render(line, True, COLOR_TEXT)
            screen.blit(surf, surf.get_rect(center=(cx, y)))
            y += 60

        hint = pygame.font.Font(None, 28).render("ESC/ENTER - Voltar", True, COLOR_TEXT)
        screen.blit(hint, (20, screen.get_height() - 40))

