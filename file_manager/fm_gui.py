import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog

def do_nothing():
    pass


def select_folder():
    folder_path = filedialog.askdirectory(
        title="Select a Folder",
        initialdir="/",
        txt_path.config(text = f"{folder_path}")        
    )

def open_folder_dialog():
    folder_dialog = tk.Toplevel()
    folder_dialog.title("Open Folder")
    folder_dialog.geometry("700x150")
    fldr_label = tk.Label(folder_dialog, text = "Enter a folder path:")
    fldr_label.place(x = 0,  y = 10, width = 140)
    txt_path = tk.Entry(folder_dialog)
    txt_path.place(x = 130, y = 10, width = 450)
    btn_browse = tk.Button(folder_dialog, text = "Browse", command = select_folder) 
    btn_browse.place(x = 590, y = 8, width = 100)
    btn_ok = tk.Button(folder_dialog, text = "OK", command = do_nothing)
    btn_ok.place(x = 450, y = 75, width = 100)
    btn_cancel = tk.Button(folder_dialog, text = "Cancel", command = folder_dialog.quit())
    btn_cancel.place(x = 590, y = 75, width = 100)   
    
    """folder_path = tk.filedialog.askdirectory(
        title="Select a Folder",
        initialdir="/"
    )
    if folder_path:
        path_label.config(text=f"Selected: {folder_path}")"""

root = tk.Tk()
root.title("SB File Manager")
root.geometry("600x600")

menubar = tk.Menu(root)
filemenu = tk.Menu(menubar, tearoff = 0)
filemenu.add_command(label = "Open Folder", command = open_folder_dialog)
filemenu.add_command(label = "Exit", command=root.quit)
menubar.add_cascade(label = "File", menu = filemenu)

root.config(menu = menubar)

root.mainloop()