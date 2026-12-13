import pygame
from ZaharPythonLearn.Game.service.gameobject import GameObject
from ZaharPythonLearn.Game.service import Vector2, Color, GameVars


class Text(GameObject):
    def __init__(self, position: Vector2, font_size, text, color: Color):
        GameVars.objects_pool.append(self)
        self.position = position
        self.font_size = font_size
        self.text = text
        self.color = color

        self.font = pygame.font.SysFont("Arial", self.font_size)
        self.text_surface = self.font.render(self.text, True, (self.color.r, self.color.g, self.color.b))

    def render(self, screen):
        screen.blit(self.text_surface, (self.position.x, self.position.y))

    def update(self, delta_time):
        pass

    def set_text(self, new_text):
        self.text = new_text
        self.text_surface = self.font.render(self.text, True, (self.color.r, self.color.g, self.color.b))
