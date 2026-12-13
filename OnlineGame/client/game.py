import asyncio
import json
import pygame
import websockets
import sys
from ZaharPythonLearn.OnlineGame.client.consts import *
from ZaharPythonLearn.OnlineGame.client.player import Player
from ZaharPythonLearn.OnlineGame.client.camera import Camera
from ZaharPythonLearn.OnlineGame.client.game_platform import Platform
from ZaharPythonLearn.OnlineGame.client.coin import Coin

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(GAME_NAME)
        self.font = pygame.font.SysFont("Arial", 20)
        self.my_id = None
        self.local_player = Player(100, 300, "local")
        self.remote_players = {}
        self.camera = Camera(WIDTH, HEIGHT)
        self.running = True
        self.coins = {}

        self.platforms = [
            Platform(0, 550, 2000, 50, (80, 80, 80)),
            Platform(300, 450, 200, 20, (120, 80, 40)),
            Platform(600, 350, 250, 20, (120, 80, 40)),
            Platform(950, 250, 200, 20, (120, 80, 40)),
            Platform(100, 250, 150, 20, (120, 80, 40)),
        ]


    async def network_loop(self):
        try:
            async with websockets.connect("ws://localhost:8765") as websocket:
                self.websocket = websocket
                async for message in websocket:
                    data = json.loads(message)
                    if data["type"] == "init":
                        self.my_id = data["id"]
                        self.local_player.id = self.my_id
                        self.local_player.name = data["name"]
                        self.local_player.color = data["color"]
                        self.coins = {c["id"]: Coin(c["id"], c["x"], c["y"]) for c in data.get("coins", [])}

                    elif data["type"] == "state":
                        server_players = data["players"]
                        active_ids = set(server_players.keys()) - {self.my_id}
                        self.remote_players = {k: v for k, v in self.remote_players.items() if k in active_ids}

                        for p_id in active_ids:
                            p = server_players[p_id]
                            if p_id not in self.remote_players:
                                self.remote_players[p_id] = Player(p["x"], p["y"], p_id, p["color"], p["name"])
                            else:
                                self.remote_players[p_id].update_from_network(p["x"], p["y"], p["color"], p["name"])
                        for c in data.get("coins", []):
                            coin = self.coins.get(c["id"])
                            if coin:
                                coin.collected = c["collected_by"] is not None
                            else:
                                self.coins[c["id"]] = Coin(c["id"], c["x"], c["y"])
                                self.coins[c["id"]].collected = c["collected_by"] is not None
                        if self.my_id in server_players:
                            self.local_player.score = server_players[self.my_id].get("score", 0)
        except Exception as e:
            print(f"Сетевая ошибка: {e}")
            self.running = False

    async def game_loop(self):
        clock = pygame.time.Clock()
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()
                    sys.exit()

            self.local_player.handle_input()
            self.local_player.update_physics(self.platforms, self.remote_players.values())

            if self.my_id and hasattr(self, "websocket"):
                for coin in self.coins.values():
                    if not coin.collected and self.local_player.rect.colliderect(coin.rect):
                        try:
                            await self.websocket.send(json.dumps({
                                "type": "collect_coin",
                                "coin_id": coin.id
                            }))
                        except websockets.ConnectionClosed:
                            self.running = False
                            break

            self.camera.update(self.local_player)

            if self.my_id and hasattr(self, "websocket"):
                try:
                    await self.websocket.send(json.dumps({
                        "type": "move",
                        "x": self.local_player.rect.x,
                        "y": self.local_player.rect.y
                    }))
                except websockets.ConnectionClosed:
                    break

            self.draw()
            clock.tick(60)
            await asyncio.sleep(0.001)
        pygame.quit()

    def draw(self):
        self.screen.fill((30, 40, 50))
        for p in self.platforms:
            p.draw(self.screen, self.camera)
        for coin in self.coins.values():
            coin.draw(self.screen, self.camera)
        for rp in self.remote_players.values():
            rp.draw(self.screen, self.camera)
        self.local_player.draw(self.screen, self.camera)
        score_text = self.font.render(f"Score: {self.local_player.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))
        pygame.display.flip()

    async def start(self):
        await asyncio.gather(self.network_loop(), self.game_loop())
