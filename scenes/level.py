import pygame
from settings import (
    MENU_WIDTH, MENU_HEIGHT,
    BOAR_SPAWN_PER_SEC, BIRD_SPAWN_PER_SEC,
    TOP_N
)
from sprites.parallax import ParallaxBackground
from sprites.player import Player
from sprites.boar import Boar
from sprites.bird import Bird
from sprites.combat import Combat
from sprites.hud import HUD

class LevelScene:
    def __init__(self, game):
        self.game = game

        self.screen_w = 1000
        self.screen_h = 324
        self.game.set_window(self.screen_w, self.screen_h)

        self.bg = ParallaxBackground(self.screen_w, self.screen_h)

        self.ground_y = int(self.screen_h * 0.86)

        self.player = Player(140, self.ground_y)
        self.boars = pygame.sprite.Group()
        self.birds = pygame.sprite.Group()

        self.combat = Combat()
        self.hud = HUD(self.game.db)

        self.time_elapsed = 0.0
        self.kills = 0
        self.dead = False

        self.SPAWN_BOAR = pygame.USEREVENT + 10
        self.SPAWN_BIRD = pygame.USEREVENT + 11

        boar_ms = int(1000 / BOAR_SPAWN_PER_SEC) if BOAR_SPAWN_PER_SEC > 0 else 9999999
        bird_ms = int(1000 / BIRD_SPAWN_PER_SEC) if BIRD_SPAWN_PER_SEC > 0 else 9999999

        pygame.time.set_timer(self.SPAWN_BOAR, boar_ms)
        pygame.time.set_timer(self.SPAWN_BIRD, bird_ms)

    def handle_events(self, events):
        for e in events:
            if e.type == self.SPAWN_BOAR:
                self.boars.add(Boar(self.ground_y, self.screen_w))
            elif e.type == self.SPAWN_BIRD:
                self.birds.add(Bird(self.screen_w))

    def update(self, dt):
        if self.dead:
            return

        self.time_elapsed += dt

        self.bg.update(dt)

        self.player.update(dt, self.screen_w)

        self.boars.update(dt)
        self.birds.update(dt)

        for boar in list(self.boars):
            result = self.combat.resolve_boar(self.player, boar)
            if result == "BOAR_DIED":
                self.kills += 1
            elif result == "PLAYER_DIED":
                self._finish_run()
                return

        for bird in list(self.birds):
            if self.combat.hit_player_bird(self.player, bird):
                self._finish_run()
                return

    def _finish_run(self):
        self.dead = True
        t = int(self.time_elapsed)
        k = int(self.kills)

        top = self.game.db.top_n(TOP_N)
        qualifies = False
        if len(top) < TOP_N:
            qualifies = True
        else:
            last = top[-1]
            if k > int(last["boars_killed"]):
                qualifies = True
            elif k == int(last["boars_killed"]) and t > int(last["time_seconds"]):
                qualifies = True

        if qualifies:
            from scenes.name_entry import NameEntryScene
            self.game.set_window(MENU_WIDTH, MENU_HEIGHT)
            self.game.change_scene(NameEntryScene(self.game, t, k))
        else:
            from scenes.game_over import GameOverScene
            self.game.set_window(MENU_WIDTH, MENU_HEIGHT)
            self.game.change_scene(GameOverScene(self.game, t, k))

    def draw(self, screen):
        self.bg.draw(screen)
        self.boars.draw(screen)
        self.birds.draw(screen)
        self.player.draw(screen)

        self.hud.draw(screen, int(self.time_elapsed), self.kills)


