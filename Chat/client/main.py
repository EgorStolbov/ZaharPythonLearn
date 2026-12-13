from aioconsole import ainput
import asyncio
import httpx

messages = []
username = input("Введите Ваше имя: ")

async def get_messages():
    global username
    while True:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"http://localhost:8000/get_messages?offset={len(messages)}")
            new_messages_response = response.json()
            new_messages = new_messages_response.get("messages")
            if len(new_messages) > 0:
                for message in new_messages:
                    if message.get("username") != username:
                        print(f"{message.get("username")}: {message.get("message")}")
                messages.extend(new_messages)
            await asyncio.sleep(0.1)

async def input_message():
    global username
    while True:
        text = await ainput(f"{username}: ")
        async with httpx.AsyncClient() as client:
            request = {
                "username": username,
                "message": text
            }
            await client.post(f"http://localhost:8000/add_message", json=request)

async def main():
    await asyncio.gather(get_messages(), input_message())

asyncio.run(main())
