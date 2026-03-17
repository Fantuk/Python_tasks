import tkinter as tk

root = tk.Tk()
root.title("Управление стрелками")
root.geometry("600x400")

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

width = 600
height = 400
size = 40
step = 15
x = (width - size) // 2
y = (height - size) // 2
obj = canvas.create_oval(x, y, x + size, y + size, fill="green", outline="darkgreen")


def move(dx, dy):
    global x, y
    nx = x + dx
    ny = y + dy
    if nx < 0:
        nx = 0
    if ny < 0:
        ny = 0
    if nx + size > width:
        nx = width - size
    if ny + size > height:
        ny = height - size
    x, y = nx, ny
    canvas.coords(obj, x, y, x + size, y + size)


def on_key(event):
    if event.keysym == "Left":
        move(-step, 0)
    elif event.keysym == "Right":
        move(step, 0)
    elif event.keysym == "Up":
        move(0, -step)
    elif event.keysym == "Down":
        move(0, step)


root.bind("<KeyPress>", on_key)
root.focus_set()

root.mainloop()
