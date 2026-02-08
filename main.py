import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("My Text Editor")
root.geometry("900x600")

# Font settings 
current_font = "Roboto"
current_size = 12

#  Main frame 
main_frame = tk.Frame(root)
main_frame.pack(expand=True, fill=tk.BOTH)

# Scrollbar 
scroll = tk.Scrollbar(main_frame)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

# Text area 
text = tk.Text(
    main_frame,
    wrap=tk.WORD,
    font=(current_font, current_size),
    undo=True,
    yscrollcommand=scroll.set
)
text.pack(expand=True, fill=tk.BOTH)
scroll.config(command=text.yview)

#  Status bar 
status = tk.Label(root, text="Line 1, Column 1", anchor=tk.W)
status.pack(side=tk.BOTTOM, fill=tk.X)
def update_status(event=None):
    line, col = text.index(tk.INSERT).split(".")
    status.config(text=f"Line {line}, Column {int(col)+1}")

text.bind("<KeyRelease>", update_status)
text.bind("<ButtonRelease>", update_status)

# File functions 
def new_file():
    text.delete(1.0, tk.END)

def open_file():
    filepath = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if filepath:
        with open(filepath, "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))
            messagebox.showinfo("Info", "File Saved Successfully")

def exit_app():
    if messagebox.askyesno("Exit", "Do you want to exit?"):
        root.destroy()

#  Theme 
def dark_theme():
    text.config(bg="#1e1e1e", fg="white", insertbackground="white")
def light_theme():
    text.config(bg="white", fg="black", insertbackground="black")

# Font control
def set_font_size(size):
    global current_size
    current_size = size
    text.config(font=(current_font, current_size))

#  Menu bar 
menu = tk.Menu(root)
root.config(menu=menu)

# File menu
file_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="New", accelerator="Ctrl+N", command=new_file)
file_menu.add_command(label="Open", accelerator="Ctrl+O", command=open_file)
file_menu.add_command(label="Save", accelerator="Ctrl+S", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)

# Theme menu
theme_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Theme", menu=theme_menu)
theme_menu.add_command(label="Light", command=light_theme)
theme_menu.add_command(label="Dark", command=dark_theme)

# Font menu
font_menu = tk.Menu(menu, tearoff=0)
menu.add_cascade(label="Font Size", menu=font_menu)
font_menu.add_command(label="Small", command=lambda: set_font_size(10))
font_menu.add_command(label="Medium", command=lambda: set_font_size(12))
font_menu.add_command(label="Large", command=lambda: set_font_size(16))

# Shortcuts 
root.bind("<Control-n>", lambda e: new_file())
root.bind("<Control-o>", lambda e: open_file())
root.bind("<Control-s>", lambda e: save_file())

root.mainloop()
