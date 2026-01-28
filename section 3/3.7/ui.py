import tkinter as tk
from logic import greet  

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Модульна програма")

        tk.Label(root, text="Ваше ім'я:").pack()
        self.name_entry = tk.Entry(root)
        self.name_entry.pack()

        self.result_label = tk.Label(root, text="")
        self.result_label.pack()

        tk.Button(root, text="Привітати", command=self.say_hello).pack()

    def say_hello(self):
        name = self.name_entry.get()
        self.result_label.config(text=greet(name))
