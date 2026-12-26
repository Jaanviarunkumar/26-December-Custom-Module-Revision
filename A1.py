# Lesson 4 , My Text Editor
# We can open files using Tkinter Functions
from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename

# Now set up Root Window and its Geometry
window=Tk()
window.title("My Text Editor")
window.geometry("600x600")
window.rowconfigure(0,minsize=800,weight=1)
window.columnconfigure(1,minsize=750,weight=1)

#Creating a function to open a file
def open_file():
    """Open a file for editing"""
    filepath=askopenfilename(
        filetypes=[("Text Files","*.txt"),("All Files","*.*")]
    )
    if not filepath:
        return
    txt_edit.delete(1.0,END)
    #If a file is opened then what we need to do is to display the file's contents and items
    with open(filepath,"r")as input_file:
        text=input_file.read
        txt_edit.insert(END, text)
        input_file.close()
    window.title(f"My Text Editor - {filepath}")

# Now we are gonna create a function to safe a file
def save_file():
    filepath=asksaveasfilename(
        defaultextension="txt",
        filetypes=[("Text Files","*.txt"),("All Files", "*.*")],
    )
    if not filepath:
        return
    with open(filepath,"w") as output_file:
        text=txt_edit.get(1.0,END)
        output_file.write(text)
    window.title(f"My Text Editor - {filepath}")
txt_edit = Text(window)
fr_button = Frame(window, relief=RAISED, bd=2)
btn_open = Button(fr_button, text="Open", command=open_file)
btn_save = Button(fr_button, text="Save As...", command=save_file)

btn_open.grid(row=0,column=0,sticky="ew",padx=5,pady=5)
btn_save.grid(row=1,column=0,sticky="ew",padx=5)

fr_button.grid(row=0, column=0, sticky="ns")
txt_edit.grid(row=0, column=1, sticky="nsew")

# Now we need to start the GUI Event Mainloop!
window.mainloop()