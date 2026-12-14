import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, LINE_WIDTH, HUD_MARGIN, HUD_FONT_SIZE, HUD_LIFE_ICON_RADIUS, HUD_LIFE_ICON_SPACING, HUD_STATS_FONT_SIZE, HUD_STATS_LINE_HEIGHT, HUD_STATS_BAR_X, HUD_STATS_BAR_WIDTH, HUD_STATS_BAR_HEIGHT, HUD_STATS_BAR_GAP, POWERUPS, LEVEL_BANNER_SECONDS
from player import ship_triangle
from powerup import draw_powerup_icon


class Hud:
    def __init__(self) -> None:
        self.font = pygame.font.Font(None, HUD_FONT_SIZE)
        self.stats_font = pygame.font.Font(None, HUD_STATS_FONT_SIZE)
        self.banner_font = pygame.font.Font(None, 80)
        self.banner: tuple[str, str] | None = None
        self.banner_time = 0.0

    def show_banner(self, title: str, subtitle: str) -> None:
        self.banner = (title, subtitle)
        self.banner_time = LEVEL_BANNER_SECONDS

    def clear_banner(self) -> None:
        self.banner = None

    def update(self, dt: float) -> None:
        self.banner_time -= dt
        if self.banner_time <= 0:
            self.banner = None

    def draw(self, screen: pygame.Surface, score: int, lives: int, levels: dict[str, int], difficulty_level: int) -> None:
        text = self.font.render(f"{score}", True, (255, 255, 255))
        score_rect = text.get_rect(topright=(SCREEN_WIDTH - HUD_MARGIN, HUD_MARGIN))
        screen.blit(text, score_rect)
        level_text = self.stats_font.render(f"Level {difficulty_level}", True, (170, 170, 180))
        screen.blit(level_text, level_text.get_rect(topright=(score_rect.right, score_rect.bottom + 6)))
        self.draw_banner(screen)

        for i in range(lives):
            center = pygame.Vector2(
                HUD_MARGIN + HUD_LIFE_ICON_RADIUS + i * HUD_LIFE_ICON_SPACING,
                HUD_MARGIN + HUD_LIFE_ICON_RADIUS,
            )
            pygame.draw.polygon(screen, (255, 255, 255), ship_triangle(center, 180, HUD_LIFE_ICON_RADIUS), LINE_WIDTH)

        self.draw_stats(screen, levels)

    def draw_banner(self, screen: pygame.Surface) -> None:
        if self.banner is None:
            return
        title, subtitle = self.banner
        alpha = int(255 * min(1.0, self.banner_time))
        for font, text, color, y in (
            (self.banner_font, title, (255, 220, 100), SCREEN_HEIGHT // 4),
            (self.font, subtitle, (230, 230, 240), SCREEN_HEIGHT // 4 + 55),
        ):
            surface = font.render(text, True, color)
            surface.set_alpha(alpha)
            screen.blit(surface, surface.get_rect(center=(SCREEN_WIDTH // 2, y)))

    def draw_stats(self, screen: pygame.Surface, levels: dict[str, int]) -> None:
        kinds = list(POWERUPS)
        for i, kind in enumerate(kinds):
            name, _, color, max_level, _ = POWERUPS[kind]
            level = levels[kind]
            y = SCREEN_HEIGHT - HUD_MARGIN - (len(kinds) - i) * HUD_STATS_LINE_HEIGHT + HUD_STATS_LINE_HEIGHT // 2
            draw_powerup_icon(screen, kind, pygame.Vector2(HUD_MARGIN + 10, y), 10, dim=level == 0)
            text_color = color if level > 0 else (110, 110, 120)
            text = self.stats_font.render(name, True, text_color)
            screen.blit(text, text.get_rect(midleft=(HUD_MARGIN + 28, y)))
            self.draw_bar(screen, HUD_MARGIN + HUD_STATS_BAR_X, y, level, max_level, color)
            if kind == "bomb":
                hint = self.stats_font.render("E / right click", True, (110, 110, 120))
                screen.blit(hint, hint.get_rect(midleft=(HUD_MARGIN + HUD_STATS_BAR_X + HUD_STATS_BAR_WIDTH + 12, y)))

    def draw_bar(self, screen: pygame.Surface, x: int, y: int, level: int, max_level: int, color: tuple[int, int, int]) -> None:
        segment_width = (HUD_STATS_BAR_WIDTH - HUD_STATS_BAR_GAP * (max_level - 1)) / max_level
        dim = (color[0] // 4, color[1] // 4, color[2] // 4)
        for segment in range(max_level):
            rect = pygame.Rect(
                round(x + segment * (segment_width + HUD_STATS_BAR_GAP)),
                y - HUD_STATS_BAR_HEIGHT // 2,
                round(segment_width),
                HUD_STATS_BAR_HEIGHT,
            )
            if segment < level:
                pygame.draw.rect(screen, color, rect)
            else:
                pygame.draw.rect(screen, dim, rect, 1)
