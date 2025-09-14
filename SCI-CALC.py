# Trying to create a scientific calculator

import math
from time import sleep
from math import factorial
import statistics




def main():

    global result
    Run = True

    while Run:

        print("\n1 = Simple mathematics\n"
                "2 = Trigonometric ratio\n"
                "3 = Permutation or Commutation\n"
                "4 = Factorial\n"
                "5 = Statistics\n"
                "6 = Matrices\n"
                "7 = Quadratic equation\n"
                "8 = Cubic equation\n"
                "9 = simultaneous equation\n"
                "10 = Area\n"
                "11 = Volume\n"
                "12 = Modulo\n"
                "13 = Speed\n"
                "14 = Angle conversion\n"
                "15 = Mass\n"
                "16 = Litre\n"
                "17 = Inverse\n"
                "18 = polygons(no of sides, interior angles, exterior angles, type of polygon)\n"
              )

        choice = int(input("\nWhich type of calculation do you intend to do - "))


#simple mathematics
        if choice == 1:

            print("\nYou choose Simple mathematics, enter the values you want to calculate below with the operator(+, -, * ,/ , ^, sqrt, cbrt); ")

            first_number = int(input("\nEnter the first value = "))
            operator = str(input("Enter the operator = "))
            second_number = int(input("Enter the second value = "))
            sleep(1)

            if operator == "+":
                result = first_number + second_number

            elif operator == "-":
                result = first_number - second_number

            elif operator == "*":
                result = first_number * second_number

            elif operator == "/":
                result = first_number / second_number

            elif operator == "^":
                result = first_number ** second_number

            elif operator == "sqrt":
                result = first_number * math.sqrt(second_number)

            elif operator == "cbrt":
                result = first_number * math.cbrt(second_number)

            else:
                print("Error!! ")
                sleep(1)
                main()

    #To display the result
            if operator == "sqrt" or operator == "cbrt":
                main_result = "\n {} of {} = {}\n".format(operator, second_number, result)
            else:
                main_result = "\n{} {} {} = {}\n".format(first_number, operator, second_number, result)
            print(main_result)

    #Re-loop
            if str(input("Would you like to re-use the calculator? - ")).lower() == "yes":
                sleep(0.5)
                main()
            else:
                sleep(0.5)
                print("\nThanks for using my calculator :)")
                break

            Run = False

#Trigonometric ratio
        elif choice == 2:
            print("\nYou choose trigonometric ratio(sin, cos, tan, log, etc.),"
                  " enter the values you want to calculate below with the operator; ")

            trig_cond = str(input("\nDo you intend on finding the inverse? ")).lower()

            if trig_cond == "no":

                trig = str(input("\nEnter the trigonometry = ")).lower()
                number = int(input("Enter the number = "))
                num = math.radians(number)
                sleep(1)

                if trig == "sin":
                    result = math.sin(num)
                elif trig == "cos":
                    result = math.cos(num)
                elif trig == "tan":
                    result = math.tan(num)
                elif trig == "log":
                    result = math.log10(number)

                print("\n{}({}) = {}\n".format(trig, number, result))


            elif trig_cond == "yes":

                trig = str(input("\nEnter the inverse trigonometry = "))
                number = float(input("Enter the number = "))
                sleep(1)

                if trig == "asin":
                    result = math.asin(number) * (180 / math.pi)
                elif trig == "acos":
                    result = math.acos(number) * (180 / math.pi)
                elif trig == "atan":
                    result = math.atan(number) * (180 / math.pi)

            else:
                print("Error!! ")
                sleep(1)
                main()

                print("\n{}({}) = {}\n".format(trig, number, result))
                sleep(1)

            if str(input("Would you like to re-use the calculator? - ")).lower() == "yes":
                sleep(0.5)
                main()
            else:
                sleep(0.5)
                print("\nThanks for using my calculator :)")
                break

            Run = False

#permutation and Combination
        elif choice == 3:
            intention = str(input("\nDo you intend to do Permutation(p) or Combination(c) ? ")).lower()
            sleep(0.6)

            if intention == "permutation" or intention == "p":

                first_number = int(input("\nEnter the first number = "))
                second_number = int(input("Enter the second number = "))
                sleep(1)

#permutation formular
                result = factorial(first_number) / factorial(first_number - second_number)
                actual_result = "\n{} Perm {} = {}".format(first_number, second_number, result)


            elif intention == "combination" or intention == "c":

                first_number = int(input("\nEnter the first number = "))
                second_number = int(input("Enter the second number = "))
                sleep(1)

#combination formular
                result = factorial(first_number) / factorial(first_number - second_number) * ( 1 / factorial(second_number))
                actual_result = "\n{} Comb {} = {}".format(first_number, second_number, result)

            else:
                print("Error!! ")
                sleep(1)
                main()

        #To display the result of permutation or combination
            print(actual_result)

            if str(input("Would you like to re-use the calculator? - ")).lower() == "yes":
                sleep(0.5)
                main()
            else:
                sleep(0.5)
                print("\nThanks for using my calculator :)")
                break

            Run = False

#Factorial
        elif choice == 4:
            print("\nYou choose Factorial, enter the number you want to find the factorial of below; ")
            sleep(0.8)

            first_number = int(input("\nEnter the number = "))

            result = math.factorial(first_number)
            sleep(0.3)
            print("{} factorial = {}\n".format(first_number, result))
            sleep(0.5)

            if str(input("Would you like to re-use the calculator? - ")).lower() == "yes":
                sleep(0.5)
                main()
            else:
                sleep(0.5)
                print("\nThanks for using my calculator :)")
                break

            Run = False

#statistics
        elif choice == 5:
            print("You chose statistic")
            sleep(1)

            data = []

            print("Enter numbers one by one. Type 'done' when finished:")

            while True:
                user_input = input("Enter a number (or type 'done'): ").strip()

                if user_input.lower() == 'done':
                    break

                # Try to convert input to float
                try:
                    number = float(user_input)
                    data.append(number)
                except ValueError:
                    print(" Invalid input. Please enter a valid number (e.g., 12.5) or 'done' to finish.")

            # Final check before calculating mean
            if len(data) > 0:
                mean = sum(data) / len(data)
                print("\n Mean of the data is:", mean)
            else:
                print("\n⚠ No valid numbers were entered. Cannot compute mean.")

#Matrices
        elif choice == 6:
            pass

#Quadratic equation
        elif choice == 7:
            pass

#Cubic equation
        elif choice == 8:
            pass

#Simultaneous equation
        elif choice == 9:
            pass

main()

