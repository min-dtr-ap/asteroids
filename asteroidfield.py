import random
from collections.abc import Callable

import pygame
from asteroid import Asteroid
from difficulty import Difficulty
from constants import *

Edge = tuple[pygame.Vector2, Callable[[float], pygame.Vector2]]


class AsteroidField(pygame.sprite.Sprite):
    containers: pygame.sprite.Group

    edges: tuple[Edge, ...] = (
        (
            pygame.Vector2(1, 0),
            lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT),
        ),
        (
            pygame.Vector2(-1, 0),
            lambda y: pygame.Vector2(
                SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT
            ),
        ),
        (
            pygame.Vector2(0, 1),
            lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS),
        ),
        (
            pygame.Vector2(0, -1),
            lambda x: pygame.Vector2(
                x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS
            ),
        ),
    )

    def __init__(self, asteroids: pygame.sprite.Group, difficulty: Difficulty) -> None:
        pygame.sprite.Sprite.__init__(self, self.containers)
        self.asteroids = asteroids
        self.difficulty = difficulty
        self.spawn_timer = 0.0

    def spawn(
        self, radius: float, position: pygame.Vector2, velocity: pygame.Vector2, material: str
    ) -> None:
        asteroid = Asteroid(position.x, position.y, radius, material)
        asteroid.velocity = velocity

    def update(self, dt: float) -> None:
        self.spawn_timer += dt
        if self.spawn_timer > self.difficulty.spawn_interval:
            self.spawn_timer = 0
            if len(self.asteroids) >= self.difficulty.max_asteroids:
                return

            # spawn a new asteroid at a random edge
            edge = random.choice(self.edges)
            speed = random.randint(40, 100) * self.difficulty.speed_multiplier
            velocity = edge[0] * speed
            velocity = velocity.rotate(random.randint(-30, 30))
            kind = random.randint(1, self.difficulty.max_kind)
            radius = ASTEROID_MIN_RADIUS * kind
            weights = self.difficulty.material_weights()
            material = random.choices(list(weights), list(weights.values()))[0]
            # edges sit ASTEROID_MAX_RADIUS off-screen; any further out and wrapping would send it to the far side
            position = edge[1](random.uniform(0, 1)) + edge[0] * (ASTEROID_MAX_RADIUS - radius)
            self.spawn(radius, position, velocity, material)