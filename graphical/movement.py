import tkinter as tk

root = tk.Tk()
root.title("Движение объекта")
root.geometry("600x400")

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

size = 40
x = 20
y = 180
speed = 5
rect = canvas.create_rectangle(x, y, x + size, y + size, fill="blue", outline="navy")


def move():
    global x
    if x + size >= 600:
        return
    x += speed
    canvas.coords(rect, x, y, x + size, y + size)
    root.after(30, move)


root.after(30, move)
root.mainloop()
