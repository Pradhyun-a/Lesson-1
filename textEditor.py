from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename
from tkinter import messagebox

window = Tk()
window.title("Codingal's Text Editor")
window.geometry("800x600")
window.minsize(500, 400)
window.rowconfigure(0, weight=1)
window.columnconfigure(1, weight=1)

current_file = None

def new_file():
    global current_file
    txt_edit.delete(1.0, END)
    current_file = None
    window.title("Codingal's Text Editor - New File")
    update_status()

def open_file():
    global current_file
    filepath = askopenfilename(
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )
    if not filepath:
        return
    try:
        with open(filepath, "r", encoding="utf-8") as input_file:
            text = input_file.read()
        txt_edit.delete(1.0, END)
        txt_edit.insert(END, text)
        current_file = filepath
        window.title(f"Text Editor - {filepath}")
        update_status()
    except Exception as error:
                messagebox.showerror("Error", str(error))

def save_file():
    global current_file
    if current_file:
        filepath = current_file
    else:
        filepath = asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt"),
                ("Python Files", "*.py"),
                ("All Files", "*.*")
            ]
        )
    if not filepath:
        return
    try:
        with open(filepath, "w", encoding="utf-8") as output_file:
            text = txt_edit.get(1.0, END)
            output_file.write(text)
        current_file = filepath
        window.title(f"Text Editor - {filepath}")
        messagebox.showinfo("Success", "File saved successfully!")
    except Exception as error:
        messagebox.showerror("Error", str(error))

def save_as():
    global current_file
    filepath = asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )
    if not filepath:
        return
    try:
        with open(filepath, "w", encoding="utf-8") as output_file:
            output_file.write(txt_edit.get(1.0, END))

        current_file = filepath
        window.title(f"Text Editor - {filepath}")
    except Exception as error:
        messagebox.showerror("Error", str(error))

def clear_text():
    txt_edit.delete(1.0, END)
    update_status()

def cut_text():
    txt_edit.event_generate("<<Cut>>")

def copy_text():
    txt_edit.event_generate("<<Copy>>")

def paste_text():
    txt_edit.event_generate("<<Paste>>")
def select_all():
    txt_edit.tag_add("sel", "1.0", "end")
    txt_edit.mark_set("insert", "1.0")
    txt_edit.see("insert")

def undo_text():
    try:
        txt_edit.edit_undo()
    except TclError:
        pass

def redo_text():
    try:
        txt_edit.edit_redo()
    except TclError:
        pass

def update_status(event=None):
    text = txt_edit.get("1.0", "end-1c")
    lines = int(txt_edit.index("end-1c").split(".")[0])
    words = len(text.split())
    characters = len(text)
    status_label.config(
        text=f"Lines: {lines} | Words: {words} | Characters: {characters}"
    )

def exit_editor():
    answer = messagebox.askyesno(
        "Exit",
        "Do you want to close the text editor?"
    )
    if answer:
        window.destroy()

fr_buttons = Frame(window, relief=RAISED, bd=2)
    status_label.config(
        text=f"Lines: {lines} | Words: {words} | Characters: {characters}"
    )

def exit_editor():
    answer = messagebox.askyesno(
        "Exit",
        "Do you want to close the text editor?"
    )
    if answer:
        window.destroy()

fr_buttons = Frame(window, relief=RAISED, bd=2)

btn_new = Button(fr_buttons, text="New", command=new_file)
btn_open = Button(fr_buttons, text="Open", command=open_file)
btn_save = Button(fr_buttons, text="Save", command=save_file)
btn_save_as = Button(fr_buttons, text="Save As", command=save_as)
btn_clear = Button(fr_buttons, text="Clear", command=clear_text)
btn_exit = Button(fr_buttons, text="Exit", command=exit_editor)

btn_new.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_open.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=2, column=0, sticky="ew", padx=5, pady=5)
btn_save_as.grid(row=3, column=0, sticky="ew", padx=5, pady=5)
btn_clear.grid(row=4, column=0, sticky="ew", padx=5, pady=5)
btn_exit.grid(row=5, column=0, sticky="ew", padx=5, pady=5)

txt_edit = Text(
    window,
    wrap="word",
    font=("Arial", 12),
    undo=True
)
scrollbar = Scrollbar(window, command=txt_edit.yview)
txt_edit.config(yscrollcommand=scrollbar.set)

scrollbar.grid(row=0, column=2, sticky="ns")
txt_edit.grid(row=0, column=1, sticky="nsew")
fr_buttons.grid(row=0, column=0, sticky="ns")

menu_bar = Menu(window)

file_menu = Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Save As", command=save_as)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_editor)
menu_bar.add_cascade(label="File", menu=file_menu)

edit_menu = Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Undo", command=undo_text)
edit_menu.add_command(label="Redo", command=redo_text)
edit_menu.add_separator()
edit_menu.add_command(label="Cut", command=cut_text)
edit_menu.add_command(label="Copy", command=copy_text)
edit_menu.add_command(label="Paste", command=paste_text)
edit_menu.add_command(label="Select All", command=select_all)
edit_menu.add_command(label="Clear", command=clear_text)
menu_bar.add_cascade(label="Edit", menu=edit_menu)

window.config(menu=menu_bar)

status_label = Label(
    window,
    text="Lines: 1 | Words: 0 | Characters: 0",
    anchor="w",
    relief=SUNKEN
)
status_label.grid(row=1, column=0, columnspan=3, sticky="ew")

txt_edit.bind("<KeyRelease>", update_status)

window.bind("<Control-n>", lambda event: new_file())
window.bind("<Control-o>", lambda event: open_file())
window.bind("<Control-s>", lambda event: save_file())
window.bind("<Control-Shift-S>", lambda event: save_as())
window.bind("<Control-a>", lambda event: select_all())
window.bind("<Control-z>", lambda event: undo_text())
window.bind("<Control-y>", lambda event: redo_text())

window.mainloop()
