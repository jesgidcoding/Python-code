import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup

class MyApp(App):
    def build(self):
        #layout types - BoxLayout (Lines up widgets vertically or horizontally),
                       #GridLayout (Grid style layout -rows x cols-),
                       #FloatLayout (Absolute positioning),
                       #AnchorLayout (Anchor widget in a corner or center)

        layout = BoxLayout(orientation='horizontal')  # vertical or horizontal stack
        #layout = GridLayout(cols=3)
        self.label = Label(text="Hello, Kivy!",
                           color="green",
                           font_size=19,
                           font_name = "stencil")      # This creates the instance variable 'label'

                                                        #This enables the user to input from the desktop
        self.input = TextInput( hint_text="Enter your name, ",    #This writes transparent text, like a background text on the input widget
                                multiline = False,  #This prevents the input cursor from going to the second line
                                padding_y = (20, 20),  #This brings the input text cursor down from the top of the screen to some distance
                                password = False,      #This hides what the user inputs by changing it to '*'
                                focus = True
                               )

        button = Button(
                        text="Click Me",                    #This creates a button
                        bold = True,                        #This makes the text in the button bold
                        color = "blue",                      #The color of the text on the button
                        background_color = "red",      #The back_ground color of the button
                        font_name = "stencil")

        button.bind(on_press=self.on_button_press)   # event binding
        self.icon = "JesGid.jpg"                #This changes the desktop icon
        self.title = "second_kivy_project"                   # This changes the desktop title
        # self.image = Image(source='JesGid.jpg')

        layout.add_widget(self.input)
        layout.add_widget(button)               #The add_widget function display function that need to be displayed on the desktop
        layout.add_widget(self.label)
        #layout.add_widget(self.image)

        return layout                   #This'll return the values added to the layout function

    def on_button_press(self, instance):
        self.label.text = "hi {}, how are you doing".format(self.input.text)        #This creates a function on what to do when the button is pressed
#-------------------------------------------------------------------------------
            #TO DIAPLAY A POPUP WINDOW OF THE MESSAGE
    # def on_button_press(self, instance):
    #     name = self.input.text
    #     message = "hi master_{}, how are you doing".format(name)
    #                                                # This creates a function on what to do when the button is pressed
    #                                                     # By doing so, it'll display a text.
    #     popup = Popup(title="Result",
    #                   content=Label(text=message),
    #                   size_hint=(None, None),
    #                   size=(400, 200))
    #     popup.open()
    #     #By doing so, it'll display a text.
#-------------------------------------------------------------------------------
if __name__ == '__main__':              #This run the whole program
    MyApp().run()                       #and this
