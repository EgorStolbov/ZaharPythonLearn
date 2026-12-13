import aiosqlite

class Database:
    def __init__(self):
        self.connection = None

    async def connect(self):
        self.connection = await aiosqlite.connect("save.db")
        self.connection.execute("PRAGMA journal_mode=WAL;")
        self.connection.execute("PRAGMA synchronous=NORMAL;")
        self.connection.row_factory = aiosqlite.Row
        await self.create_tables()

    async def close(self):
        if self.connection:
            await self.connection.close()

    async def get_all_users(self):
        sql = "SELECT name, age FROM users;"
        async with self.connection.execute(sql) as cursor:
            users = await cursor.fetchall()
            return users

    async def create_user(self, username, password, age):
        sql = "INSERT INTO users (name, password, age) VALUES (?, ?, ?)"
        await self.connection.execute(sql, (username, password, age))
        await self.connection.commit()

    async def get_first_user(self):
        sql = "SELECT id, name, age FROM users LIMIT 1;"
        async with self.connection.execute(sql) as cursor:
            user = await cursor.fetchone()
            return user

    async def get_last_user(self):
        sql = "SELECT id, name, age FROM users ORDER BY id DESC LIMIT 1;"
        async with self.connection.execute(sql) as cursor:
            user = await cursor.fetchone()
            return user

    async def create_tables(self):
        sql = "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, password TEXT, age INTEGER)"
        async with self.connection.execute(sql) as cursor:
            pass
        await self.connection.commit()
