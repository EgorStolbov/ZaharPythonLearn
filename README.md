# ZaharPythonLearn

Учебный репозиторий по Python: набор небольших самостоятельных проектов, в которых по шагам осваиваются разные темы — от базовых структур данных до игр на Pygame, асинхронности, сетевого взаимодействия и веб-серверов на FastAPI.

Каждая папка — отдельный мини-проект, их можно изучать и запускать независимо друг от друга.

## Содержание

- [Требования](#требования)
- [Структура репозитория](#структура-репозитория)
- [Проекты](#проекты)
  - [SeaBattle — морской бой](#seabattle--морской-бой)
  - [Game — платформер на Pygame](#game--платформер-на-pygame)
  - [OnlineGame — онлайн-платформер](#onlinegame--онлайн-платформер)
  - [Chat — чат через HTTP](#chat--чат-через-http)
  - [ws_server — чат через WebSocket](#ws_server--чат-через-websocket)
  - [backend — FastAPI + SQLite](#backend--fastapi--sqlite)
  - [Отдельные учебные файлы](#отдельные-учебные-файлы)
- [Как запускать](#как-запускать)
- [Прогресс обучения](#прогресс-обучения)

## Требования

- **Python 3.12+** (в коде используются f-строки с вложенными кавычками)
- Сторонние библиотеки (ставятся по мере необходимости):

```bash
pip install pygame fastapi uvicorn httpx aioconsole aiosqlite aiohttp websockets python-multipart
```

Готовый список для чата лежит в `Chat/client/requirements.txt`:

```bash
pip install -r Chat/client/requirements.txt
```

## Структура репозитория

```
ZaharPythonLearn/
├── SeaBattle/          # морской бой в консоли
├── Game/               # платформер на Pygame (Flappy Bird-подобный)
├── OnlineGame/         # онлайн-платформер: клиент + сервер на WebSocket
├── Chat/               # клиент-серверный чат на FastAPI + httpx
├── ws_server/          # простой чат на WebSocket
├── backend/            # REST API на FastAPI с базой SQLite
├── Node.py             # узел связного списка
├── LinkedList.py       # связный список
├── main.py             # многопоточная загрузка картинок
└── async_main.py       # знакомство с asyncio
```

## Проекты

### SeaBattle — морской бой

Консольная игра. Поле задаётся одномерным массивом (`Field`), корабли расставляются случайно, есть три состояния клетки: пусто, корабль, выстрел.

- `field.py` — генерация поля, выстрелы, проверка окончания игры
- `main.py` — игровой цикл в консоли

```bash
cd SeaBattle
python main.py
```

> Перед запуском настройте `PYTHONPATH` — см. раздел [Как запускать](#как-запускать).

### Game — платформер на Pygame

Игра в духе Flappy Bird с полноценной архитектурой: сцены (меню, игра, настройки), менеджер игры, игровые объекты, анимации, звук и рекорд.

- `service/` — движок: `GameManager`, `Scene`, `GameObject`, `Button`, `Text`, `Vector2`, `Color`, `GameVars`
- `bird.py`, `pipe.py`, `score.py` — игровые сущности
- `menu_scene.py`, `game_scene.py`, `settings_scene.py` — экраны
- `sprites/`, `audio/` — ресурсы
- `record.txt` — сохранённый рекорд

Управление: **A/D** — движение по горизонтали, **пробел** — прыжок. В настройках регулируются громкость музыки и звук.

```bash
cd Game
python main.py
```

> Важно запускать изнутри папки `Game`: спрайты и звуки загружаются по относительным путям.

### OnlineGame — онлайн-платформер

Клиент-серверная игра: несколько игроков одновременно бегают по платформам и собирают монеты.

- `server/server.py` — WebSocket-сервер (`ws://localhost:8765`): хранит игроков и монеты, рассылает состояние
- `client/client.py` — точка входа клиента
- `client/game.py` — игровой цикл, сетевой цикл, отрисовка
- `client/player.py` — физика игрока (гравитация, прыжки, коллизии)
- `client/camera.py` — плавное следование камеры за игроком
- `client/coin.py`, `client/game_platform.py` — монеты и платформы
- `client/consts.py` — размеры окна, гравитация, название игры

Запуск (в двух терминалах, сервер первым):

```bash
python OnlineGame/server/server.py
python OnlineGame/client/client.py
```

### Chat — чат через HTTP

Терминальный чат: сервер на FastAPI хранит сообщения в памяти, клиент опрашивает сервер и отправляет новые сообщения.

- `server/main.py` — эндпоинты `POST /add_message` и `GET /get_messages`
- `server/models.py` — pydantic-модель сообщения
- `client/main.py` — асинхронный клиент: приём и ввод сообщений параллельно

```bash
# терминал 1 — сервер
python Chat/server/main.py

# терминал 2 — клиент
python Chat/client/main.py
```

> Сервер поднимается на `http://localhost:8000`.

### ws_server — чат через WebSocket

Минималистичный чат на `websockets`: сервер пересылает каждое сообщение всем подключённым клиентам.

- `main.py` — сервер с broadcast-рассылкой
- `client.py` — консольный клиент (выход по команде `exit`)

```bash
# терминал 1
python ws_server/main.py
# терминал 2 (можно запустить несколько)
python ws_server/client.py
```

### backend — FastAPI + SQLite

Пример REST API с асинхронной базой данных.

- `main.py` — приложение FastAPI: `GET /`, `GET /first`, `GET /last`, `POST /register`
- `database.py` — класс `Database` на `aiosqlite` (подключение, таблицы, CRUD-запросы)
- `stress_test.py` — нагрузочный тест на `aiohttp`: 10 000 запросов при 5 000 конкурентных воркеров

```bash
python backend/main.py          # сервер на http://localhost:80
python backend/stress_test.py   # нагрузочный тест (сервер должен быть запущен)
```

### Отдельные учебные файлы

- `main.py` — скачивание трёх картинок в несколько потоков через `ThreadPoolExecutor` (результат — `0.png`, `1.png`, `2.png`)
- `async_main.py` — базовый пример `asyncio`: несколько корутин-задач с разным временем выполнения
- `Node.py` / `LinkedList.py` — собственная реализация связного списка: добавление, доступ по индексу, поиск и удаление элемента

```bash
python main.py
python async_main.py
```

## Как запускать

Все модули импортируют друг друга по абсолютному пути `ZaharPythonLearn.<папка>.<модуль>`. Чтобы эти импорты работали, родительская папка репозитория должна быть доступна Python. Проще всего один раз выполнить из корня репозитория:

```bash
export PYTHONPATH="$PWD/..:$PYTHONPATH"
```

После этого любой проект запускается как обычный скрипт:

```bash
python SeaBattle/main.py
python Chat/server/main.py
python backend/main.py
```

Альтернатива — запуск как модуля из родительской папки:

```bash
cd ..
python -m ZaharPythonLearn.SeaBattle.main
```

Исключение — игра `Game`: её нужно запускать изнутри своей папки (`cd Game && python main.py`), потому что пути к спрайтам и музыке относительные.

## Прогресс обучения

По мере развития репозитория в нём появлялись новые темы:

| Тема | Где |
| --- | --- |
| Классы и ООП | `Node.py`, `LinkedList.py`, `SeaBattle/` |
| Наследование и архитектура игры | `Game/` |
| Многопоточность (`ThreadPoolExecutor`) | `main.py` |
| Асинхронность (`asyncio`) | `async_main.py`, `Chat/`, `backend/`, `OnlineGame/` |
| Сетевые протоколы: HTTP и WebSocket | `Chat/`, `ws_server/`, `OnlineGame/` |
| Веб-фреймворки и базы данных | `backend/` |
