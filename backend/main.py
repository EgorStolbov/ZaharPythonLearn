import uvicorn
from fastapi import FastAPI
from fastapi.params import Form
from ZaharPythonLearn.backend.database import Database

async def lifespan(app: FastAPI):
    await db.connect()
    yield
    await db.close()

app = FastAPI(lifespan=lifespan)
db = Database()

@app.get("/")
async def all_users():
    return await db.get_all_users()

@app.get('/first')
async def first():
    return await db.get_first_user()

@app.get('/last')
async def last():
    return await db.get_last_user()

@app.post("/register")
async def register(name: str = Form(...), password: str = Form(...), age: int = Form(...)):
    await db.create_user(name, password, age)
    return "Success"

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=80)
