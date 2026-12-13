import pygame
from ZaharPythonLearn.Game.service.scene import Scene
from ZaharPythonLearn.Game.service.button import Button
from ZaharPythonLearn.Game.service import Vector2, Color, GameVars
from ZaharPythonLearn.Game.service.game_manager import GameManager
from ZaharPythonLearn.Game.service.gameobject import GameObject


class MenuScene(Scene):
    def __init__(self):
        super().__init__()
        self.background = GameObject(Vector2(0, 0), Vector2(GameVars.WIDTH, GameVars.HEIGHT), "sprites/Background.png",
                                     False)

        start_y = 300
        btn_x = (GameVars.WIDTH - 300) / 2

        self.play = Button(Vector2(btn_x, start_y), Vector2(300, 100), "Play", Color(149, 183, 80),
                           Color(255, 255, 255))

        def on_click_play():
            GameManager.switch_scene(1)

        self.play.on_click(on_click_play)

        self.settings = Button(Vector2(btn_x, start_y + 120), Vector2(300, 100), "Settings", Color(149, 183, 80),
                               Color(255, 255, 255))

        def on_click_settings():
            GameManager.switch_scene(2)

        self.settings.on_click(on_click_settings)

        self.exit = Button(Vector2(btn_x, start_y + 240), Vector2(300, 100), "Exit", Color(149, 183, 80),
                           Color(255, 255, 255))

        def on_click_exit():
            GameManager.running = False

        self.exit.on_click(on_click_exit)

    def update(self, delta_time):
        mouse_pos = pygame.mouse.get_pos()
        self.play.check_hover(mouse_pos)
        self.settings.check_hover(mouse_pos)
        self.exit.check_hover(mouse_pos)
