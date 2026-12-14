import math
import random

import pygame
from constants import *


class Starfield:
    def __init__(self) -> None:
        self.background = self._render_background()
        self.stars = []
        for speed, size, count in STARFIELD_LAYERS:
            for _ in range(count):
                self.stars.append(
                    [
                        random.uniform(0, SCREEN_WIDTH),
                        random.uniform(0, SCREEN_HEIGHT),
                        speed,
                        size,
                        random.uniform(0, math.tau),
                    ]
                )
        self.time = 0.0

    def _render_background(self) -> pygame.Surface:
        surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        surface.fill(STARFIELD_BASE_COLOR)

        for _ in range(6):
            color = random.choice(STARFIELD_NEBULA_COLORS)
            radius = random.randint(150, 350)
            center = (
                random.randint(0, SCREEN_WIDTH),
                random.randint(0, SCREEN_HEIGHT),
            )
            glow = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
            for r in range(radius, 0, -4):
                alpha = int(55 * (1 - r / radius) ** 2)
                pygame.draw.circle(glow, (*color, alpha), (radius, radius), r)
            surface.blit(glow, (center[0] - radius, center[1] - radius))

        for _ in range(400):
            brightness = random.randint(40, 120)
            surface.set_at(
                (random.randrange(SCREEN_WIDTH), random.randrange(SCREEN_HEIGHT)),
                (brightness, brightness, brightness + 20),
            )
        return surface

    def update(self, dt: float) -> None:
        self.time += dt
        for star in self.stars:
            star[0] -= star[2] * dt
            if star[0] < 0:
                star[0] += SCREEN_WIDTH
                star[1] = random.uniform(0, SCREEN_HEIGHT)

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.background, (0, 0))
        for x, y, speed, size, phase in self.stars:
            twinkle = 0.65 + 0.35 * math.sin(self.time * 3 + phase)
            value = int(255 * twinkle)
            pygame.draw.circle(screen, (value, value, 255), (x, y), size)
