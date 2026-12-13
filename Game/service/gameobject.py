import pygame
from ZaharPythonLearn.Game.service import *

class GameObject:
    DELTA_POS = 50

    def __init__(self, position: Vector2, size: Vector2, sprite_path: str, has_gravity: bool = True):
        GameVars.objects_pool.append(self)
        self.position = position
        self.size = size
        self.sprite_path = sprite_path
        self.velocity = Vector2(0, 0)
        self.has_gravity = has_gravity
        self.sprite = pygame.image.load(sprite_path).convert_alpha()
        self.sprite = pygame.transform.scale(self.sprite, (size.x, size.y))
        self.flip_x = False
        self.flip_y = False
        self.animation_frames = None
        self.animation_time = 0
        self.current_frame = 0
        self.collider = pygame.Rect(self.position.x, self.position.y, self.size.x, self.size.y)
        self.angle = 0
        self.start()

    def render(self, screen):
        self.collider = pygame.Rect(self.position.x, self.position.y, self.size.x, self.size.y)
        if self.animation_frames != None:
            if self.animation_time > 1 / self.animation_speed:
                self.animation_time = 0
                self.current_frame +=1
                if self.current_frame >= len(self.animation_frames):
                    self.current_frame = 0
            self.sprite = self.animation_frames[self.current_frame]
        rotated_sprite = pygame.transform.rotate(self.sprite, self.angle)
        screen.blit(rotated_sprite, self.collider)
        # pygame.draw.rect(screen, (255, 0, 0), self.collider, 2)

    def start(self):
        pass

    def update(self, delta_time):
        if self.has_gravity:
            self.velocity.y -= 10 * delta_time
        self.position.x += self.velocity.x * GameObject.DELTA_POS * delta_time
        self.position.y -= self.velocity.y * GameObject.DELTA_POS * delta_time
        self.animation_time += delta_time

    def flip(self, flip_x, flip_y):
        self.flip_x = flip_x
        self.flip_y = flip_y
        self.sprite = pygame.transform.flip(self.sprite, flip_x, flip_y)

    def set_animation(self, frames: list[str], animation_speed: float):
        self.animation_frames = []
        for frame_path in frames:
            sprite = pygame.image.load(frame_path).convert_alpha()
            sprite = pygame.transform.scale(sprite, (self.size.x, self.size.y))
            self.animation_frames.append(sprite)
        self.animation_speed = animation_speed
