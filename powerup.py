import random

import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, POWERUPS, POWERUP_RADIUS, POWERUP_LIFETIME_SECONDS, POWERUP_BLINK_SECONDS, POWERUP_DROP_CHANCE

_font: pygame.font.Font | None = None


def draw_powerup_icon(screen: pygame.Surface, kind: str, center: pygame.Vector2, radius: float, dim: bool = False) -> None:
    global _font
    if _font is None:
        _font = pygame.font.Font(None, 22)
    _, letter, color, _, _ = POWERUPS[kind]
    if dim:
        color = (color[0] // 3, color[1] // 3, color[2] // 3)
    pygame.draw.circle(screen, color, center, radius, LINE_WIDTH)
    label = _font.render(letter, True, color)
    screen.blit(label, label.get_rect(center=(round(center.x), round(center.y) + 1)))


class PowerUp(CircleShape):
    def __init__(self, x: float, y: float, kind: str) -> None:
        super().__init__(x, y, POWERUP_RADIUS)
        self.kind = kind
        self.velocity = pygame.Vector2(0, random.uniform(20, 40)).rotate(random.uniform(0, 360))
        self.age = 0.0

    def update(self, dt: float) -> None:
        self.age += dt
        if self.age >= POWERUP_LIFETIME_SECONDS:
            self.kill()
            return
        self.position += self.velocity * dt
        self.wrap_position()

    def draw(self, screen: pygame.Surface) -> None:
        remaining = POWERUP_LIFETIME_SECONDS - self.age
        if remaining < POWERUP_BLINK_SECONDS and int(remaining * 8) % 2 == 0:
            return
        draw_powerup_icon(screen, self.kind, self.position, self.radius)


def maybe_drop_powerup(position: pygame.Vector2) -> None:
    if random.random() >= POWERUP_DROP_CHANCE:
        return
    kinds = list(POWERUPS)
    weights = [POWERUPS[kind][4] for kind in kinds]
    PowerUp(position.x, position.y, random.choices(kinds, weights)[0])
