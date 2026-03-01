import random
import pygame

from settings import (
    MENU_WIDTH, MENU_HEIGHT,
    TOP_N,
    BIRD_SPAWN_MIN, BIRD_SPAWN_MAX,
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

        # -------------------------
        # TELA FIXA DO GAMEPLAY
        # -------------------------
        self.screen_w = 1000
        self.screen_h = 324
        self.game.set_window(self.screen_w, self.screen_h)

        # fundo
        self.bg = ParallaxBackground(self.screen_w, self.screen_h)

        # chão
        self.ground_y = int(self.screen_h * 0.86)

        # entidades
        self.player = Player(140, self.ground_y)
        self.boars = pygame.sprite.Group()
        self.birds = pygame.sprite.Group()

        # sistemas
        self.combat = Combat()
        self.hud = HUD(self.game.db)

        # run
        self.time_elapsed = 0.0
        self.kills = 0
        self.dead = False

        # -------------------------
        # BOAR spawn variado + progressivo
        # -------------------------
        self.boar_spawn_timer = 0.0
        self.boar_next_spawn = self._next_boar_spawn_time()

        # -------------------------
        # BIRD spawn variado (SEM progressão)
        # -------------------------
        self.bird_spawn_timer = 0.0
        self.bird_next_spawn = random.uniform(BIRD_SPAWN_MIN, BIRD_SPAWN_MAX)

    def handle_events(self, events):
        pass

    def _next_boar_spawn_time(self):
        from settings import (
            BOAR_SPAWN_MIN_START, BOAR_SPAWN_MAX_START,
            BOAR_SPAWN_MIN_LIMIT, BOAR_SPAWN_MAX_LIMIT,
            BOAR_SPAWN_DECREASE_EVERY, BOAR_SPAWN_STEP
        )

        levels = int(self.time_elapsed // BOAR_SPAWN_DECREASE_EVERY)

        min_spawn = BOAR_SPAWN_MIN_START - (levels * BOAR_SPAWN_STEP)
        max_spawn = BOAR_SPAWN_MAX_START - (levels * BOAR_SPAWN_STEP)

        min_spawn = max(min_spawn, BOAR_SPAWN_MIN_LIMIT)
        max_spawn = max(max_spawn, BOAR_SPAWN_MAX_LIMIT)

        return random.uniform(min_spawn, max_spawn)

    def update(self, dt):
        if self.dead:
            return

        self.time_elapsed += dt

        # -------------------------
        # BIRD spawn variado (sem progressão)
        # -------------------------
        self.bird_spawn_timer += dt
        if self.bird_spawn_timer >= self.bird_next_spawn:
            self.bird_spawn_timer = 0.0
            self.birds.add(Bird(self.screen_w))
            self.bird_next_spawn = random.uniform(BIRD_SPAWN_MIN, BIRD_SPAWN_MAX)

        # -------------------------
        # BOAR spawn variado + progressivo
        # -------------------------
        self.boar_spawn_timer += dt
        if self.boar_spawn_timer >= self.boar_next_spawn:
            self.boar_spawn_timer = 0.0
            self.boars.add(Boar(self.ground_y, self.screen_w, self.time_elapsed))
            self.boar_next_spawn = self._next_boar_spawn_time()

        # updates
        self.bg.update(dt)
        self.player.update(dt, self.screen_w)
        self.boars.update(dt)
        self.birds.update(dt)

        # colisões boar
        for boar in list(self.boars):
            result = self.combat.resolve_boar(self.player, boar)
            if result == "BOAR_DIED":
                self.kills += 1
            elif result == "PLAYER_DIED":
                self._finish_run()
                return

        # colisões bird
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