import random
import time


time_diff = 2.5

name = str(input("\nInput your name = "))

time.sleep(1.5)
greetings = "\nHi {}, welcome to the simple guessing game\n".format(name)
print(greetings)

time.sleep(time_diff)

instructions = '''  \nTHE INSTRUCTIONS ARE AS FOLLOW - 
Your main goal is to guess the same letter (x and o) that the computer is gonna choose.'''
print(instructions)

def main():
    player_lives = 0
    comp_lives = 0
    counter = 0
    time_difference = 5
    limits = 10

   

    while True:
        computer = ["x", "o"]
        comp = random.choice(computer)

        player = str(input("\nEnter your game (X / O) - "))
  
        print("\n "        "  Computer chose - {}".format(comp))

        if player == comp:
            player_lives += 1
            print("You guessed right\n")
        else:
            comp_lives += 1
            print("You lost! :( \n")

        print("The count is {} : {}".format(player_lives, comp_lives))

        counter += 1

        if player_lives == limits and comp_lives != limits:
            time.sleep(1.3)
            print("Congratulation {}, you have beaten the computer {} : {} ".format(name, player_lives, comp_lives))
            time.sleep(1)
            print("\nYou played {} times".format(counter))

            time.sleep(time_difference)

            y = str(input("\nWill you like to play again? (Yes/No) - ")).lower()
            if y == "yes":
                main()
            else:
                time.sleep(1.1)
                print("Goodbye {} :) and thanks for playing the game".format(name))
                quit()

        elif player_lives != limits and comp_lives == limits:
            time.sleep(1.3)
            print("So sorry {}, you lost to the computer by {} : {} ".format(name, player_lives, comp_lives))
            time.sleep(1)
            print("\nYou played {} times".format(counter))

            time.sleep(time_difference)

            y = str(input("\nWill you like to play again? (Yes/No) - ")).lower()
            if y == "yes":
                main()
            else:
                time.sleep(1.1)
                print("Goodbye {} :) and thanks for playing the game".format(name))
                quit()

main()
