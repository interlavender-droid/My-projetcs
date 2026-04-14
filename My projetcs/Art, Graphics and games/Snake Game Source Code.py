# === IMPORTS ===
import pyglet
from pyglet.gl import glClearColor
from time import sleep
from pyglet.window import key
from random import randint

# === DIRECTION QUEUE SYSTEM (for snake turns) ===
headpointer = -1
tailpointer = 0
numItems = 0
queueOfDir = []
prevDirPos = []

class dirANDcordinate:
    def __init__(self, dir, x, y):
        self.dir = dir
        self.x = x
        self.y = y

def enqueue(item):
    queueOfDir.append(item)

def dequeue():
    if queueOfDir:
        return queueOfDir.pop(0)
    else:
        return None

# === GRID CONFIGURATION ===
gridSize = 30
rows = 24
cols = 16
edge = 30
width = edge + rows * gridSize + edge
height = edge + cols * gridSize + edge

# === WINDOW SETUP ===
batch = pyglet.graphics.Batch()
window = pyglet.window.Window(width=width, height=height, caption="grid-aligned")
window.set_location(200,100)
x = edge + 1
y = edge + 1

# === GAME OVER TEXT ===
game_over_label = pyglet.text.Label(
    text="GAME OVER",
    font_name='Arial',
    font_size=36,
    x=window.width // 2,
    y=window.height // 2,
    anchor_x='center',
    anchor_y='center',
    color=(255, 0, 0, 255)  # Red text
)

# === GRID BACKGROUND DRAW ===
shapes = []
for row in range(cols):
    position_y = y + row * gridSize
    for col in range(rows):
        position_x = x + col * gridSize
        color = (0, 150, 0) if (row + col) % 2 == 0 else (0, 100, 0)
        shape = pyglet.shapes.Rectangle(
            x=position_x,
            y=position_y,
            width=gridSize,
            height=gridSize,
            color=color,
            batch=batch
        )
        shapes.append(shape)

# === BORDER DRAWING ===
top    = pyglet.shapes.Rectangle(x=0, y=height - edge, width=width, height=edge, color=(0, 0, 0), batch=batch)
bottom = pyglet.shapes.Rectangle(x=0, y=0, width=width, height=edge, color=(0, 0, 0), batch=batch)
left   = pyglet.shapes.Rectangle(x=0, y=0, width=edge, height=height, color=(0, 0, 0), batch=batch)
right  = pyglet.shapes.Rectangle(x=width - edge, y=0, width=edge, height=height, color=(0, 0, 0), batch=batch)

# === SNAKE CLASS ===
snakes = []

class SnakeBlock:
    def __init__(self, direction, x, y):
        self.__dir = direction
        self.snake = pyglet.shapes.Rectangle(
            x=x,
            y=y,
            width=30,
            height=30,
            color=(100, 0, 0),
            batch=batch
        )
    def getDir(self):
        return self.__dir
    def setDir(self, newDir):
        self.__dir = newDir

# === INITIAL SNAKE HEAD ===
snakes.append(SnakeBlock(direction="right", x=91, y=151))
snakeLenght = 0

# === GAME STATE ===
queued_dir = None
gameOver = None
headDirChangeFLag = False
orangeVar = None

# === DRAWING PER FRAME ===
@window.event
def on_draw():
    window.clear()
    batch.draw()
    if gameOver:
        window.clear()
        game_over_label.draw()

# === INPUT HANDLER ===
@window.event
def on_key_press(symbol, modifier):
    global queued_dir, headDirChangeFLag

    # Prevent 180-degree turn
    if snakes[0].getDir() in ("right", "left"):
        if symbol == key.UP:
            queued_dir = "up"
            headDirChangeFLag = True
        elif symbol == key.DOWN:
            queued_dir = "down"
            headDirChangeFLag = True
    elif snakes[0].getDir() in ("up", "down"):
        if symbol == key.RIGHT:
            queued_dir = "right"
            headDirChangeFLag = True
        elif symbol == key.LEFT:
            queued_dir = "left"
            headDirChangeFLag = True

    if headDirChangeFLag:
        enqueue(dirANDcordinate(queued_dir, snakes[0].snake.x, snakes[0].snake.y))

# === SPAWN ORANGE ===
def orange():
    global edge, gridSize, orangeVar

    while True:
        randRow = randint(0, 23)
        randCol = randint(0, 15)
        posX = edge + randRow * gridSize + 1
        posY = edge + randCol * gridSize + 1

        collision = any(block.snake.x == posX and block.snake.y == posY for block in snakes)
        if not collision:
            break

    orangeVar = pyglet.shapes.Rectangle(
        x=posX,
        y=posY,
        width=gridSize,
        height=gridSize,
        color=(255, 165, 0),
        batch=batch
    )
    return orangeVar

orange()

# === MAIN GAME LOOP ===
def moveSnake(dt):
    global queued_dir, gameOver
    prevDirPos = []

    # Apply queued direction
    if queued_dir:
        current = snakes[0].getDir()
        if (current in ("left", "right") and queued_dir in ("up", "down")) or \
           (current in ("up", "down") and queued_dir in ("left", "right")):
            snakes[0].setDir(queued_dir)

    head = snakes[0]
    x, y = head.snake.x, head.snake.y
    direction = head.getDir()

    for block in snakes[:-1]:
        prevDirPos.append(SnakeBlock(block.getDir(), block.snake.x, block.snake.y))

    # Move head
    if direction == "right": x += gridSize
    elif direction == "left": x -= gridSize
    elif direction == "up": y += gridSize
    elif direction == "down": y -= gridSize

    # Wall collision
    if x < edge or x >= width - edge or y < edge or y >= height - edge:
        gameOver = True
        return

    # Self collision
    for segment in snakes[1:]:
        if segment.snake.x == x and segment.snake.y == y:
            gameOver = True
            return

    # Move head to new position
    head.snake.x, head.snake.y = x, y

    # Move rest of the snake
    for i in range(len(snakes[1:])):
        snakes[i + 1].snake.x = prevDirPos[i].snake.x
        snakes[i + 1].snake.y = prevDirPos[i].snake.y
        snakes[i + 1].setDir(prevDirPos[i].getDir())

    # Clear queued direction
    queued_dir = None

    # === GROW WHEN ORANGE EATEN ===
    if snakes[0].snake.x == orangeVar.x and snakes[0].snake.y == orangeVar.y:
        lastIndex = len(snakes) - 1
        tailX = snakes[lastIndex].snake.x
        tailY = snakes[lastIndex].snake.y
        tailDir = snakes[lastIndex].getDir()

        # Add new segment in the opposite direction
        if tailDir == "right": tailX -= 30
        elif tailDir == "left": tailX += 30
        elif tailDir == "up": tailY -= 30
        else: tailY += 30

        snakes.append(SnakeBlock(tailDir, tailX, tailY))
        orange()

# === START GAME LOOP ===
pyglet.clock.schedule_interval(moveSnake, 0.1)
pyglet.app.run()