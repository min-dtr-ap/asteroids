import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_LIVES, ASTEROID_SCORES, GAME_OVER_DELAY_SECONDS, BOMB_BLAST_RADIUS, POWERUPS, POWERUP_MAXED_BONUS_SCORE, PLAYER_SHIELD_COLOR
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from starfield import Starfield
from hud import Hud
from explosion import Effect, explode_asteroid, explode_player, explode_bomb, spark, ring
from powerup import PowerUp, maybe_drop_powerup
from bomb import Bomb

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    try:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_CROSSHAIR)
    except pygame.error:
        pass

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    bombs = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, shots, drawable)
    Effect.containers = (updatable, drawable)
    PowerUp.containers = (updatable, powerups, drawable)
    Bomb.containers = (updatable, bombs, drawable)

    asteroidfield = AsteroidField(asteroids)
    starfield = Starfield()
    hud = Hud()
    score = 0
    lives = PLAYER_LIVES

    clock = pygame.time.Clock()
    dt = 0.0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    running = True
    game_over_timer = None

    def destroy_asteroid(asteroid: Asteroid, split: bool = True) -> None:
        nonlocal score
        score += ASTEROID_SCORES.get(asteroid.radius, 0)
        explode_asteroid(asteroid.position, asteroid.velocity, asteroid.radius)
        maybe_drop_powerup(asteroid.position)
        if split:
            asteroid.split()
        else:
            asteroid.kill()

    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif player.alive() and (
                (event.type == pygame.MOUSEBUTTONDOWN and event.button == 3)
                or (event.type == pygame.KEYDOWN and event.key == pygame.K_e)
            ):
                if player.drop_bomb():
                    log_event("bomb_dropped")

        if game_over_timer is not None:
            game_over_timer -= dt
            if game_over_timer <= 0:
                running = False

        starfield.update(dt)
        starfield.draw(screen)
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen)

        for bomb in bombs:
            if bomb.ready:
                log_event("bomb_detonated")
                explode_bomb(bomb.position)
                for asteroid in asteroids:
                    if bomb.position.distance_to(asteroid.position) <= BOMB_BLAST_RADIUS + asteroid.radius:
                        destroy_asteroid(asteroid, split=False)
                bomb.kill()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    shot.kill()
                    if asteroid.damage(shot.damage):
                        log_event("asteroid_shot")
                        destroy_asteroid(asteroid)
                    else:
                        spark(shot.position, asteroid.velocity)
                    break
            if not asteroid.alive():
                continue
            if player.alive() and not player.is_immune and player.collides_with(asteroid):
                if player.has_shield:
                    player.absorb_hit()
                    log_event("shield_hit", shields=player.levels["shield"])
                    ring(player.position, 60, PLAYER_SHIELD_COLOR)
                    destroy_asteroid(asteroid)
                    continue
                lives -= 1
                log_event("player_hit", lives=lives)
                explode_player(player.triangle(), player.position)
                if lives <= 0:
                    print(f"Game Over! Final score: {score}")
                    player.kill()
                    game_over_timer = GAME_OVER_DELAY_SECONDS
                else:
                    player.respawn()

        for powerup in powerups:
            if player.alive() and player.collides_with(powerup):
                if not player.apply_powerup(powerup.kind):
                    score += POWERUP_MAXED_BONUS_SCORE
                log_event("powerup_collected", kind=powerup.kind)
                ring(powerup.position, 40, POWERUPS[powerup.kind][2])
                powerup.kill()

        hud.draw(screen, score, lives, player.levels)
        pygame.display.flip()
        dt = clock.tick(60) / 1000.0

    pygame.quit()

if __name__ == "__main__":
    main()
