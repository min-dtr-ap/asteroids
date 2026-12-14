import random

import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


def bounce(a: "CircleShape", b: "CircleShape", mass_a: float, mass_b: float, restitution: float) -> None:
    """Pushes two overlapping circles apart and exchanges momentum along the line between their centers."""
    offset = b.position - a.position
    distance = offset.length()
    normal = offset / distance if distance > 0 else pygame.Vector2(1, 0).rotate(random.uniform(0, 360))
    total_mass = mass_a + mass_b

    overlap = a.radius + b.radius - distance
    if overlap > 0:
        a.position -= normal * overlap * (mass_b / total_mass)
        b.position += normal * overlap * (mass_a / total_mass)

    approach_speed = (b.velocity - a.velocity).dot(normal)
    if approach_speed < 0:
        impulse = -(1 + restitution) * approach_speed / (1 / mass_a + 1 / mass_b)
        a.velocity -= normal * (impulse / mass_a)
        b.velocity += normal * (impulse / mass_b)


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    def wrap_position(self) -> None:
        # wrap only once fully off-screen, so objects slide out one side before appearing on the other
        r = self.radius
        if self.position.x < -r:
            self.position.x += SCREEN_WIDTH + 2 * r
        elif self.position.x > SCREEN_WIDTH + r:
            self.position.x -= SCREEN_WIDTH + 2 * r
        if self.position.y < -r:
            self.position.y += SCREEN_HEIGHT + 2 * r
        elif self.position.y > SCREEN_HEIGHT + r:
            self.position.y -= SCREEN_HEIGHT + 2 * r

    def collides_with(self, other: "CircleShape") -> bool:
        return self.position.distance_to(other.position) <= self.radius + other.radius