import pygame
from constants import SCREEN_WIDTH, LINE_WIDTH, HUD_MARGIN, HUD_FONT_SIZE, HUD_LIFE_ICON_RADIUS, HUD_LIFE_ICON_SPACING
from player import ship_triangle


class Hud:
    def __init__(self) -> None:
        self.font = pygame.font.Font(None, HUD_FONT_SIZE)

    def draw(self, screen: pygame.Surface, score: int, lives: int) -> None:
        text = self.font.render(f"{score}", True, (255, 255, 255))
        screen.blit(text, text.get_rect(topright=(SCREEN_WIDTH - HUD_MARGIN, HUD_MARGIN)))

        for i in range(lives):
            center = pygame.Vector2(
                HUD_MARGIN + HUD_LIFE_ICON_RADIUS + i * HUD_LIFE_ICON_SPACING,
                HUD_MARGIN + HUD_LIFE_ICON_RADIUS,
            )
            pygame.draw.polygon(screen, (255, 255, 255), ship_triangle(center, 180, HUD_LIFE_ICON_RADIUS), LINE_WIDTH)
