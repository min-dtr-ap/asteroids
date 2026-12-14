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
# largest size that can ever spawn; how many of these are in play depends on the difficulty level
ASTEROID_KINDS = 5
ASTEROID_SPAWN_RATE_SECONDS = 0.8
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS
ASTEROID_MAX_SPIN = 40
# at level 0, no new asteroids spawn while this many (including fragments) are alive
ASTEROID_MAX_COUNT = 12

PLAYER_LIVES = 3
PLAYER_RESPAWN_IMMUNITY_SECONDS = 2.5
PLAYER_BLINK_INTERVAL_SECONDS = 0.1

# points awarded per asteroid radius; smaller asteroids are worth more
ASTEROID_SCORES = {100: 10, 80: 15, 60: 20, 40: 50, 20: 100}

# time for the final explosion to play before the game over screen appears
GAME_OVER_DELAY_SECONDS = 2.0
GAME_OVER_FADE_SECONDS = 0.6

# hits needed per asteroid radius
ASTEROID_HEALTH = {100: 5, 80: 4, 60: 3, 40: 2, 20: 1}

# outline points sit between (1 - lumpiness) and (1 + lumpiness / 2) times the radius; collisions still use the plain radius.
# health and score are multiplied by the material's values; split pieces keep their parent's material,
# and each piece is `pieces - 1` sizes smaller so materials that split wider don't flood the screen
ASTEROID_MATERIALS = {
    "rock": {
        "name": "Rock", "color": (255, 255, 255), "line_width": 2, "health": 1.0, "score": 1.0,
        "pieces": 2, "density": 1.0, "lumpiness": 0.3, "vertices": (9, 14), "first_level": 1,
        "particles": ((255, 255, 255), (200, 200, 210), (255, 200, 120), (180, 160, 140)),
    },
    "iron": {
        "name": "Iron", "color": (150, 175, 210), "line_width": 4, "health": 2.0, "score": 2.0,
        "pieces": 2, "density": 2.0, "lumpiness": 0.12, "vertices": (12, 16), "first_level": 3,
        "particles": ((255, 255, 255), (150, 175, 210), (255, 170, 60), (110, 120, 140)),
    },
    "crystal": {
        "name": "Crystal", "color": (120, 230, 255), "line_width": 2, "health": 1.5, "score": 1.5,
        "pieces": 3, "density": 1.0, "lumpiness": 0.4, "vertices": (6, 8), "first_level": 4,
        "particles": ((255, 255, 255), (120, 230, 255), (190, 140, 255), (80, 160, 255)),
    },
}

# levels start at 1; a new level every DIFFICULTY_LEVEL_SECONDS of play, or sooner when the score passes the next threshold
DIFFICULTY_LEVEL_SECONDS = 45
DIFFICULTY_SCORE_THRESHOLDS = (1000, 2500, 4500, 7000, 10000, 14000, 19000, 25000, 32000)
DIFFICULTY_MAX_LEVEL = len(DIFFICULTY_SCORE_THRESHOLDS) + 1
DIFFICULTY_EXTRA_ASTEROIDS_PER_LEVEL = 3
# spawn interval is multiplied by this once per level
DIFFICULTY_SPAWN_INTERVAL_FACTOR = 0.93
DIFFICULTY_SPEED_BONUS_PER_LEVEL = 0.06
# level at which each asteroid size beyond the starting three can spawn
DIFFICULTY_SIZE_UNLOCK_LEVELS = {4: 2, 5: 5}
# a material's spawn weight grows by this each level after it unlocks; rock always has weight DIFFICULTY_ROCK_WEIGHT
DIFFICULTY_MATERIAL_WEIGHT_PER_LEVEL = 2
DIFFICULTY_MATERIAL_MAX_WEIGHT = 10
DIFFICULTY_ROCK_WEIGHT = 10
LEVEL_BANNER_SECONDS = 3.0
ASTEROID_HIT_FLASH_SECONDS = 0.08
# share of speed kept in asteroid-asteroid bounces; 1.0 is perfectly elastic
ASTEROID_RESTITUTION = 0.95
# damage an asteroid takes when the ship rams it
PLAYER_COLLISION_DAMAGE = 2

POWERUP_DROP_CHANCE = 0.15
POWERUP_RADIUS = 14
POWERUP_LIFETIME_SECONDS = 10.0
POWERUP_BLINK_SECONDS = 3.0
POWERUP_MAXED_BONUS_SCORE = 250
# kind: (display name, icon letter, color, max level, drop weight)
POWERUPS = {
    "shield": ("Shield", "S", (80, 200, 255), 5, 3),
    "speed": ("Speed", ">", (100, 255, 120), 5, 3),
    "fire_rate": ("Fire rate", "F", (255, 230, 80), 6, 3),
    "multishot": ("Multishot", "M", (255, 150, 50), 4, 2),
    "damage": ("Damage", "D", (255, 80, 80), 5, 2),
    "bomb": ("Bombs", "B", (220, 90, 255), 8, 2),
}
# these are lost when a life is lost; shields are used up by then and bombs are kept
POWERUPS_LOST_ON_DEATH = ("speed", "fire_rate", "multishot", "damage")

PLAYER_START_BOMBS = 1
PLAYER_SPEED_BONUS_PER_LEVEL = 0.2
# shot cooldown is multiplied by this once per fire rate level
PLAYER_FIRE_RATE_COOLDOWN_FACTOR = 0.8
PLAYER_MULTISHOT_SPREAD_DEGREES = 12
# bullets squeeze closer together once the fan would get wider than this
PLAYER_MULTISHOT_MAX_ARC_DEGREES = 72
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
HUD_STATS_BAR_X = 150
HUD_STATS_BAR_WIDTH = 140
HUD_STATS_BAR_HEIGHT = 10
HUD_STATS_BAR_GAP = 3

STARFIELD_BASE_COLOR = (5, 5, 18)
STARFIELD_NEBULA_COLORS = ((90, 40, 140), (30, 70, 150), (140, 40, 90))
# (drift speed px/s, radius, count) per parallax layer
STARFIELD_LAYERS = ((8, 1, 80), (16, 1, 40), (30, 2, 15))