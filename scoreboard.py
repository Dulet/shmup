import pygame.font

class Scoreboard():
    """A class to report scoring information."""
    def __init__(self, ai_settings, screen, stats):
        """Initialize scorekeeping attributes."""
        self.screen = screen
        self.screen_rect = screen.get_rect()
        self.ai_settings = ai_settings
        self.stats = stats
        # Font settings for scoring information.
        self.text_color = (255, 255, 255)
        self.rolling_color = (255, 240, 140)
        self.font = pygame.font.Font('fonts/kenvector_future_thin2.ttf', 26)
        self.displayed_score = self.stats.score
        self._is_rolling = False
        # Prepare the initial score image.
        self.prep_score()

    def update(self):
        """Smoothly roll displayed_score toward stats.score like an arcade counter."""
        if self.displayed_score < self.stats.score:
            diff = self.stats.score - self.displayed_score
            step = max(1, int(diff * 0.12))
            self.displayed_score = min(self.stats.score, self.displayed_score + step)
            self._is_rolling = self.displayed_score < self.stats.score
            self.prep_score()
        elif self.displayed_score > self.stats.score:
            self.displayed_score = self.stats.score
            self._is_rolling = False
            self.prep_score()
        elif self._is_rolling:
            self._is_rolling = False
            self.prep_score()

    def prep_score(self):
        """Turn the score into a rendered image."""
        score_str = f"SCORE: {self.displayed_score}"
        color = self.rolling_color if self._is_rolling else self.text_color
        self.score_image = self.font.render(score_str, True, color,
                                            self.ai_settings.bg_color)
        # Display the score at the top right of the screen.
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 50

    def show_score(self):
        self.screen.blit(self.score_image, self.score_rect)