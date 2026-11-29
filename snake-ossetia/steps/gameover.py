import random
import tkinter as tk

CELL = 24
COLS, ROWS = 26, 20
SPEED = 130

snake = []
direction = (1, 0)
next_direction = (1, 0)
score = 0
pie = None
running = False

root = tk.Tk()
root.title("Змейка: Осетия")
root.resizable(False, False)
root.configure(bg="#0f1a26")

score_label = tk.Label(root, text="Пироги: 0", font=("Consolas", 16, "bold"),
                       fg="#ffd24a", bg="#0f1a26")
score_label.pack(fill="x", pady=4)

canvas = tk.Canvas(root, width=COLS * CELL, height=ROWS * CELL,
                   bg="#1b2a3a", highlightthickness=0)
canvas.pack()


def draw_cell(col, row, color):
    x = col * CELL
    y = row * CELL
    canvas.create_rectangle(x, y, x + CELL, y + CELL, fill=color, outline="")


def draw_pie(col, row):
    x = col * CELL
    y = row * CELL
    canvas.create_oval(x + 2, y + 2, x + CELL - 2, y + CELL - 2,
                       fill="#d9a441", outline="#8a5a1c", width=2)
    canvas.create_oval(x + 9, y + 9, x + CELL - 9, y + CELL - 9,
                       fill="#f3d27a", outline="")


def draw():
    canvas.delete("all")
    for col in range(COLS):
        for row in range(ROWS):
            color = "#1b2a3a" if (col + row) % 2 == 0 else "#203244"
            draw_cell(col, row, color)
    draw_pie(*pie)
    for i, (col, row) in enumerate(snake):
        draw_cell(col, row, "#ffd24a" if i == 0 else "#f5f5f5")


def place_pie():
    global pie
    while True:
        cell = (random.randrange(COLS), random.randrange(ROWS))
        if cell not in snake:
            pie = cell
            return


def new_game():
    global snake, direction, next_direction, score, running
    snake = [(5, 10), (4, 10), (3, 10)]
    direction = (1, 0)
    next_direction = (1, 0)
    score = 0
    running = True
    score_label.config(text="Пироги: 0")
    place_pie()
    step()


def game_over():
    global running
    running = False
    canvas.create_text(COLS * CELL // 2, ROWS * CELL // 2,
                       text=f"Игра окончена!\nПироги: {score}\nПробел - заново",
                       fill="#ffd24a", font=("Consolas", 24, "bold"), justify="center")


def step():
    global direction, score
    direction = next_direction
    head_col, head_row = snake[0]
    dx, dy = direction
    new_head = (head_col + dx, head_row + dy)
    col, row = new_head

    out_of_field = not (0 <= col < COLS and 0 <= row < ROWS)
    if out_of_field or new_head in snake:
        game_over()
        return

    snake.insert(0, new_head)
    if new_head == pie:
        score += 1
        score_label.config(text=f"Пироги: {score}")
        place_pie()
    else:
        snake.pop()
    draw()
    root.after(SPEED, step)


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