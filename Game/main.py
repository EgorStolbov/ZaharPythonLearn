import pygame
pygame.init()

from ZaharPythonLearn.Game.service.game_manager import GameManager
from ZaharPythonLearn.Game.service import GameVars
from ZaharPythonLearn.Game.game_scene import GameScene
from ZaharPythonLearn.Game.menu_scene import MenuScene
from ZaharPythonLearn.Game.settings_scene import SettingsScene

GameVars.scenes = [MenuScene, GameScene, SettingsScene]
GameManager.init_game()

while GameManager.running:
    delta_time = GameManager.clock.tick(GameVars.FPS) / 1000

    GameManager.update(delta_time)
    GameManager.render()
    pygame.display.flip()

pygame.quit()
