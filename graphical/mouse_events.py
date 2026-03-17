import tkinter as tk
import random

root = tk.Tk()
root.title("Клик — круг")
root.geometry("600x400")

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

radius = 20


def on_click(event):
    x, y = event.x, event.y
    print(f"Клик: x={x}, y={y}")
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    color = "#{:02x}{:02x}{:02x}".format(r, g, b)
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill=color, outline="black")


canvas.bind("<Button-1>", on_click)

root.mainloop()
