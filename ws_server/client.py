import asyncio
import sys
import websockets

async def send_messages(websocket):
    while True:
        message = await asyncio.to_thread(input)

        if message.strip().lower() == "exit":
            print("Выход из чата")
            break

        if message.strip():
            await websocket.send(message)

async def receive_messages(websocket):
    try:
        async for message in websocket:
            sys.stdout.write(f"{message}\n")
            sys.stdout.flush()
    except websockets.ConnectionClosed:
        print("Соединение закрыто!")

async def start_chat():
    url = "ws://localhost:8765"
    try:
        async with websockets.connect(url) as websocket:
            print("Успешное подключение к чату!")

            await asyncio.gather(
                receive_messages(websocket),
                send_messages(websocket),
                return_exceptions=True
            )
    except ConnectionRefusedError:
        print("Не удалось подключиться к чату!")

if __name__ == "__main__":
    try:
        asyncio.run(start_chat())
    except KeyboardInterrupt:
        print("Чат закрыт!")
