import pygame
from settings import COLOR_TEXT, FONT_SIZE_HUD

class HUD:
    def __init__(self, db):
        self.db = db
        self.font = pygame.font.Font(None, FONT_SIZE_HUD)

    def draw(self, screen, time_seconds, kills):
        record = self.db.record_kills()

        left_x = 12
        top_y = 10

        t1 = self.font.render(f"Tempo: {time_seconds}s", True, COLOR_TEXT)
        t2 = self.font.render(f"Pontos: {kills}", True, COLOR_TEXT)

        screen.blit(t1, (left_x, top_y))
        screen.blit(t2, (left_x, top_y + 26))

        r = self.font.render(f"Record: {record}", True, COLOR_TEXT)
        screen.blit(r, (screen.get_width() - r.get_width() - 12, top_y))
