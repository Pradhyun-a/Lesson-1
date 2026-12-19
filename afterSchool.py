import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Event Handler Activity")
root.geometry("400x250")

status_label = tk.Label(root, text="Press any key or click the mouse!", font=("Arial", 12))
status_label.pack(pady=30)

def on_key_press(event):
    status_label.configure(text=f"Key pressed: {event.char}")

def on_left_click(event):
    status_label.configure(text=f"Left mouse clicked at ({event.x}, {event.y})")

def show_warning_popup():
    messagebox.showwarning("Warning", "This is a warning message triggered by a button click!")

root.bind("<Key>", on_key_press)
root.bind("<Button-1>", on_left_click)

warning_button = tk.Button(root, text="Trigger Warning", command=show_warning_popup)
warning_button.pack(pady=20)

root.mainloop()
