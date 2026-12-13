import asyncio
import websockets

CONNECTED = set()

async def handler(websocket):
    CONNECTED.add(websocket)
    try:
        async for message in websocket:
            websockets.broadcast(CONNECTED, message)
            print(message)
    finally:
        CONNECTED.remove(websocket)

async def main():
    async with websockets.serve(handler, "0.0.0.0", 8765):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
