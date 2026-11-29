import tkinter as tk

CELL = 24
COLS, ROWS = 26, 20
SPEED = 130

snake = [(5, 10), (4, 10), (3, 10)]
direction = (1, 0)  

root = tk.Tk()
root.title("Змейка Осетия")
root.resizable(False, False)

canvas = tk.Canvas(root, width = COLS * CELL, height = ROWS * CELL, bg="#1b2a3a", highlightthickness=0)
canvas.pack()

def draw_cell(col, row, color):
    x = col * CELL
    y = row * CELL
    canvas.create_rectangle(x, y, x + CELL, y + CELL, fill=color, outline="")

def draw():
    canvas.delete("all")
    for col in range(COLS):
        for row in range(ROWS):
            color = "#1b2a3a" if (col + row) % 2 == 0 else "#203244"
            draw_cell(col, row, color)
    for i, (col, row) in enumerate(snake):
        color = "#ffd24a" if i == 0 else "#59c173"
        draw_cell(col, row, "#ffd24a" if i == 0 else "#f5f5f5")

def move():
    head_col, head_row = snake[0]
    dx, dy = direction
    new_head = ((head_col + dx) % COLS, (head_row + dy) % ROWS)
    snake.insert(0, new_head)
    snake.pop()   
    draw()
    root.after(SPEED, move)

def on_key(event):
    global direction
    key = event.keysym
    if key == "Up" and direction != (0, 1):
        direction = (0, -1)
    elif key == "Down" and direction != (0, -1):
        direction = (0, 1)
    elif key == "Left" and direction != (1, 0):
        direction = (-1, 0)
    elif key == "Right" and direction != (-1, 0):
        direction = (1, 0)

root.bind("<Key>", on_key)
move()
root.mainloop()