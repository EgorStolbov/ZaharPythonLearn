import pygame
from ZaharPythonLearn.OnlineGame.client.consts import *

class Player:
    def __init__(self, x, y, player_id, color=(200, 50, 50), name="Player"):
        self.id = player_id
        self.name = name
        self.color = color
        self.size = 40
        self.rect = pygame.Rect(x, y, self.size, self.size)
        self.font = pygame.font.SysFont("Arial", 16)

        self.vx = 0
        self.vy = 0
        self.speed = 5
        self.jump_force = -13
        self.is_grounded = False

        self.score = 0

    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.vx = 0
        if keys[pygame.K_a]:
            self.vx = -self.speed
        if keys[pygame.K_d]:
            self.vx = self.speed
        if keys[pygame.K_SPACE] and self.is_grounded:
            self.vy = self.jump_force
            self.is_grounded = False

    def update_physics(self, platforms, other_players):
        self.vy += GRAVITY
        self.rect.x += self.vx
        self.collide_with_others(self.vx, 0, platforms, other_players)

        self.rect.y += self.vy
        self.collide_with_others(0, self.vy, platforms, other_players)

    def collide_with_others(self, vx, vy, platforms, other_players):
        obstacles = [p.rect for p in platforms] + [op.rect for op in other_players]
        for obstacle in obstacles:
            if self.rect.colliderect(obstacle):
                if vx > 0:
                    self.rect.right = obstacle.left
                elif vx < 0:
                    self.rect.left = obstacle.right
                if vy > 0:
                    self.rect.bottom = obstacle.top
                    self.vy = 0
                    self.is_grounded = True
                elif vy < 0:
                    self.rect.top = obstacle.bottom
                    self.vy = 0

    def update_from_network(self, x, y, color, name):
        self.rect.x = x
        self.rect.y = y
        self.color = color
        self.name = name

    def draw(self, surface, camera):
        pos = camera.apply(self.rect)
        pygame.draw.rect(surface, self.color, pos)
        text = self.font.render(self.name, True, (255, 255, 255))
        surface.blit(text, (pos.x, pos.y - 20))