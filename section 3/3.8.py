import tkinter as tk
from tkinter import colorchooser

def choose_color():
    global color
    color = colorchooser.askcolor()[1]

def draw_circle(event):
    r = 20
    canvas.create_oval(event.x-r, event.y-r, event.x+r, event.y+r, fill=color)

def draw_line(event):
    global last_x, last_y
    if last_x and last_y:
        canvas.create_line(last_x, last_y, event.x, event.y, fill=color, width=2)
    last_x, last_y = event.x, event.y

def reset_last(event):
    global last_x, last_y
    last_x = None
    last_y = None

def clear_canvas():
    canvas.delete("all")

def save_canvas():
    canvas.postscript(file="drawing.ps")

root = tk.Tk()
root.title("Графіка")
color = "black"
last_x = last_y = None

canvas = tk.Canvas(root, width=600, height=400, bg="white")
canvas.pack()

canvas.bind("<Button-1>", draw_circle)
canvas.bind("<B1-Motion>", draw_line)
canvas.bind("<ButtonRelease-1>", reset_last)

tk.Button(root, text="Очистити", command=clear_canvas).pack(side="left")
tk.Button(root, text="Вибрати колір", command=choose_color).pack(side="left")
tk.Button(root, text="Зберегти", command=save_canvas).pack(side="left")

root.mainloop()
