# Color Magic

import tkinter as tk
import random

def change_color():
    colors = ['red', 'blue', 'green', 'yellow', 'purple', 'orange']
    random_color = random.choice(colors)
    root.configure(bg=random_color)

root = tk.Tk()
root.title("Color Magic")

change_color_button = tk.Button(root, text="Change Color", command=change_color)
change_color_button.pack(pady=20)

root.mainloop()
