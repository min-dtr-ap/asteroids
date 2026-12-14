import math

import pygame
from circleshape import CircleShape, bounce
from constants import ASTEROID_MIN_RADIUS, ASTEROID_MAX_SPIN, ASTEROID_HEALTH, ASTEROID_SCORES, ASTEROID_HIT_FLASH_SECONDS, ASTEROID_RESTITUTION, ASTEROID_MATERIALS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float, material: str = "rock") -> None:
        super().__init__(x, y, radius)
        self.material = material
        props = ASTEROID_MATERIALS[material]
        self.health = math.ceil(ASTEROID_HEALTH.get(radius, 1) * props["health"])
        # fragments from the same split, ignored for bouncing until each pair has drifted apart once
        self.ignored: set[Asteroid] = set()
        self.flash_timer = 0.0
        self.rotation = random.uniform(0, 360)
        self.spin = random.uniform(-ASTEROID_MAX_SPIN, ASTEROID_MAX_SPIN)
        lumpiness = props["lumpiness"]
        vertex_count = random.randint(*props["vertices"])
        self.outline = [
            pygame.Vector2(0, radius * random.uniform(1 - lumpiness, 1 + lumpiness / 2)).rotate(
                (i + random.uniform(-0.3, 0.3)) * 360 / vertex_count
            )
            for i in range(vertex_count)
        ]

    @property
    def props(self) -> dict:
        return ASTEROID_MATERIALS[self.material]

    @property
    def mass(self) -> float:
        return self.radius ** 2 * self.props["density"]

    @property
    def score(self) -> int:
        return round(ASTEROID_SCORES.get(self.radius, 0) * self.props["score"])

    def draw(self, screen: pygame.Surface) -> None:
        points = [self.position + point.rotate(self.rotation) for point in self.outline]
        if self.flash_timer > 0:
            pygame.draw.polygon(screen, (255, 140, 90), points, self.props["line_width"] + 1)
        else:
            pygame.draw.polygon(screen, self.props["color"], points, self.props["line_width"])

    def damage(self, amount: int) -> bool:
        self.health -= amount
        self.flash_timer = ASTEROID_HIT_FLASH_SECONDS
        return self.health <= 0

    def update(self, dt: float) -> None:
        self.flash_timer -= dt
        self.position += self.velocity * dt
        self.rotation += self.spin * dt
        self.wrap_position()

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return  
        log_event("asteroid_split", material=self.material)
        pieces = self.props["pieces"]
        radius = max(ASTEROID_MIN_RADIUS, self.radius - ASTEROID_MIN_RADIUS * (pieces - 1))
        # pieces fan out across a wider arc the more there are, centered on the parent's heading
        arc = 70 + 25 * (pieces - 2)
        fragments = []
        for i in range(pieces):
            angle = (i / (pieces - 1) - 0.5) * arc + random.uniform(-10, 10)
            fragment = Asteroid(self.position.x, self.position.y, radius, self.material)
            fragment.velocity = self.velocity.rotate(angle) * 1.2
            fragments.append(fragment)
        for fragment in fragments:
            fragment.ignored = set(fragments) - {fragment}


def bounce_asteroids(asteroids: pygame.sprite.Group) -> None:
    items = asteroids.sprites()
    for i, a in enumerate(items):
        for b in items[i + 1:]:
            ignored = b in a.ignored
            if not a.collides_with(b):
                if ignored:
                    a.ignored.discard(b)
                    b.ignored.discard(a)
                continue
            if not ignored:
                bounce(a, b, a.mass, b.mass, ASTEROID_RESTITUTION)
