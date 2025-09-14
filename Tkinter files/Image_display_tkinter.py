from tkinter import *

window = Tk()

photo = PhotoImage(file='player_1.gif')

label = Label(
              window,
              text='Hello JesGid',
              font=('Stencil', 40, 'bold'),
              fg='blue',
              bg='black',
              relief=RAISED,
              bd=10,
              padx=20,
              pady=20,
              image=photo,
              compound='bottom',
              )

label.pack()
#label.place(x=100, y=100)

window.mainloop()

