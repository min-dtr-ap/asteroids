import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOOT_RADIUS, SHOT_LIFETIME_SECONDS

class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, SHOOT_RADIUS)
        self.lifetime = SHOT_LIFETIME_SECONDS
        self.damage = 1

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.wrap_position()
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
