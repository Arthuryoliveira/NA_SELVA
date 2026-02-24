import pygame
from settings import FPS, MENU_WIDTH, MENU_HEIGHT
from database import Database
from scenes.menu import MenuScene

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("NA SELVA")
        self.clock = pygame.time.Clock()
        self.db = Database()

        self.screen = pygame.display.set_mode((MENU_WIDTH, MENU_HEIGHT))
        self.running = True
        self.scene = MenuScene(self)

    def set_window(self, w, h):
        self.screen = pygame.display.set_mode((int(w), int(h)))

    def change_scene(self, scene):
        self.scene = scene

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    self.running = False

            self.scene.handle_events(events)
            self.scene.update(dt)
            self.scene.draw(self.screen)
            pygame.display.flip()

        pygame.quit()
