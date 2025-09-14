from os import *


def clear_screen():
    if name == 'nt':
        system('cls')
    else:
        system('clear')
    clear_screen()
#Just call the function where the screen at the terminal needs to be cleared
