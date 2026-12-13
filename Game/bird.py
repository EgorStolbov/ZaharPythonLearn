from ZaharPythonLearn.Game.service.gameobject import GameObject
from ZaharPythonLearn.Game.pipe import Pipe
import pygame
from ZaharPythonLearn.Game.service import *

class Bird(GameObject):
    def start(self):
        self.set_animation(["sprites/Bird.png", "sprites/Bird2.png", "sprites/Bird3.png", "sprites/Bird2.png"], 4)
        self.prev_keys = {}

    def update(self, delta_time):
        super().update(delta_time)
        keys = pygame.key.get_pressed()

        if keys[pygame.K_d]:
            self.velocity.x = 5
        elif keys[pygame.K_a]:
            self.velocity.x = -5
        else:
            self.velocity.x = 0

        if keys[pygame.K_SPACE] and not self.prev_keys.get(pygame.K_SPACE, False):
            self.velocity.y = 6

        self.prev_keys[pygame.K_SPACE] = keys[pygame.K_SPACE]
        

        if self.position.y < 0 or self.position.y > GameVars.HEIGHT - self.size.y:
            GameVars.GAME_OVER = True

        for pipe in Pipe.pipes_pool:
            if self.collider.colliderect(pipe.collider):
                GameVars.GAME_OVER = True

        if self.velocity.y >= 5:
            self.angle = max(min(45, self.angle + 7), -45)
        else:
            self.angle = max(min(45, self.angle - 0.7), -45)
