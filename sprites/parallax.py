import os
import pygame
from settings import ASSETS_DIR, LAYER_SPEEDS, WORLD_SPEED

class ParallaxBackground:
    def __init__(self, width, height):
        self.layers = []
        self.size = (width, height)

        for name, speed in LAYER_SPEEDS.items():
            path = os.path.join(ASSETS_DIR, f"{name}.png")
            img = pygame.image.load(path).convert_alpha()

            # escala o background para caber na tela
            img = pygame.transform.scale(img, (width, height))

            self.layers.append({
                "img": img,
                "speed": speed,
                "x1": 0.0,
                "x2": float(width),
                "y": 0
            })

    def update(self, dt):
        for layer in self.layers:
            dx = WORLD_SPEED * layer["speed"] * dt
            layer["x1"] -= dx
            layer["x2"] -= dx

            if layer["x1"] <= -self.size[0]:
                layer["x1"] = layer["x2"] + self.size[0]
            if layer["x2"] <= -self.size[0]:
                layer["x2"] = layer["x1"] + self.size[0]

    def draw(self, screen):
        for layer in reversed(self.layers):
            screen.blit(layer["img"], (layer["x1"], layer["y"]))
            screen.blit(layer["img"], (layer["x2"], layer["y"]))