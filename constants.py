SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
LINE_WIDTH = 2

PLAYER_RADIUS = 20
PLAYER_TURN_SPEED = 300
PLAYER_SPEED = 200
PLAYER_ACCELERATION = 400
PLAYER_REVERSE_THRUST_FACTOR = 0.5
# velocity multiplier per second while drifting
PLAYER_DRAG = 0.5
PLAYER_SHOOT_SPEED = 500
PLAYER_SHOOT_COOLDOWN_SECONDS = 0.3
SHOOT_RADIUS = 5
SHOT_LIFETIME_SECONDS = 1.2

ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE_SECONDS = 0.8
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS
# outline points sit between (1 - L) and (1 + L/2) times the radius; collisions still use the plain radius
ASTEROID_LUMPINESS = 0.3
ASTEROID_MAX_SPIN = 40
# no new asteroids spawn while this many (including fragments) are alive
ASTEROID_MAX_COUNT = 12

PLAYER_LIVES = 3
PLAYER_RESPAWN_IMMUNITY_SECONDS = 2.5
PLAYER_BLINK_INTERVAL_SECONDS = 0.1

# points awarded per asteroid radius; smaller asteroids are worth more
ASTEROID_SCORES = {60: 20, 40: 50, 20: 100}

# time for the final explosion to play before the game over screen appears
GAME_OVER_DELAY_SECONDS = 2.0
GAME_OVER_FADE_SECONDS = 0.6

# hits needed per asteroid radius
ASTEROID_HEALTH = {60: 3, 40: 2, 20: 1}
ASTEROID_HIT_FLASH_SECONDS = 0.08

POWERUP_DROP_CHANCE = 0.15
POWERUP_RADIUS = 14
POWERUP_LIFETIME_SECONDS = 10.0
POWERUP_BLINK_SECONDS = 3.0
POWERUP_MAXED_BONUS_SCORE = 250
# kind: (display name, icon letter, color, max level, drop weight)
POWERUPS = {
    "shield": ("Shield", "S", (80, 200, 255), 3, 3),
    "speed": ("Speed", ">", (100, 255, 120), 3, 3),
    "fire_rate": ("Fire rate", "F", (255, 230, 80), 3, 3),
    "multishot": ("Multishot", "M", (255, 150, 50), 2, 2),
    "damage": ("Damage", "D", (255, 80, 80), 2, 2),
    "bomb": ("Bombs", "B", (220, 90, 255), 5, 2),
}
# these are lost when a life is lost; shields are used up by then and bombs are kept
POWERUPS_LOST_ON_DEATH = ("speed", "fire_rate", "multishot", "damage")

PLAYER_START_BOMBS = 1
PLAYER_SPEED_BONUS_PER_LEVEL = 0.25
# shot cooldown is multiplied by this once per fire rate level
PLAYER_FIRE_RATE_COOLDOWN_FACTOR = 0.7
PLAYER_MULTISHOT_SPREAD_DEGREES = 12
PLAYER_SHIELD_HIT_IMMUNITY_SECONDS = 1.0
PLAYER_SHIELD_COLOR = (80, 200, 255)

BOMB_RADIUS = 8
BOMB_FUSE_SECONDS = 0.8
BOMB_BLAST_RADIUS = 260
BOMB_COLOR = (220, 90, 255)

# velocity multiplier per second, so particles slow down over time
EXPLOSION_PARTICLE_DRAG = 0.4
EXPLOSION_PARTICLE_MAX_SECONDS = 1.0
EXPLOSION_PARTICLES_PER_RADIUS = 1.0
EXPLOSION_PLAYER_PARTICLES = 90
EXPLOSION_SHOCKWAVE_SECONDS = 0.4
EXPLOSION_DEBRIS_SECONDS = 1.8
EXPLOSION_ASTEROID_COLORS = ((255, 255, 255), (200, 200, 210), (255, 200, 120), (180, 160, 140))
EXPLOSION_PLAYER_COLORS = ((255, 255, 255), (255, 220, 100), (255, 140, 40), (255, 80, 30))

HUD_MARGIN = 20
HUD_FONT_SIZE = 36
HUD_LIFE_ICON_RADIUS = 10
HUD_LIFE_ICON_SPACING = 28
HUD_STATS_FONT_SIZE = 24
HUD_STATS_LINE_HEIGHT = 26

STARFIELD_BASE_COLOR = (5, 5, 18)
STARFIELD_NEBULA_COLORS = ((90, 40, 140), (30, 70, 150), (140, 40, 90))
# (drift speed px/s, radius, count) per parallax layer
STARFIELD_LAYERS = ((8, 1, 80), (16, 1, 40), (30, 2, 15))