from constants import *


class Difficulty:
    def __init__(self) -> None:
        self.elapsed = 0.0
        self.level = 1

    def update(self, dt: float, score: int) -> bool:
        """Advances play time and returns True when this raised the level."""
        self.elapsed += dt
        time_steps = int(self.elapsed // DIFFICULTY_LEVEL_SECONDS)
        score_steps = sum(1 for threshold in DIFFICULTY_SCORE_THRESHOLDS if score >= threshold)
        level = min(DIFFICULTY_MAX_LEVEL, 1 + max(time_steps, score_steps))
        if level <= self.level:
            return False
        self.level = level
        return True

    @property
    def steps(self) -> int:
        return self.level - 1

    @property
    def max_asteroids(self) -> int:
        return ASTEROID_MAX_COUNT + DIFFICULTY_EXTRA_ASTEROIDS_PER_LEVEL * self.steps

    @property
    def spawn_interval(self) -> float:
        return ASTEROID_SPAWN_RATE_SECONDS * DIFFICULTY_SPAWN_INTERVAL_FACTOR ** self.steps

    @property
    def speed_multiplier(self) -> float:
        return 1 + DIFFICULTY_SPEED_BONUS_PER_LEVEL * self.steps

    @property
    def max_kind(self) -> int:
        return max([3] + [kind for kind, level in DIFFICULTY_SIZE_UNLOCK_LEVELS.items() if self.level >= level])

    def material_weights(self) -> dict[str, float]:
        weights = {}
        for material, props in ASTEROID_MATERIALS.items():
            if material == "rock":
                weights[material] = DIFFICULTY_ROCK_WEIGHT
            elif self.level >= props["first_level"]:
                levels_unlocked = self.level - props["first_level"] + 1
                weights[material] = min(DIFFICULTY_MATERIAL_MAX_WEIGHT, DIFFICULTY_MATERIAL_WEIGHT_PER_LEVEL * levels_unlocked)
        return weights

    def describe_level(self) -> str:
        news = [
            f"{props['name']} asteroids appear"
            for props in ASTEROID_MATERIALS.values()
            if props["first_level"] == self.level
        ]
        if self.level in DIFFICULTY_SIZE_UNLOCK_LEVELS.values():
            news.append("Bigger asteroids incoming")
        return "  -  ".join(news) if news else "More and faster asteroids"
