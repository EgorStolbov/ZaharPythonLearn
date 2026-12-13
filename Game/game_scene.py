import pygame
from ZaharPythonLearn.Game.service.scene import Scene
from ZaharPythonLearn.Game.service.gameobject import GameObject
from ZaharPythonLearn.Game.bird import Bird
from ZaharPythonLearn.Game.pipe import Pipe
from ZaharPythonLearn.Game.score import Score
from ZaharPythonLearn.Game.service.game_vars import GameVars
from ZaharPythonLearn.Game.service.game_manager import GameManager
from ZaharPythonLearn.Game.service.vector import Vector2
from ZaharPythonLearn.Game.service.color import Color


class GameScene(Scene):
    def __init__(self):
        super().__init__()
        self.background = GameObject(Vector2(0, 0), Vector2(GameVars.WIDTH, GameVars.HEIGHT), "sprites/Background.png",
                                     False)

        self.bird = Bird(Vector2(50, 20), Vector2(70, 50), "sprites/Bird.png")

        self.pipe_top = Pipe(Vector2(600, -100), Vector2(100, 400), "sprites/Enemy.png", False)
        self.pipe_bottom = Pipe(Vector2(600, 500), Vector2(100, 400), "sprites/Enemy.png", False)
        self.pipe_bottom.flip(False, True)

        self.score = Score(Vector2(250, 0), 50, Color(255, 255, 0), 0, GameVars.record)

        self.death_sound = pygame.mixer.Sound("audio/mario-smert.mp3")
        self.death_sound.set_volume(0.1)

        if GameVars.sound_enabled:
            pygame.mixer.music.play(-1)

    def update(self, delta_time):
        if GameVars.GAME_OVER:
            pygame.mixer.music.stop()
            if GameVars.sound_enabled:
                self.death_sound.play()
            current_score = self.score.score
            if current_score > GameVars.record:
                with open("record.txt", "w") as f:
                    f.write(str(current_score))
                GameVars.record = current_score
                self.score.record = GameVars.record
            GameVars.GAME_OVER = False
            GameManager.switch_scene(0)

        # Проверяем очки (исправленный код)
        if self.pipe_top.position.x + self.pipe_top.size.x <= self.bird.position.x and not self.pipe_top.added_point:
            self.score.set_score(self.score.score + 1)
            self.pipe_top.added_point = True

    def regenerate_objects(self):
        self.bird.position = Vector2(50, 20)
        self.bird.velocity = Vector2(0, 0)
        self.bird.angle = 0
        self.pipe_top.position = Vector2(600, -100)
        self.pipe_bottom.position = Vector2(600, 500)
        self.pipe_top.start()
        self.pipe_bottom.start()
        self.score.set_score(0)
