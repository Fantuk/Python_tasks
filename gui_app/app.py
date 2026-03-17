import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

try:
    from gui_app import db
except ImportError:
    import db

PRIMARY = "#143377"
ACCENT_GOLD = "#F2B732"
ACCENT_TEAL = "#1BCCA0"
BG = "#FFFFFF"

WINDOW_TITLE = "Менеджер задач — НКПиИТ"
TABLE_CREATED_MSG = "Таблица создана."


def main():
    root = tk.Tk()
    root.title(WINDOW_TITLE)
    root.geometry("520x420")
    root.configure(bg=BG)
    root.resizable(True, True)

    header = tk.Frame(root, bg=PRIMARY, height=48)
    header.pack(fill=tk.X)
    tk.Label(
        header,
        text="Менеджер задач",
        font=("Arial", 14, "bold"),
        fg="white",
        bg=PRIMARY,
    ).pack(side=tk.LEFT, padx=12, pady=8)

    content = tk.Frame(root, padx=12, pady=12, bg=BG)
    content.pack(fill=tk.BOTH, expand=True)

    btn_frame = tk.Frame(content, bg=BG)
    btn_frame.pack(fill=tk.X, pady=(0, 8))

    def on_create_table():
        try:
            db.create_table()
            messagebox.showinfo("ОК", TABLE_CREATED_MSG)
            refresh_list()
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    def refresh_list():
        for row in tree.get_children():
            tree.delete(row)
        try:
            for row in db.fetch_all():
                tree.insert("", tk.END, values=row, iid=str(row[0]))
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    tk.Button(
        btn_frame,
        text="Создать таблицу",
        command=on_create_table,
        bg=PRIMARY,
        fg="white",
        activebackground=ACCENT_TEAL,
        activeforeground="white",
        relief=tk.FLAT,
        padx=10,
        pady=4,
        cursor="hand2",
    ).pack(side=tk.LEFT, padx=(0, 6))

    def on_add():
        title = simpledialog.askstring("Добавить задачу", "Название задачи:")
        if not title or not title.strip():
            return
        try:
            db.add_task(title.strip())
            refresh_list()
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    tk.Button(
        btn_frame,
        text="Добавить",
        command=on_add,
        bg=ACCENT_TEAL,
        fg="white",
        activebackground=PRIMARY,
        activeforeground="white",
        relief=tk.FLAT,
        padx=10,
        pady=4,
        cursor="hand2",
    ).pack(side=tk.LEFT, padx=3)

    def on_edit():
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Выбор", "Выберите задачу в списке.")
            return
        item = tree.item(sel[0])
        tid, title, status = item["values"]
        new_title = simpledialog.askstring("Редактировать", "Название:", initialvalue=title)
        if new_title is None:
            return
        new_title = new_title.strip()
        if not new_title:
            return
        try:
            db.update_task(tid, new_title, status)
            refresh_list()
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    tk.Button(
        btn_frame,
        text="Редактировать",
        command=on_edit,
        bg=ACCENT_GOLD,
        fg=PRIMARY,
        activebackground=ACCENT_TEAL,
        activeforeground="white",
        relief=tk.FLAT,
        padx=10,
        pady=4,
        cursor="hand2",
    ).pack(side=tk.LEFT, padx=3)

    def on_delete():
        sel = tree.selection()
        if not sel:
            messagebox.showwarning("Выбор", "Выберите задачу в списке.")
            return
        if not messagebox.askyesno("Подтверждение", "Удалить выбранную задачу?"):
            return
        item = tree.item(sel[0])
        tid = item["values"][0]
        try:
            db.delete_task(tid)
            refresh_list()
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    tk.Button(
        btn_frame,
        text="Удалить",
        command=on_delete,
        bg=BG,
        fg=PRIMARY,
        activebackground=ACCENT_TEAL,
        activeforeground="white",
        relief=tk.GROOVE,
        padx=10,
        pady=4,
        cursor="hand2",
    ).pack(side=tk.LEFT, padx=3)

    tree_frame = tk.Frame(content, bg=BG)
    tree_frame.pack(fill=tk.BOTH, expand=True)

    tree = ttk.Treeview(tree_frame, columns=("id", "title", "status"), show="headings", height=12)
    tree.heading("id", text="ID")
    tree.heading("title", text="Задача")
    tree.heading("status", text="Статус")
    tree.column("id", width=50)
    tree.column("title", width=320)
    tree.column("status", width=80)
    tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    scroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
    scroll.pack(side=tk.RIGHT, fill=tk.Y)
    tree.configure(yscrollcommand=scroll.set)

    style = ttk.Style()
    style.configure("Treeview", background=BG, foreground=PRIMARY, fieldbackground=BG, rowheight=22)
    style.configure("Treeview.Heading", background=PRIMARY, foreground="white")

    refresh_list()
    root.mainloop()


if __name__ == "__main__":
    main()
