from tkinter import *

# the command function
def click():
    print("you clicked the button")

window = Tk()

photo = PhotoImage(file='like (1).png')

button = Button(
                window,
                text='click me!',
                command=click, #what to do when the button is pressed, by calling a function
                font=('stencil', 7),
                fg='red',
                bg='green',
                activeforeground='red', #to change the foreground when the button is pressed
                activebackground='green', #to change the background when the button is pressed
                state=ACTIVE, #You won't be able to click on the botton when it's "DISABLED", but it's normally active
                image=photo,
                compound='bottom',

                )

button.pack() #to display the button on the window

window.mainloop()

