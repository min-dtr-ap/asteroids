import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_LIVES, ASTEROID_SCORES, GAME_OVER_DELAY_SECONDS
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from starfield import Starfield
from hud import Hud
from explosion import Effect, explode_asteroid, explode_player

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

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, shots, drawable)
    Effect.containers = (updatable, drawable)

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

    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if game_over_timer is not None:
            game_over_timer -= dt
            if game_over_timer <= 0:
                running = False

        starfield.update(dt)
        starfield.draw(screen)
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen)
        
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    score += ASTEROID_SCORES.get(asteroid.radius, 0)
                    explode_asteroid(asteroid.position, asteroid.velocity, asteroid.radius)
                    asteroid.split()
                    shot.kill()
                    break
            if player.alive() and not player.is_immune and asteroid.collides_with(player):
                lives -= 1
                log_event("player_hit", lives=lives)
                explode_player(player.triangle(), player.position)
                if lives <= 0:
                    print(f"Game Over! Final score: {score}")
                    player.kill()
                    game_over_timer = GAME_OVER_DELAY_SECONDS
                else:
                    player.respawn()

        hud.draw(screen, score, lives)
        pygame.display.flip()
        dt = clock.tick(60) / 1000.0

    pygame.quit()

if __name__ == "__main__":
    main()
