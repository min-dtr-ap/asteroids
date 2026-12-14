import pygame
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_LIVES, GAME_OVER_DELAY_SECONDS, BOMB_BLAST_RADIUS, POWERUPS, POWERUP_MAXED_BONUS_SCORE, PLAYER_SHIELD_COLOR, PLAYER_COLLISION_DAMAGE
from player import Player
from asteroid import Asteroid, bounce_asteroids
from circleshape import bounce
from asteroidfield import AsteroidField
from shot import Shot
from starfield import Starfield
from hud import Hud
from gameover import GameOverScreen
from pausemenu import PauseMenu
from difficulty import Difficulty
from explosion import Effect, explode_asteroid, explode_player, explode_bomb, spark, ring
from powerup import PowerUp, maybe_drop_powerup
from bomb import Bomb


def play_round(
    screen: pygame.Surface,
    clock: pygame.time.Clock,
    starfield: Starfield,
    hud: Hud,
    game_over_screen: GameOverScreen,
    pause_menu: PauseMenu,
    best: int,
) -> tuple[int, bool]:
    """Plays until the player quits or picks an option on the game over screen. Returns (score, play_again)."""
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

    difficulty = Difficulty()
    asteroidfield = AsteroidField(asteroids, difficulty)
    hud.clear_banner()
    score = 0
    lives = PLAYER_LIVES

    dt = 0.0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    time_since_death = None
    paused = False

    def destroy_asteroid(asteroid: Asteroid, split: bool = True) -> None:
        nonlocal score
        score += asteroid.score
        explode_asteroid(asteroid.position, asteroid.velocity, asteroid.radius, asteroid.props["particles"])
        maybe_drop_powerup(asteroid.position)
        if split:
            asteroid.split()
        else:
            asteroid.kill()

    def resolve_collisions() -> None:
        nonlocal score, lives, time_since_death
        bounce_asteroids(asteroids)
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
                    health = asteroid.health
                    if asteroid.damage(shot.damage):
                        log_event("asteroid_shot")
                        destroy_asteroid(asteroid)
                    else:
                        spark(shot.position, asteroid.velocity)
                    # leftover damage lets the shot pierce on to the next asteroid
                    shot.damage -= health
                    if shot.damage <= 0:
                        shot.kill()
                    break
            if not asteroid.alive():
                continue
            if player.alive() and not player.is_immune and player.collides_with(asteroid):
                if asteroid.damage(PLAYER_COLLISION_DAMAGE):
                    log_event("asteroid_rammed")
                    destroy_asteroid(asteroid)
                else:
                    spark(player.position, asteroid.velocity)
                if player.has_shield:
                    player.absorb_hit()
                    log_event("shield_hit", shields=player.levels["shield"])
                    ring(player.position, 60, PLAYER_SHIELD_COLOR)
                    if asteroid.alive():
                        bounce(player, asteroid, player.radius ** 2, asteroid.mass, 1.0)
                    continue
                lives -= 1
                log_event("player_hit", lives=lives)
                explode_player(player.triangle(), player.position)
                if lives <= 0:
                    print(f"Game Over! Final score: {score}")
                    player.kill()
                    time_since_death = 0.0
                else:
                    player.respawn()

        for powerup in powerups:
            if player.alive() and player.collides_with(powerup):
                if not player.apply_powerup(powerup.kind):
                    score += POWERUP_MAXED_BONUS_SCORE
                log_event("powerup_collected", kind=powerup.kind)
                ring(powerup.position, 40, POWERUPS[powerup.kind][2])
                powerup.kill()

    while True:
        log_state()
        if time_since_death is not None and not paused:
            time_since_death += dt
        showing_game_over = time_since_death is not None and time_since_death >= GAME_OVER_DELAY_SECONDS

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return score, False
            if paused:
                action = pause_menu.handle_event(event)
                if action == "resume":
                    paused = False
                elif action == "restart":
                    return score, True
                elif action == "quit":
                    return score, False
            elif showing_game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_r, pygame.K_RETURN, pygame.K_KP_ENTER):
                        return score, True
                    if event.key == pygame.K_ESCAPE:
                        return score, False
            elif (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE) or event.type == pygame.WINDOWFOCUSLOST:
                paused = True
                pause_menu.open()
            elif player.alive() and (
                (event.type == pygame.MOUSEBUTTONDOWN and event.button == 3)
                or (event.type == pygame.KEYDOWN and event.key == pygame.K_e)
            ):
                if player.drop_bomb():
                    log_event("bomb_dropped")

        if not paused:
            starfield.update(dt)
            hud.update(dt)
            if player.alive() and difficulty.update(dt, score):
                log_event("level_up", level=difficulty.level)
                hud.show_banner(f"LEVEL {difficulty.level}", difficulty.describe_level())
            updatable.update(dt)
        starfield.draw(screen)
        for sprite in drawable:
            sprite.draw(screen)
        if not paused:
            resolve_collisions()

        hud.draw(screen, score, lives, player.levels, difficulty.level)
        if showing_game_over:
            game_over_screen.draw(screen, score, max(score, best), best > 0 and score > best, time_since_death - GAME_OVER_DELAY_SECONDS)
        if paused:
            pause_menu.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000.0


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

    clock = pygame.time.Clock()
    starfield = Starfield()
    hud = Hud()
    game_over_screen = GameOverScreen()
    pause_menu = PauseMenu()
    best = 0

    while True:
        score, play_again = play_round(screen, clock, starfield, hud, game_over_screen, pause_menu, best)
        best = max(best, score)
        if not play_again:
            break

    pygame.quit()

if __name__ == "__main__":
    main()
