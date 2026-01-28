import tkinter as tk
from tkinter import ttk, colorchooser

def choose_color():
    color = colorchooser.askcolor()[1]
    if color:
        root.config(bg=color)
        with open("bg_color.txt", "w") as f:
            f.write(color)

root = tk.Tk()
root.title("Програма з вкладками")
root.geometry("400x300")

# Відновлюємо колір
try:
    with open("bg_color.txt") as f:
        root.config(bg=f.read())
except:
    pass

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both")

tab1 = ttk.Frame(notebook)
tab2 = ttk.Frame(notebook)
tab3 = ttk.Frame(notebook)

notebook.add(tab1, text="Головна")
notebook.add(tab2, text="Налаштування")
notebook.add(tab3, text="Про програму")

# Головна
tk.Label(tab1, text="Введіть дані:").pack()

# Налаштування
tk.Button(tab2, text="Вибрати колір фону", command=choose_color).pack(pady=20)

# Про програму
tk.Label(tab3, text="Автор: Dima SsS").pack(pady=20)

root.mainloop()
