import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_RESPAWN_IMMUNITY_SECONDS, PLAYER_BLINK_INTERVAL_SECONDS


def ship_triangle(position: pygame.Vector2, rotation: float, radius: float) -> list[pygame.Vector2]:
    forward = pygame.Vector2(0, 1).rotate(rotation)
    right = pygame.Vector2(0, 1).rotate(rotation + 90) * radius / 1.5
    a = position + forward * radius
    b = position - forward * radius - right
    c = position - forward * radius + right
    return [a, b, c]


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.spawn_point = pygame.Vector2(x, y)
        self.rotation = 0.0
        self.shoot_timer = 0.0
        self.immunity_timer = 0.0

    @property
    def is_immune(self) -> bool:
        return self.immunity_timer > 0

    def respawn(self) -> None:
        self.position = self.spawn_point.copy()
        self.velocity = pygame.Vector2(0, 0)
        self.rotation = 0.0
        self.immunity_timer = PLAYER_RESPAWN_IMMUNITY_SECONDS

    def triangle(self) -> list[pygame.Vector2]:
        return ship_triangle(self.position, self.rotation, self.radius)

    def draw(self, screen: pygame.Surface) -> None:
        if self.is_immune and int(self.immunity_timer / PLAYER_BLINK_INTERVAL_SECONDS) % 2 == 0:
            return
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), LINE_WIDTH)

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return

        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, PLAYER_SHOOT_SPEED).rotate(self.rotation)


    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        if self.shoot_timer > 0:
            self.shoot_timer -= dt
        if self.immunity_timer > 0:
            self.immunity_timer -= dt