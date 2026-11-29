import tkinter as tk

CELL = 24
COLS, ROWS = 26, 20

root = tk.Tk()
root.title("Змейка Осетия")
root.resizable(False, False)

canvas = tk.Canvas(root, width = COLS * CELL, height = ROWS * CELL, bg="#1b2a3a", highlightthickness=0)
canvas.pack()

def draw_cell(col, row, color):
    x = col * CELL
    y = row * CELL
    canvas.create_rectangle(x, y, x + CELL, y + CELL, fill=color, outline="")

def draw_field():
    for col in range(COLS):
        for row in range(ROWS):
            if (col + row) % 2 == 0:
                draw_cell(col, row, "#1b2a3a")
            else:
                draw_cell(col, row, "#203244")


draw_field()
draw_cell(5, 10, "#ffd24a")
root.mainloop()
