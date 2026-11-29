"""Змейка: Осетия. Финальная версия (шаг 5)."""
import random
import tkinter as tk

try:
    import winsound
except ImportError:
    winsound = None

CELL = 24
COLS, ROWS = 26, 20
START_SPEED = 130
MIN_SPEED = 60
POINTS_PER_LEVEL = 5
BIG_PIE_EVERY = 3
BIG_PIE_POINTS = 3

BG = "#0f1a26"
FLAG = ["#f5f5f5", "#c8102e", "#ffd24a"]
GAME_OVER_TEXT = "Игра окончена!"


snake = []
direction = (1, 0)
next_direction = (1, 0)
score = 0
level = 1
pies_eaten = 0
grow = 0
pie = None
pie_is_big = False
towers = []
running = False

# ---------- окно ----------
root = tk.Tk()
root.title("Змейка: Осетия")
root.resizable(False, False)
root.configure(bg=BG)


def flag_stripes():
    for color in FLAG:
        tk.Frame(root, height=5, bg=color).pack(fill="x")


flag_stripes()
info_label = tk.Label(root, font=("Consolas", 16, "bold"), fg="#ffd24a", bg=BG)
info_label.pack(fill="x", pady=4)

canvas = tk.Canvas(root, width=COLS * CELL, height=ROWS * CELL,
                   bg="#1b2a3a", highlightthickness=0)
canvas.pack()
flag_stripes()


# ---------- звук ----------
def beep(freq, ms):
    if winsound is not None:
        winsound.Beep(freq, ms)


# ---------- рисование ----------
def draw_cell(col, row, color):
    x = col * CELL
    y = row * CELL
    canvas.create_rectangle(x, y, x + CELL, y + CELL, fill=color, outline="")


def draw_pie(col, row, big):
    x = col * CELL
    y = row * CELL
    pad = 0 if big else 3
    outline = FLAG[1] if big else "#8a5a1c"
    canvas.create_oval(x + pad, y + pad, x + CELL - pad, y + CELL - pad,
                       fill="#d9a441", outline=outline, width=2)
    canvas.create_oval(x + 9, y + 9, x + CELL - 9, y + CELL - 9,
                       fill="#f3d27a", outline="")


def draw_tower(col, row):
    x = col * CELL
    y = row * CELL
    canvas.create_rectangle(x + 3, y + 6, x + CELL - 3, y + CELL,
                            fill="#7d8590", outline="#4b525c", width=2)
    for i in range(3):
        tx = x + 3 + i * 7
        canvas.create_rectangle(tx, y + 1, tx + 4, y + 7,
                                fill="#7d8590", outline="#4b525c")
    canvas.create_rectangle(x + 10, y + 12, x + 14, y + 19, fill="#2b2f36", outline="")


def draw():
    canvas.delete("all")
    for col in range(COLS):
        for row in range(ROWS):
            color = "#1b2a3a" if (col + row) % 2 == 0 else "#203244"
            draw_cell(col, row, color)
    for col, row in towers:
        draw_tower(col, row)
    draw_pie(*pie, pie_is_big)
    for i, (col, row) in enumerate(snake):
        if i == 0:
            color = FLAG[2]
        else:
            color = FLAG[1] if i % 2 else FLAG[0]
        draw_cell(col, row, color)


def update_label():
    info_label.config(text=f"Пироги: {score}   Уровень: {level}")


# ---------- логика ----------
def current_speed():
    return max(MIN_SPEED, START_SPEED - (level - 1) * 10)


def place_pie():
    global pie, pie_is_big
    pie_is_big = (pies_eaten + 1) % BIG_PIE_EVERY == 0
    while True:
        cell = (random.randrange(COLS), random.randrange(ROWS))
        if cell not in snake and cell not in towers:
            pie = cell
            return


def add_tower():
    head_col, head_row = snake[0]
    while True:
        cell = (random.randrange(COLS), random.randrange(ROWS))
        far = abs(cell[0] - head_col) + abs(cell[1] - head_row) > 5
        if far and cell not in snake and cell not in towers and cell != pie:
            towers.append(cell)
            return


def eat():
    global score, pies_eaten, grow, level
    points = BIG_PIE_POINTS if pie_is_big else 1
    score += points
    pies_eaten += 1
    grow += points
    beep(1200 if pie_is_big else 900, 60)
    new_level = score // POINTS_PER_LEVEL + 1
    if new_level > level:
        level = new_level
        add_tower()
    place_pie()
    update_label()


def new_game():
    global snake, direction, next_direction, score, level
    global pies_eaten, grow, towers, running
    snake = [(5, 10), (4, 10), (3, 10)]
    direction = (1, 0)
    next_direction = (1, 0)
    score = 0
    level = 1
    pies_eaten = 0
    grow = 0
    towers = []
    running = True
    place_pie()
    update_label()
    step()


def game_over():
    global running
    running = False
    canvas.create_text(COLS * CELL // 2, ROWS * CELL // 2,
                       text=f"{GAME_OVER_TEXT}\nПироги: {score}\nПробел - заново",
                       fill=FLAG[2], font=("Consolas", 24, "bold"), justify="center")
    beep(200, 300)


def step():
    global direction, grow
    direction = next_direction
    head_col, head_row = snake[0]
    dx, dy = direction
    new_head = (head_col + dx, head_row + dy)
    col, row = new_head

    hit_wall = not (0 <= col < COLS and 0 <= row < ROWS)
    if hit_wall or new_head in snake or new_head in towers:
        game_over()
        return

    snake.insert(0, new_head)
    if new_head == pie:
        eat()
    if grow > 0:
        grow -= 1
    else:
        snake.pop()
    draw()
    root.after(current_speed(), step)


def on_key(event):
    global next_direction
    key = event.keysym
    if key == "Up" and direction != (0, 1):
        next_direction = (0, -1)
    elif key == "Down" and direction != (0, -1):
        next_direction = (0, 1)
    elif key == "Left" and direction != (1, 0):
        next_direction = (-1, 0)
    elif key == "Right" and direction != (-1, 0):
        next_direction = (1, 0)
    elif key == "space" and not running:
        new_game()


root.bind("<Key>", on_key)
new_game()
root.mainloop()