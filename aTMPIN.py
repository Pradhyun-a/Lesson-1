from tkinter import *

window = Tk()
window.title("ATM PIN Setup Interface")
window.geometry("400x500")

details_frame = Frame(window, width=360, height=100, bg="lightblue")

name_label = Label(details_frame, text="Account Name:")
name_entry = Entry(details_frame)

pin_label = Label(details_frame, text="PIN:")
pin_entry = Entry(details_frame, show="*")

def confirm_pin():
    name = name_entry.get()
    pin = pin_entry.get()
    message_box.delete("1.0", END)
    if name == "" or pin == "":
        message_box.insert(END, "Please enter both Account Name and PIN.")
    else:
        message_box.insert(END, "PIN set for " + name)

keypad_frame = Frame(window, relief=SUNKEN, borderwidth=2)

keypad_values = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"],
    ["Clear", "0", "Enter"]
]

for r in range(4):
    for c in range(3):
        cell = Frame(keypad_frame, relief=RAISED, borderwidth=2)
        cell.grid(row=r, column=c, padx=3, pady=3)
        Label(cell, text=keypad_values[r][c], width=6, height=2).pack()

set_btn = Button(window, text="Set ATM PIN", command=confirm_pin)
message_box = Text(window, width=40, height=4)

details_frame.place(x=20, y=15)
name_label.place(x=15, y=20)
name_entry.place(x=130, y=20)
pin_label.place(x=15, y=60)
pin_entry.place(x=130, y=60)

keypad_frame.place(x=100, y=130)
set_btn.place(x=155, y=340)
message_box.place(x=35, y=385)

window.mainloop()
