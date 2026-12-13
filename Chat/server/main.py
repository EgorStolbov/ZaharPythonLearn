import uvicorn
from fastapi import FastAPI
from ZaharPythonLearn.Chat.server.models import AddMessageRequest

app = FastAPI()
messages = []

@app.post("/add_message")
async def add_message(message_request: AddMessageRequest):
    global messages
    try:
        messages.append({
            "username": message_request.username,
            "message": message_request.message
        })
    except Exception as e:
        return {
            "message": f"Error: {e}"
        }
    return {
        "message": "Success"
    }

@app.get("/get_messages")
async def get_messages(offset: int = 0):
    global messages
    try:
        return {
            "message": "Success",
            "messages": messages[offset:]
        }
    except Exception as e:
        return {
            "message": f"Error: {e}"
        }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
