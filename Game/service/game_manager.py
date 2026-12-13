import pygame
from ZaharPythonLearn.Game.service.game_vars import GameVars
from ZaharPythonLearn.Game.pipe import Pipe

class GameManager:
    screen = None
    clock = None
    running = True
    active_scene = None

    @staticmethod
    def init_game():
        GameManager.screen = pygame.display.set_mode((GameVars.WIDTH, GameVars.HEIGHT))
        pygame.display.set_caption("Самая лучшая игра")
        GameManager.clock = pygame.time.Clock()
        GameManager.active_scene = GameVars.scenes[0]()

        with open("record.txt", "a"):
            pass

        with open("record.txt", "r") as f:
            try:
                GameManager.record = int(f.read())
            except:
                GameManager.record = 0

    @staticmethod
    def switch_scene(scene_index=0):
        GameVars.objects_pool.clear()
        GameVars.event_objects.clear()
        Pipe.pipes_pool.clear()
        GameVars.GAME_OVER = False
        if scene_index >= len(GameVars.scenes) or scene_index < 0:
            scene_index = 0
        GameManager.active_scene = GameVars.scenes[scene_index]()

    @staticmethod
    def render():
        GameManager.screen.fill((255, 255, 255))
        for obj in GameVars.objects_pool:
            obj.render(GameManager.screen)

    @staticmethod
    def update(delta_time):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                GameManager.running = False
            else:
                for obj in GameVars.event_objects:
                    obj.handle_event(event)  # <--- ВОТ ЭТО ВАЖНО

        GameManager.active_scene.update(delta_time)
        for obj in GameVars.objects_pool:
            obj.update(delta_time)
