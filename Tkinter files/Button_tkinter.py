from tkinter import *

def click():
    print("you clicked the button")

window = Tk()

button = Button(
                window,
                text='click me!',
                command=click,
                font=('stencil', 30),
                fg='red',
                bg='green',
                activeforeground='red',
                activebackground='green'
                )

button.pack()

window.mainloop()

