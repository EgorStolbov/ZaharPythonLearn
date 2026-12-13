import asyncio
import json
import random
import websockets


PLAYERS = {}
COINS = [
    {"id": "coin_0", "x": 350, "y": 410, "collected_by": None},
    {"id": "coin_1", "x": 650, "y": 310, "collected_by": None},
    {"id": "coin_2", "x": 1000, "y": 210, "collected_by": None},
    {"id": "coin_3", "x": 150, "y": 210, "collected_by": None},
]

NAMES = ["Shadow", "Ninja", "Ghost", "Turbo", "Neon", "Phantom", "Storm", "Byte"]
COLORS = [
    (255, 0, 0),
    (0, 255, 0),
    (0, 0, 255),
]

async def broadcast(message):
    if PLAYERS:
        payload = json.dumps(message)
        await asyncio.gather(*[client.send(payload) for client in PLAYERS])

async def handler(websocket):
    player_id = str(id(websocket))
    PLAYERS[websocket] = {
        "x": 100,
        "y": 300,
        "color": random.choice(COLORS),
        "name": random.choice(NAMES),
        "id": player_id,
        "score": 0,
    }
    print(f"Игрок {PLAYERS[websocket]['name']} подключился!")

    await websocket.send(json.dumps({
        "type": "init",
        "id": player_id,
        "name": PLAYERS[websocket]["name"],
        "color": PLAYERS[websocket]["color"],
        "coins": COINS,
    }))
    state = {
        "type": "state",
        "players": {p["id"]: p for p in PLAYERS.values()},
        "coins": COINS
    }
    await websocket.send(json.dumps(state))

    try:
        async for message in websocket:
            data = json.loads(message)
            if data["type"] == "move":
                PLAYERS[websocket]["x"] = data["x"]
                PLAYERS[websocket]["y"] = data["y"]

                state = {
                    "type": "state",
                    "players": {p["id"]: p for p in PLAYERS.values()},
                    "coins": COINS
                }
                await broadcast(state)
            elif data["type"] == "collect_coin":
                coin_id = data["coin_id"]
                for coin in COINS:
                    if coin["id"] == coin_id and coin["collected_by"] is None:
                        coin["collected_by"] = player_id
                        PLAYERS[websocket]["score"] += 1
                        break
                await broadcast({
                    "type": "state",
                    "players": {p["id"]: p for p in PLAYERS.values()},
                    "coins": COINS
                })
    except websockets.ConnectionClosed:
        pass
    finally:
        del PLAYERS[websocket]
        print(f"Игрок {player_id} отключился!")
        await broadcast({"type": "state", "players": {p["id"]: p for p in PLAYERS.values()}})

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Сервер запущен на ws://localhost:8765")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
