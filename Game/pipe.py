from ZaharPythonLearn.Game.service.gameobject import GameObject
from random import randint
from ZaharPythonLearn.Game.service import *

class Pipe(GameObject):

    pipes_pool = []
    added_point = False

    def __init__(self, position, size, sprite_path, has_gravity = True):
        super().__init__(position, size, sprite_path, has_gravity)
        Pipe.pipes_pool.append(self)

    def start(self):
        self.velocity.x = -5

    def update(self, delta_time):
        super().update(delta_time)
        if Pipe.pipes_pool[0].position.x + Pipe.pipes_pool[0].size.x <= 0:
            delta_center = randint(-100, 100)
            Pipe.pipes_pool[0].position.y = -100 + delta_center
            Pipe.pipes_pool[1].position.y = 500 + delta_center

            Pipe.pipes_pool[0].position.x = GameVars.WIDTH
            Pipe.pipes_pool[1].position.x = GameVars.WIDTH

            Pipe.pipes_pool[0].added_point = False
            Pipe.pipes_pool[1].added_point = False

            Pipe.added_point = False

            Pipe.pipes_pool[0].velocity.x -= 0.5
            Pipe.pipes_pool[1].velocity.x -= 0.5
