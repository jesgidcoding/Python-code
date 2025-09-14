from tkinter import *

#to initialise tkinter
window = Tk()

#to give the screen scale
window.geometry("500x500")

#to give the screen title
window.title("1st tkinter project")

#to import an image on the screen
photo = PhotoImage(file='player_1.gif')

#to write text on the screen
label = Label(
              window,
              text='hello JesGid',
              font=('Stencil', 40, 'bold'),
              fg='blue', #foreground
              bg='black',#background
              relief=RAISED,
              bd=10,
              padx=20, #distance between the label and the wall on the x-axis
              pady=20, #distance between the label and the wall on the y-axis
              image=photo, #to display the photo
              compound='bottom', #location of the photo
              )

label.pack()

#to place the label at a given co-ordinates
label.place(x=100, y=100) #without this, the label moves with the increase/decrease in the size of the window

#to display the icon or logo
icon = PhotoImage(file = 'player_1.gif')
window.iconphoto(False, icon)

#to change the background colour
window.config(background = 'skyblue')

#to loop
window.mainloop()

