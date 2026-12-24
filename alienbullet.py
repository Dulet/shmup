import math
from pygame.sprite import Sprite


class AlienBullet(Sprite):
    """Projectile fired downward by enemy alien ships."""

    def __init__(self, ai_settings, screen, alien, images, target_ship=None):
        super().__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        self.image = images.alien_bullet
        self.rect = self.image.get_rect()
        self.rect.centerx = alien.rect.centerx
        self.rect.top = alien.rect.bottom - 4

        self.x = float(self.rect.centerx)
        self.y = float(self.rect.centery)
        self.radius = 6

        speed = ai_settings.alien_bullet_speed
        self.vx = 0.0
        self.vy = float(speed)

        if alien.aimed_shots and target_ship is not None:
            dx = target_ship.rect.centerx - self.x
            dy = max(80.0, target_ship.rect.centery - self.y)
            dist = math.hypot(dx, dy)
            if dist > 0:
                # Gently aimed shot (capped horizontal velocity so it stays fair to dodge)
                vx = (dx / dist) * speed
                max_vx = speed * 0.5
                self.vx = max(-max_vx, min(max_vx, vx))
                self.vy = math.sqrt(max(1.0, speed * speed - self.vx * self.vx))

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.rect.centerx = int(self.x)
        self.rect.centery = int(self.y)

        if (
            self.rect.top > self.ai_settings.screen_height
            or self.rect.right < 0
            or self.rect.left > self.ai_settings.screen_width
        ):
            self.kill()

    def draw_bullet(self):
        self.screen.blit(self.image, self.rect)