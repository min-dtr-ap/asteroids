import pygame
from circleshape import CircleShape
from constants import BOMB_RADIUS, BOMB_FUSE_SECONDS, BOMB_BLAST_RADIUS, BOMB_COLOR


class Bomb(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, BOMB_RADIUS)
        self.fuse = BOMB_FUSE_SECONDS

    @property
    def ready(self) -> bool:
        return self.fuse <= 0

    def update(self, dt: float) -> None:
        self.fuse -= dt

    def draw(self, screen: pygame.Surface) -> None:
        progress = 1 - max(self.fuse, 0) / BOMB_FUSE_SECONDS
        pygame.draw.circle(screen, (90, 40, 110), self.position, BOMB_BLAST_RADIUS * progress, 1)
        # blinks faster as the fuse burns down
        if int(progress ** 2 * 12) % 2 == 0:
            pygame.draw.circle(screen, BOMB_COLOR, self.position, self.radius)
        else:
            pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius)
