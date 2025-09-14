from random import choice
from time import sleep

def main():
    player_live = 0
    computer_live = 0
    limits = 5
    time_difference = 3
    no_of_times_played = 1

    while True:
        computer = ["rock", "paper","scissors"]
        comp = choice(computer)

        sleep(1)
        player = str(input("Enter your game {Rock}, {Paper}, {Scissors} or {Quit} to quit - ").lower())

        if player == "quit":
            sleep(1)
            print("Goodbye :) ")
            exit()

        print("\nplayer chose {}".format(player))

        print("\nComputer chose = {}".format(comp))

        if player == comp:
            print("You got a draw")

        elif player == "rock" and comp == "scissors":
            player_live += 1
            print("You won!")
        elif player == "paper" and comp == "rock":
            player_live += 1
            print("You won!")
        elif player == "scissors" and comp == "paper":
            player_live += 1
            print("You won!")
        else:
            computer_live += 1
            print("You lost :( ")
        print("\nThe score is {} : {}".format(player_live, computer_live))

        if player_live == limits and computer_live != limits:
            sleep(1)
            print("Congratulation, you won. You have beaten the computer {} : {}".format(player_live, computer_live))

            sleep(time_difference)

            y = str(input("\nWill you like to play again? (Yes/No) - ").lower())
            if y == "yes":
                no_of_times_played += 1
                sleep(2)
                main()
            else:
                sleep(2)
                print("\nGoodbye, you played {} times".format(no_of_times_played))
                quit()


        elif player_live != limits and computer_live == limits:
            print("So sorry, you lost to the computer {} : {}".format(player_live, computer_live))

            sleep(time_difference)

            y = str(input("\nWill you like to play again? (Yes/No) - ")).lower()
            if y == "yes":
                no_of_times_played += 1
                sleep(2)
                main()
            else:
                sleep(2)
                print("\nGoodbye, you played {} times".format(no_of_times_played))
                quit()
main()

