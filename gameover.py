import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, GAME_OVER_FADE_SECONDS


class GameOverScreen:
    def __init__(self) -> None:
        self.title_font = pygame.font.Font(None, 110)
        self.score_font = pygame.font.Font(None, 56)
        self.hint_font = pygame.font.Font(None, 30)
        self.overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)

    def draw(self, screen: pygame.Surface, score: int, best: int, new_best: bool, elapsed: float) -> None:
        fade = min(1.0, elapsed / GAME_OVER_FADE_SECONDS)
        self.overlay.fill((0, 0, 0, int(170 * fade)))
        screen.blit(self.overlay, (0, 0))

        center_x = SCREEN_WIDTH // 2
        lines = [
            (self.title_font, "GAME OVER", (255, 90, 70), -90),
            (self.score_font, f"Final score: {score}", (255, 255, 255), 0),
            (self.hint_font, "New best!" if new_best else f"Best: {best}", (255, 220, 100) if new_best else (170, 170, 180), 50),
        ]
        for font, text, color, offset in lines:
            surface = font.render(text, True, color)
            surface.set_alpha(int(255 * fade))
            screen.blit(surface, surface.get_rect(center=(center_x, SCREEN_HEIGHT // 2 + offset)))

        if fade >= 1 and int(elapsed * 2) % 2 == 0:
            hint = self.hint_font.render("Press R or Enter to play again  -  Esc to quit", True, (200, 200, 210))
            screen.blit(hint, hint.get_rect(center=(center_x, SCREEN_HEIGHT // 2 + 130)))
