import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Basic Window")
root.geometry("400x400")

container = tk.Frame(root)
container.pack(expand = True)

#label = tk.Label(container, text="Basic Window", font=("Arial", 20))
#label.pack()

def say_hello():
    print("Button clicked!")

"""btn = tk.Button(container, 
                text = "Click Me", 
                font=("Arial",18), 
                command=say_hello )
btn.pack()
def show_text():
    print(entry.get())

entry = tk.Entry(container, font = ("Arial", 18), justify="center")
entry.pack(pady=8)

btn = tk.Button(container, 
                text="Print Text", 
                font=("Arial", 16), 
                command = show_text)
btn.pack()"""

"""frame = tk.Frame(container, bg="lightblue", padx=24, pady=24)
frame.pack()

tk.Label(frame, text="Inside a Frame!", font=("Arial",18),bg="lightblue").pack()"""

"""agree = tk.BooleanVar(value=False)
chk = tk.Checkbutton(container,
                     text = "I agree", 
                     font = ("Arial", 18), 
                     variable = agree)
chk.pack(pady = 6)

def print_check():
    print("Checkbutton is checked:", agree.get())

btn = tk.Button(container, 
                text = "Print Selection", 
                font = ("Arial", 16), 
                command = print_check)
btn.pack(pady=6)"""


"""def print_choice():
    print("Selected:", choice.get())

choice = tk.StringVar(value = "Python")

tk.Radiobutton(container,
               text = "Python",
               value = "Python",
               variable = choice,
               font = ("Arial", 16)).pack(anchor = "center", pady = 3)

tk.Radiobutton(container,
               text = "Java",
               value = "Java",
               variable = choice,
               font = ("Arial", 16)).pack(anchor = "center", pady = 3)

tk.Radiobutton(container,
               text = "C++",
               value = "C++",
               variable = choice,
               font = ("Arial", 16)).pack(anchor = "center", pady = 3)

btn = tk.Button(container, text = "Print Selection",
                font = ("Arial", 16),
                command = print_choice)
btn.pack(pady = 10)"""

"""def print_selected():
    sel = lb.curselection()
    if not sel:
        print("No item selected")
    else:
        index = sel[0]
        print("Selected:", lb.get(index))

lb = tk.Listbox(container, font = ("Arial", 16), width = 15, height = 5)

for item in ["Apple","Banana", "Cherry"]:
    lb.insert(tk.END, item)
lb.pack()
btn = tk.Button(container, 
                text = "Print Selection",
                font = ("Arial", 16),
                command = print_selected)
btn.pack(pady = 8)"""

"""def show_msg():
    messagebox.showinfo("Error", "This is a message box", icon = 'question' )
    print("Messagebox shown")

btn = tk.Button(container, 
                text="Show Message", 
                font = ("Arial", 18), 
                command = show_msg)
btn.pack()"""

def submit():
    name = entry.get()
    lang_choice = lang.get()
    messagebox.showinfo("Result", f"Name: {name}\nLanguage: {lang_choice}")
    print("Submitted -> Name: ", name, "| Language: ", lang_choice)  

tk.Label(container, 
         text = "Enter your name:", 
         font = ("Arial", 18), 
         justify = "center").pack(pady = 4)
entry = tk.Entry(container,
                 font = ("Arial",18),
                 justify = "center")
entry.pack(pady = 5)

lang = tk.StringVar(value = "Python")
tk.Radiobutton(container,
               text = "Python",
               variable = lang,
               value = "Python",
               font = ("Arial", 16)).pack(pady = 2)
tk.Radiobutton(container,
               text = "Javascript",
               variable = lang,
               value = "Javascript",
               font = ("Arial", 16)).pack(pady = 2)
tk.Radiobutton(container,
               text = "C#",
               variable = lang,
               value = "C#",
               font = ("Arial", 16)).pack(pady = 2)

tk.Button(container,
          text = "Submit",
          font = ("Arial", 18),
          command = submit).pack(pady = 12)



root.mainloop()