import pygame
import pygame.font
from pygame.sprite import Sprite

POWERUP_LABELS = {
    "autofire": ("FIRE RATE +", (255, 220, 80)),
    "pierce": ("PIERCE!", (255, 80, 80)),
    "bullet": ("EXTRA BULLET +1", (120, 255, 160)),
    "speed": ("BULLET SPEED +", (100, 220, 255)),
    "double": ("DOUBLE SHOT", (140, 255, 140)),
    "triple": ("TRIPLE SHOT", (255, 190, 80)),
    "quadruple": ("QUADRUPLE SHOT", (220, 130, 255)),
}


class FloatingText(Sprite):

    _fonts = {}

    def __init__(self, screen, text, centerx, centery, color=(255, 255, 120), duration=90, font_size=20):
        super().__init__()
        self.screen = screen
        self.screen_rect = screen.get_rect()
        if font_size not in FloatingText._fonts:
            FloatingText._fonts[font_size] = pygame.font.Font("fonts/kenvector_future_thin2.ttf", font_size)
        font = FloatingText._fonts[font_size]

        self.base_image = font.render(text, True, color).convert_alpha()
        self.image = self.base_image.copy()
        self.rect = self.image.get_rect(center=(int(centerx), int(centery)))

        # keep text inside screen horizontal bounds
        if self.rect.left < 10:
            self.rect.left = 10
        elif self.rect.right > self.screen_rect.right - 10:
            self.rect.right = self.screen_rect.right - 10

        self.y = float(self.rect.y)
        self.age = 0
        self.duration = duration

    def update(self):
        self.age += 1
        self.y -= 0.8
        self.rect.y = int(self.y)

        if self.age >= self.duration:
            self.kill()
            return

        # fade out
        fade_start = self.duration // 2
        if self.age > fade_start:
            progress = (self.age - fade_start) / (self.duration - fade_start)
            alpha = max(0, int(255 * (1.0 - progress)))
            self.image = self.base_image.copy()
            self.image.set_alpha(alpha)
