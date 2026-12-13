import pygame
from ZaharPythonLearn.OnlineGame.client.consts import *


class Camera:
    def __init__(self, width, height):
        self.camera_rect = pygame.Rect(0, 0, width, height)
        self.width = width
        self.height = height

    def apply(self, target_rect):
        return target_rect.move(self.camera_rect.topleft)

    def update(self, target_player):
        target_x = -target_player.rect.centerx + int(WIDTH / 2)
        target_y = -target_player.rect.centery + int(HEIGHT / 2)

        lerp_speed = 0.07

        new_x = self.camera_rect.x + (target_x - self.camera_rect.x) * lerp_speed
        new_y = self.camera_rect.y + (target_y - self.camera_rect.y) * lerp_speed

        self.camera_rect = pygame.Rect(new_x, new_y, self.width, self.height)
