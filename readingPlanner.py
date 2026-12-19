import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Main Window")
root.geometry("350x200")
root.configure(bg="lightblue")

def open_calculator():
    top = tk.Toplevel(root)
    top.title("Reading Calculator")
    top.geometry("350x300")
    top.configure(bg="lightyellow")

    tk.Label(top, text="Total Pages:", bg="lightyellow").pack(pady=5)
    total_entry = tk.Entry(top)
    total_entry.pack(pady=5)

    tk.Label(top, text="Pages Per Day:", bg="lightyellow").pack(pady=5)
    daily_entry = tk.Entry(top)
    daily_entry.pack(pady=5)

    result_label = tk.Label(top, text="", bg="lightyellow")
    result_label.pack(pady=10)

    def calculate():
        try:
            total_pages = int(total_entry.get())
            pages_per_day = int(daily_entry.get())
            if pages_per_day <= 0:
                messagebox.showerror("Error", "Pages per day must be greater than 0.")
                return
            complete_days = total_pages // pages_per_day
            pages_left = total_pages % pages_per_day
            result_label.configure(text=f"Complete Days: {complete_days}\nPages Left: {pages_left}")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid whole numbers.")

    tk.Button(top, text="Calculate", command=calculate).pack(pady=5)

tk.Label(root, text="Welcome to the Book Reading Planner", bg="lightblue").pack(pady=20)
tk.Button(root, text="Open Reading Calculator", command=open_calculator).pack(pady=10)

root.mainloop()
