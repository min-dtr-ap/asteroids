import pygame
from circleshape import CircleShape
from shot import Shot
from bomb import Bomb
from constants import *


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
        self.levels = {kind: 0 for kind in POWERUPS}
        self.levels["bomb"] = PLAYER_START_BOMBS

    @property
    def is_immune(self) -> bool:
        return self.immunity_timer > 0

    @property
    def has_shield(self) -> bool:
        return self.levels["shield"] > 0

    def apply_powerup(self, kind: str) -> bool:
        if self.levels[kind] >= POWERUPS[kind][3]:
            return False
        self.levels[kind] += 1
        return True

    def absorb_hit(self) -> None:
        self.levels["shield"] -= 1
        self.immunity_timer = PLAYER_SHIELD_HIT_IMMUNITY_SECONDS

    def drop_bomb(self) -> bool:
        if self.levels["bomb"] <= 0:
            return False
        self.levels["bomb"] -= 1
        Bomb(self.position.x, self.position.y)
        return True

    def respawn(self) -> None:
        self.position = self.spawn_point.copy()
        self.velocity = pygame.Vector2(0, 0)
        self.rotation = 0.0
        self.immunity_timer = PLAYER_RESPAWN_IMMUNITY_SECONDS
        for kind in POWERUPS_LOST_ON_DEATH:
            self.levels[kind] = 0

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
        for i in range(self.levels["shield"]):
            pygame.draw.circle(screen, PLAYER_SHIELD_COLOR, self.position, self.radius + 8 + i * 5, 1)

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, thrust: float, dt: float) -> None:
        bonus = 1 + PLAYER_SPEED_BONUS_PER_LEVEL * self.levels["speed"]
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.velocity += forward * thrust * PLAYER_ACCELERATION * bonus * dt
        self.velocity *= PLAYER_DRAG ** dt
        max_speed = PLAYER_SPEED * bonus
        if self.velocity.length() > max_speed:
            self.velocity.scale_to_length(max_speed)
        self.position += self.velocity * dt

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return

        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS * PLAYER_FIRE_RATE_COOLDOWN_FACTOR ** self.levels["fire_rate"]
        bullets = 1 + 2 * self.levels["multishot"]
        spread = PLAYER_MULTISHOT_SPREAD_DEGREES
        if bullets > 1:
            spread = min(spread, PLAYER_MULTISHOT_MAX_ARC_DEGREES / (bullets - 1))
        for i in range(bullets):
            offset = (i - (bullets - 1) / 2) * spread
            shot = Shot(self.position.x, self.position.y)
            shot.velocity = pygame.Vector2(0, PLAYER_SHOOT_SPEED).rotate(self.rotation + offset)
            shot.damage = 1 + self.levels["damage"]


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
        thrust = 0.0
        if keys[pygame.K_w]:
            thrust += 1
        if keys[pygame.K_s]:
            thrust -= PLAYER_REVERSE_THRUST_FACTOR
        self.move(thrust, dt)
        self.wrap_position()
        if keys[pygame.K_SPACE] or pygame.mouse.get_pressed()[0]:
            self.shoot()
        if self.shoot_timer > 0:
            self.shoot_timer -= dt
        if self.immunity_timer > 0:
            self.immunity_timer -= dt