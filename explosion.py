import math
import random

import pygame
from constants import *


def _fade(color: tuple[int, int, int], amount: float) -> tuple[int, int, int]:
    return (int(color[0] * amount), int(color[1] * amount), int(color[2] * amount))


class Effect(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, lifetime: float) -> None:
        super().__init__(*self.containers)
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.lifetime = lifetime
        self.age = 0.0

    @property
    def remaining(self) -> float:
        return 1 - self.age / self.lifetime

    def update(self, dt: float) -> None:
        self.age += dt
        if self.age >= self.lifetime:
            self.kill()
            return
        self.position += self.velocity * dt
        self.velocity *= EXPLOSION_PARTICLE_DRAG ** dt


class Particle(Effect):
    def __init__(self, x: float, y: float, velocity: pygame.Vector2, color: tuple[int, int, int], size: float, lifetime: float) -> None:
        super().__init__(x, y, lifetime)
        self.velocity = velocity
        self.color = color
        self.size = size

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, _fade(self.color, self.remaining ** 0.5), self.position, max(1, self.size * self.remaining))


class Shockwave(Effect):
    def __init__(self, x: float, y: float, max_radius: float, color: tuple[int, int, int], lifetime: float = EXPLOSION_SHOCKWAVE_SECONDS) -> None:
        super().__init__(x, y, lifetime)
        self.max_radius = max_radius
        self.color = color

    def draw(self, screen: pygame.Surface) -> None:
        progress = 1 - (1 - self.age / self.lifetime) ** 3
        width = max(1, int(4 * self.remaining))
        pygame.draw.circle(screen, _fade(self.color, self.remaining), self.position, self.max_radius * progress, width)


class Debris(Effect):
    def __init__(self, start: pygame.Vector2, end: pygame.Vector2, velocity: pygame.Vector2, lifetime: float) -> None:
        center = (start + end) / 2
        super().__init__(center.x, center.y, lifetime)
        self.half = (end - start) / 2
        self.velocity = velocity
        self.spin = random.uniform(-360, 360)
        self.rotation = 0.0

    def update(self, dt: float) -> None:
        super().update(dt)
        self.rotation += self.spin * dt

    def draw(self, screen: pygame.Surface) -> None:
        half = self.half.rotate(self.rotation)
        pygame.draw.line(screen, _fade((255, 255, 255), self.remaining), self.position - half, self.position + half, LINE_WIDTH)


def _burst(position: pygame.Vector2, base_velocity: pygame.Vector2, count: int, speed: float, colors: tuple[tuple[int, int, int], ...]) -> None:
    for _ in range(count):
        direction = pygame.Vector2(1, 0).rotate(random.uniform(0, 360))
        velocity = base_velocity + direction * speed * random.uniform(0.2, 1.0)
        Particle(
            position.x,
            position.y,
            velocity,
            random.choice(colors),
            random.uniform(1.5, 3.5),
            random.uniform(0.4, EXPLOSION_PARTICLE_MAX_SECONDS),
        )


def explode_asteroid(position: pygame.Vector2, velocity: pygame.Vector2, radius: float, colors: tuple[tuple[int, int, int], ...] = EXPLOSION_ASTEROID_COLORS) -> None:
    count = int(radius * EXPLOSION_PARTICLES_PER_RADIUS)
    _burst(position, velocity * 0.5, count, 120 + radius * 3, colors)
    Shockwave(position.x, position.y, radius * 1.6, colors[1])


def spark(position: pygame.Vector2, velocity: pygame.Vector2) -> None:
    _burst(position, velocity * 0.5, 8, 150, EXPLOSION_ASTEROID_COLORS)


def ring(position: pygame.Vector2, radius: float, color: tuple[int, int, int]) -> None:
    Shockwave(position.x, position.y, radius, color)


def explode_bomb(position: pygame.Vector2) -> None:
    _burst(position, pygame.Vector2(0, 0), 160, BOMB_BLAST_RADIUS * 2.2, ((255, 255, 255), BOMB_COLOR, (255, 160, 255), (140, 60, 255)))
    Shockwave(position.x, position.y, BOMB_BLAST_RADIUS, BOMB_COLOR, 0.6)
    Shockwave(position.x, position.y, BOMB_BLAST_RADIUS * 0.6, (255, 255, 255), 0.35)


def explode_player(triangle: list[pygame.Vector2], position: pygame.Vector2) -> None:
    _burst(position, pygame.Vector2(0, 0), EXPLOSION_PLAYER_PARTICLES, 380, EXPLOSION_PLAYER_COLORS)
    Shockwave(position.x, position.y, 120, (255, 180, 80))
    for i in range(len(triangle)):
        start, end = triangle[i], triangle[(i + 1) % len(triangle)]
        outward = ((start + end) / 2 - position)
        if outward.length() > 0:
            outward.scale_to_length(random.uniform(40, 90))
        Debris(start, end, outward, random.uniform(1.2, EXPLOSION_DEBRIS_SECONDS))
