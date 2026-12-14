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


def _closest_point_on_segment(point: pygame.Vector2, a: pygame.Vector2, b: pygame.Vector2) -> pygame.Vector2:
    ab = b - a
    t = max(0.0, min(1.0, (point - a).dot(ab) / ab.length_squared()))
    return a + ab * t


def _point_in_triangle(point: pygame.Vector2, triangle: list[pygame.Vector2]) -> bool:
    a, b, c = triangle
    d1 = (b - a).cross(point - a)
    d2 = (c - b).cross(point - b)
    d3 = (a - c).cross(point - c)
    has_negative = d1 < 0 or d2 < 0 or d3 < 0
    has_positive = d1 > 0 or d2 > 0 or d3 > 0
    return not (has_negative and has_positive)


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.spawn_point = pygame.Vector2(x, y)
        self.rotation = 0.0
        self.shoot_timer = 0.0
        self.immunity_timer = 0.0
        self.mouse_aim = False
        self.last_mouse_pos = pygame.mouse.get_pos()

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

    def collides_with(self, other: CircleShape) -> bool:
        triangle = self.triangle()
        if _point_in_triangle(other.position, triangle):
            return True
        for i in range(3):
            closest = _closest_point_on_segment(other.position, triangle[i], triangle[(i + 1) % 3])
            if other.position.distance_to(closest) <= other.radius:
                return True
        return False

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


    def aim_at(self, target: pygame.Vector2) -> None:
        direction = target - self.position
        if direction.length_squared() > 0:
            self.rotation = pygame.Vector2(0, 1).angle_to(direction)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        mouse_pos = pygame.mouse.get_pos()
        if mouse_pos != self.last_mouse_pos:
            self.mouse_aim = True
            self.last_mouse_pos = mouse_pos

        if keys[pygame.K_a]:
            self.mouse_aim = False
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.mouse_aim = False
            self.rotate(dt)
        if self.mouse_aim and pygame.mouse.get_focused():
            self.aim_at(pygame.Vector2(mouse_pos))
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        self.wrap_position()
        if keys[pygame.K_SPACE] or pygame.mouse.get_pressed()[0]:
            self.shoot()
        if self.shoot_timer > 0:
            self.shoot_timer -= dt
        if self.immunity_timer > 0:
            self.immunity_timer -= dt