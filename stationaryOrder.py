import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Restaurant Order System")
root.geometry("500x400")

canvas = tk.Canvas(root, width=500, height=400)
canvas.pack(fill="both", expand=True)

try:
    bg_image = tk.PhotoImage(file="background.png")
    canvas.create_image(0, 0, image=bg_image, anchor="nw")
except tk.TclError:
    canvas.configure(bg="lightblue")

frame = ttk.Frame(root, padding=20)
canvas.create_window(250, 200, window=frame)

ttk.Label(frame, text="Menu Item").grid(row=0, column=0, padx=10, pady=5)
ttk.Label(frame, text="Price (USD)").grid(row=0, column=1, padx=10, pady=5)
ttk.Label(frame, text="Quantity").grid(row=0, column=2, padx=10, pady=5)

menu = {
    "Burger": 10,
    "Pizza": 15,
    "Pasta": 12,
    "Fries": 5
}

entries = {}

for i, (item, price) in enumerate(menu.items(), start=1):
    ttk.Label(frame, text=item).grid(row=i, column=0, padx=10, pady=5)
    ttk.Label(frame, text=f"${price}").grid(row=i, column=1, padx=10, pady=5)
    entry = ttk.Entry(frame, width=10)
    entry.grid(row=i, column=2, padx=10, pady=5)
    entries[item] = entry

ttk.Label(frame, text="Currency:").grid(row=5, column=0, padx=10, pady=10)
currency_box = ttk.Combobox(frame, values=["USD", "AUD"], state="readonly", width=8)
currency_box.set("USD")
currency_box.grid(row=5, column=1, padx=10, pady=10)

def place_order():
    currency = currency_box.get()
    symbol = "$" if currency == "USD" else "A$"
    rate = 1 if currency == "USD" else 1.5

    total = 0
    for item, entry in entries.items():
        qty = entry.get().strip()
        if qty == "":
            continue
        if not qty.isdigit():
            messagebox.showerror("Invalid Input", f"Enter valid digits for {item}.")
            return
        total += int(qty) * menu[item] * rate

    messagebox.showinfo("Order Total", f"Total Bill: {symbol}{total:.2f}")

ttk.Button(frame, text="Place Order", command=place_order).grid(row=6, column=0, columnspan=3, pady=10)

root.mainloop()
