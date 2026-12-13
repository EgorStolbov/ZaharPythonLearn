import pygame

class Coin:
    def __init__(self, coin_id, x, y, radius=10):
        self.id = coin_id
        self.radius = radius
        self.collected = False
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)

    def draw(self, surface, camera):
        if self.collected:
            return
        pos = camera.apply(self.rect)
        pygame.draw.circle(surface, (255, 215, 0), pos.center, self.radius)
