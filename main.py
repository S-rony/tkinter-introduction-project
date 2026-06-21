from tkinter import *
from tkinter.ttk import Button

window = Tk()
window.title("My first GUI Program")
window.minsize(width=500, height=300)

#label

my_label = Label(text="Its a label", font=("Arial", 24, "bold"))
my_label.pack()


# my_label["text"] = "New Text"
# or
my_label.config(text = "New Text")


#Button

def button_clicked():
    new_text = entry.get()
    my_label.config(text=new_text)
    my_label.pack()

button = Button(text = "Click Me", command=button_clicked)
button.pack()

entry = Entry()
entry.pack()

# entry.insert(0, "Something")
#Entry








window.mainloop()