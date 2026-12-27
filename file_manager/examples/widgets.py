from tkinter import Tk, filedialog
window=Tk()

window.geometry("510x600")
window.resizable(False,False)

#---------------Menu--------------------#
def donothing():
   x = 0

menubar = Tk.Menu(window)
filemenu = Tk.Menu(menubar, tearoff=0)
filemenu.add_command(label="New", command=donothing)
filemenu.add_command(label="Open", command=donothing)
filemenu.add_command(label="Save", command=donothing)
filemenu.add_separator()
filemenu.add_command(label="Exit", command=window.quit)
menubar.add_cascade(label="File", menu=filemenu)

helpmenu = Tk.Menu(menubar, tearoff=0)
helpmenu.add_command(label="Help Index", command=donothing)
helpmenu.add_command(label="About...", command=donothing)
menubar.add_cascade(label="Help", menu=helpmenu)

editmenu = Tk.Menu(menubar, tearoff=0)
editmenu.add_command(label="Cut", command=donothing)
editmenu.add_command(label="Copy", command=donothing)
editmenu.add_command(label="Past", command=donothing)
editmenu.add_command(label="Duplicate Line", command=donothing)
editmenu.add_command(label="Toggle Case", command=donothing)
menubar.add_cascade(label="Edit", menu=editmenu)

window.config(menu=menubar)
#---------------/Menu--------------------#


#---------------titles--------------------#
widgets =['label', 'entry', 'password', 'radio buttons', 'check buttons','button']
x=0
for widget in widgets:
    label = Tk.Label(window, text=widget)
    label.grid(row=x, column=0)
    x+=1
#--------------/titles--------------------#

#---------------label--------------------#
label = Tk.Label(window, text="Label")
label.grid(row=0, column =1)


#---------------entry--------------------#
entry=Tk.Entry(window)
entry.grid(row=1, column =1)


#---------------password--------------------#
entry=Tk.Entry(window, show="*")
entry.grid(row=2, column =1)

#---------------radio buttons--------------------#
radio_button_frame=Tk.Frame(window)
radio_button_frame.grid(row=3, column =1)
radiobutton1 = Tk.Radiobutton(radio_button_frame,
                                   text="Radiobutton 1", value=1)
radiobutton2 = Tk.Radiobutton(radio_button_frame,
                                   text="Radiobutton 2", value=2)
radiobutton1.pack()
radiobutton2.pack()


#---------------Check Buttons--------------------#
check_button_frame=Tk.Frame(window)
check_button_frame.grid(row=4, column =1)
checkbutton1 = Tk.Checkbutton(check_button_frame,
                                   text="Checkbutton 1",)
checkbutton2 = Tk.Checkbutton(check_button_frame,
                                   text="Checkbutton 2",)
checkbutton1.pack()
checkbutton2.pack()

#---------------Buttons--------------------#
button=Tk.Button(window, text='Submit',)
button.grid(row=5, column=1)


window.mainloop()