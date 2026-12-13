import pygame

class Platform:
    def __init__(self, x, y, width, height, color=(100, 100, 100)):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, surface, camera):
        pygame.draw.rect(surface, self.color, camera.apply(self.rect))
