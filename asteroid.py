import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_LUMPINESS, ASTEROID_MAX_SPIN, ASTEROID_HEALTH, ASTEROID_HIT_FLASH_SECONDS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.health = ASTEROID_HEALTH.get(radius, 1)
        self.flash_timer = 0.0
        self.rotation = random.uniform(0, 360)
        self.spin = random.uniform(-ASTEROID_MAX_SPIN, ASTEROID_MAX_SPIN)
        vertex_count = random.randint(9, 14)
        self.outline = [
            pygame.Vector2(0, radius * random.uniform(1 - ASTEROID_LUMPINESS, 1 + ASTEROID_LUMPINESS / 2)).rotate(
                (i + random.uniform(-0.3, 0.3)) * 360 / vertex_count
            )
            for i in range(vertex_count)
        ]

    def draw(self, screen: pygame.Surface) -> None:
        points = [self.position + point.rotate(self.rotation) for point in self.outline]
        if self.flash_timer > 0:
            pygame.draw.polygon(screen, (255, 140, 90), points, LINE_WIDTH + 1)
        else:
            pygame.draw.polygon(screen, (255, 255, 255), points, LINE_WIDTH)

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
        log_event("asteroid_split")
        asteroid1 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        asteroid1.velocity = self.velocity.rotate(random.uniform(20, 50))*1.2
        asteroid2 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
        asteroid2.velocity = self.velocity.rotate(random.uniform(-20, -50))*1.2
