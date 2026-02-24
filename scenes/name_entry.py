import pygame
from settings import COLOR_TEXT, FONT_SIZE_SCORE, TOP_N, MENU_WIDTH, MENU_HEIGHT

class NameEntryScene:
    def __init__(self, game, time_seconds, kills):
        self.game = game
        self.time_seconds = int(time_seconds)
        self.kills = int(kills)
        self.font = pygame.font.Font(None, FONT_SIZE_SCORE)
        self.title_font = pygame.font.Font(None, FONT_SIZE_SCORE + 10)
        self.name = ""

    def handle_events(self, events):
        for e in events:
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_BACKSPACE:
                    self.name = self.name[:-1]
                elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    if len(self.name) == 4:
                        self.save()
                else:
                    ch = e.unicode.upper()
                    if "A" <= ch <= "Z" and len(self.name) < 4:
                        self.name += ch

    def save(self):
        self.game.db.insert_run(self.name, self.time_seconds, self.kills)
        from scenes.score import ScoreScene
        self.game.set_window(MENU_WIDTH, MENU_HEIGHT)
        self.game.change_scene(ScoreScene(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((10, 10, 12))
        cx = screen.get_width() // 2

        t = self.title_font.render("NOVO TOP 3!", True, COLOR_TEXT)
        screen.blit(t, t.get_rect(center=(cx, 80)))

        info = self.font.render(f"Tempo: {self.time_seconds}s   Javalis: {self.kills}", True, COLOR_TEXT)
        screen.blit(info, info.get_rect(center=(cx, 140)))

        prompt = self.font.render("Digite 4 letras:", True, COLOR_TEXT)
        screen.blit(prompt, prompt.get_rect(center=(cx, 220)))

        name_surf = self.title_font.render(self.name.ljust(4, "_"), True, COLOR_TEXT)
        screen.blit(name_surf, name_surf.get_rect(center=(cx, 280)))


