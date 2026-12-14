import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

OPTIONS = ("Resume", "Restart", "Quit")
OPTION_SPACING = 60


class PauseMenu:
    def __init__(self) -> None:
        self.title_font = pygame.font.Font(None, 96)
        self.option_font = pygame.font.Font(None, 52)
        self.hint_font = pygame.font.Font(None, 26)
        self.overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 160))
        self.selected = 0

    def open(self) -> None:
        self.selected = 0

    def option_rect(self, index: int) -> pygame.Rect:
        rect = pygame.Rect(0, 0, 260, 50)
        rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + index * OPTION_SPACING)
        return rect

    def option_at(self, position: tuple[int, int]) -> int | None:
        for i in range(len(OPTIONS)):
            if self.option_rect(i).collidepoint(position):
                return i
        return None

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """Returns the chosen option in lowercase, or None if nothing was chosen."""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "resume"
            if event.key in (pygame.K_UP, pygame.K_w):
                self.selected = (self.selected - 1) % len(OPTIONS)
            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.selected = (self.selected + 1) % len(OPTIONS)
            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                return OPTIONS[self.selected].lower()
        elif event.type == pygame.MOUSEMOTION:
            hovered = self.option_at(event.pos)
            if hovered is not None:
                self.selected = hovered
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            clicked = self.option_at(event.pos)
            if clicked is not None:
                return OPTIONS[clicked].lower()
        return None

    def draw(self, screen: pygame.Surface) -> None:
        screen.blit(self.overlay, (0, 0))
        panel = pygame.Rect(0, 0, 520, 420)
        panel.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20)
        pygame.draw.rect(screen, (10, 10, 24), panel, border_radius=12)
        pygame.draw.rect(screen, (70, 70, 100), panel, 2, border_radius=12)
        title = self.title_font.render("PAUSED", True, (255, 255, 255))
        screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 110)))

        for i, option in enumerate(OPTIONS):
            selected = i == self.selected
            color = (255, 220, 100) if selected else (170, 170, 180)
            label = f">  {option}  <" if selected else option
            text = self.option_font.render(label, True, color)
            screen.blit(text, text.get_rect(center=self.option_rect(i).center))

        hint = self.hint_font.render("W/S or arrows + Enter, or click  -  Esc to resume", True, (130, 130, 140))
        screen.blit(hint, hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 200)))
