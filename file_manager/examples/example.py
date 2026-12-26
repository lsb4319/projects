import tkinter as tk

window = tk.Tk()
window.geometry("00x400")

""" w = tk.Label(window, text="text 1",)
w.pack(padx=20, pady=20, side=tk.LEFT)
w = tk.Label(window, text="text_2",)
w.pack(padx=20, pady=20, side=tk.LEFT)
w = tk.Label(window, text="text_3",)
w.pack(padx=20, pady=20, side=tk.LEFT)

w = tk.Label(window, text="text_4",)
w.place(x=0, y=50)
w = tk.Label(window, text="text_5",)
w.place(x=0, y=100)
w = tk.Label(window, text="text_6",)
w.place(x=0, y=150) """

"""for x in range(3):
    for y in range(5):
        label = tk.Label(window, text=f"Row {x}\n Column {y}", relief=tk.RAISED, borderwidth=2)
        label.grid(row=x, column=y)

label = tk.Label(window, text=f"This is a wide label - columns - 3\n", relief=tk.RAISED, borderwidth=2)
label.grid(row=2, column=2, columnspan=3)"""

frame = tk.Frame(window, relief=tk.RAISED, borderwidth=2, background="blue")
frame.pack(side=tk.BOTTOM)

w = tk.Label(frame, text="text_1",)
w.pack(padx=5, pady=5,)

window.mainloop()