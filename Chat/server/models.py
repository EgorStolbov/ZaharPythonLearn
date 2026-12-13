from pydantic import BaseModel


class AddMessageRequest(BaseModel):
    username: str
    message: str
