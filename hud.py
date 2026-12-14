import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, LINE_WIDTH, HUD_MARGIN, HUD_FONT_SIZE, HUD_LIFE_ICON_RADIUS, HUD_LIFE_ICON_SPACING, HUD_STATS_FONT_SIZE, HUD_STATS_LINE_HEIGHT, POWERUPS
from player import ship_triangle
from powerup import draw_powerup_icon


class Hud:
    def __init__(self) -> None:
        self.font = pygame.font.Font(None, HUD_FONT_SIZE)
        self.stats_font = pygame.font.Font(None, HUD_STATS_FONT_SIZE)

    def draw(self, screen: pygame.Surface, score: int, lives: int, levels: dict[str, int]) -> None:
        text = self.font.render(f"{score}", True, (255, 255, 255))
        screen.blit(text, text.get_rect(topright=(SCREEN_WIDTH - HUD_MARGIN, HUD_MARGIN)))

        for i in range(lives):
            center = pygame.Vector2(
                HUD_MARGIN + HUD_LIFE_ICON_RADIUS + i * HUD_LIFE_ICON_SPACING,
                HUD_MARGIN + HUD_LIFE_ICON_RADIUS,
            )
            pygame.draw.polygon(screen, (255, 255, 255), ship_triangle(center, 180, HUD_LIFE_ICON_RADIUS), LINE_WIDTH)

        self.draw_stats(screen, levels)

    def draw_stats(self, screen: pygame.Surface, levels: dict[str, int]) -> None:
        kinds = list(POWERUPS)
        for i, kind in enumerate(kinds):
            name, _, color, max_level, _ = POWERUPS[kind]
            level = levels[kind]
            y = SCREEN_HEIGHT - HUD_MARGIN - (len(kinds) - i) * HUD_STATS_LINE_HEIGHT + HUD_STATS_LINE_HEIGHT // 2
            draw_powerup_icon(screen, kind, pygame.Vector2(HUD_MARGIN + 10, y), 10, dim=level == 0)
            label = f"{name} {level}/{max_level}"
            if kind == "bomb":
                label += "  [E / right click]"
            text_color = color if level > 0 else (110, 110, 120)
            text = self.stats_font.render(label, True, text_color)
            screen.blit(text, text.get_rect(midleft=(HUD_MARGIN + 28, y)))
