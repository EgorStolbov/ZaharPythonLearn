import pygame
from ZaharPythonLearn.Game.service.scene import Scene
from ZaharPythonLearn.Game.service.button import Button
from ZaharPythonLearn.Game.service import Vector2, Color, GameVars
from ZaharPythonLearn.Game.service.game_manager import GameManager
from ZaharPythonLearn.Game.service.text import Text
from ZaharPythonLearn.Game.service.gameobject import GameObject


class SettingsScene(Scene):
    def __init__(self):
        super().__init__()
        self.background = GameObject(Vector2(0, 0), Vector2(GameVars.WIDTH, GameVars.HEIGHT), "sprites/Background.png",
                                     False)
        self.title = Text(Vector2(150, 100), 50, "Settings", Color(255, 255, 255))

        self.music_text = Text(Vector2(50, 250), 30, f"Music: {int(GameVars.music_volume * 100)}%",
                               Color(255, 255, 255))
        self.music_minus = Button(Vector2(50, 300), Vector2(80, 60), "-", Color(149, 183, 80), Color(255, 255, 255))
        self.music_plus = Button(Vector2(350, 300), Vector2(80, 60), "+", Color(149, 183, 80), Color(255, 255, 255))

        def music_down():
            GameVars.music_volume = max(0.0, GameVars.music_volume - 0.1)
            pygame.mixer.music.set_volume(GameVars.music_volume)
            self.music_text.set_text(f"Music: {int(GameVars.music_volume * 100)}%")

        def music_up():
            GameVars.music_volume = min(1.0, GameVars.music_volume + 0.1)
            pygame.mixer.music.set_volume(GameVars.music_volume)
            self.music_text.set_text(f"Music: {int(GameVars.music_volume * 100)}%")

        self.music_minus.on_click(music_down)
        self.music_plus.on_click(music_up)

        self.sound_text = Text(Vector2(50, 450), 30, "Sound:", Color(255, 255, 255))
        initial_text = "ON" if GameVars.sound_enabled else "OFF"
        self.sound_toggle_btn = Button(Vector2((GameVars.WIDTH - 200) / 2, 500), Vector2(200, 60), initial_text,
                                       Color(149, 183, 80), Color(255, 255, 255))

        def toggle_sound():
            GameVars.sound_enabled = not GameVars.sound_enabled
            new_text = "ON" if GameVars.sound_enabled else "OFF"
            self.sound_toggle_btn.text = new_text
            self.sound_toggle_btn.text_surf = self.sound_toggle_btn.font.render(new_text, True,
                                                                                (self.sound_toggle_btn.text_color.r,
                                                                                 self.sound_toggle_btn.text_color.g,
                                                                                 self.sound_toggle_btn.text_color.b)
                                              )
            self.sound_toggle_btn.text_rect = self.sound_toggle_btn.text_surf.get_rect(
                center=self.sound_toggle_btn.rect.center
            )

        self.sound_toggle_btn.on_click(toggle_sound)

        self.back_btn = Button(Vector2((GameVars.WIDTH - 300) / 2, GameVars.HEIGHT - 150), Vector2(300, 100), "Back",
                               Color(149, 183, 80), Color(255, 255, 255))

        def on_click_back():
            GameManager.switch_scene(0)

        self.back_btn.on_click(on_click_back)

    def update(self, delta_time):
        mouse_pos = pygame.mouse.get_pos()
        self.music_minus.check_hover(mouse_pos)
        self.music_plus.check_hover(mouse_pos)
        self.sound_toggle_btn.check_hover(mouse_pos)
        self.back_btn.check_hover(mouse_pos)
