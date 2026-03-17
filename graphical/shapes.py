import tkinter as tk

root = tk.Tk()
root.title("Прямоугольник и круг")
root.geometry("600x400")

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

canvas.create_rectangle(50, 50, 200, 150, fill="lightblue", outline="darkblue", width=2)
canvas.create_oval(250, 100, 400, 250, fill="lightcoral", outline="darkred", width=2)

root.mainloop()
