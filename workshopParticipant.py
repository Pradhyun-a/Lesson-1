from tkinter import *
from datetime import date

window = Tk()
window.title("Workshop Welcome Desk")
window.geometry("400x300")

def display_welcome():
    name = name_entry.get()
    today = date.today()
    
    text_box.delete("1.0", END)
    text_box.insert(END, f"Hello, {name}!\n")
    text_box.insert(END, "Welcome to the workshop.\n")
    text_box.insert(END, f"Date: {today}")

heading = Label(window, text="Workshop Welcome Desk", fg="white", bg="blue")
name_label = Label(window, text="Participant Name")
name_entry = Entry(window)
checkin_button = Button(window, text="Check In", command=display_welcome)
text_box = Text(window, height=5, width=35)

heading.pack()
name_label.pack()
name_entry.pack()
checkin_button.pack()
text_box.pack()

window.mainloop()
