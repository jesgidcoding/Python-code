# Trying to create a scientific calculator
from time import sleep
from math import *
from statistics import *
from os import *
from collections import Counter


def clear_screen():
    if name == 'nt':
        system('cls')
    else:
        system('clear')


def display_menu():
    menu = {
        "Basic Math": [
            "Simple mathematics",
            "Trigonometric ratio",
            "Permutation or Commutation",
            "Factorial",
            "Statistics"
        ],
        "Equations": [
            "Matrices",
            "Quadratic equation",
            "Cubic equation",
            "Simultaneous equation"
        ],
        "Geometry": [
            "Area",
            "Volume",
            "Polygons (no. of sides, interior/exterior angles, type)"
        ],
        "Conversions & Misc.": [
            "Modulo",
            "Speed",
            "Angle conversion",
            "Mass",
            "Litre",
            "Inverse"
        ]
    }

    print("\n" + "=" * 40)
    print("          Scientific Calculator")
    print("=" * 40)

    count = 1
    for category, items in menu.items():
        print(f"\n{category}:")
        for item in items:
            print(f" {count:2} = {item}")
            count += 1
    print("=" * 40)

#This function is called for the calculation of the mode due to the function
# always calling the first value when no value appears more than once

def Calculate_mode(data):
    freq = Counter(data)
    max_count = max(freq.values())
    modes = [k for k, v in freq.items() if v == max_count]

    if max_count == 1 or len(modes) > 1:
        return None  # No unique mode
    else:
        return modes[0]  # Unique mode

##################################################################

def main():

    global result

    while True:

        clear_screen()
        display_menu()
        choice = int(input("\nWhich type of calculation do you intend to do - "))


#simple mathematics
        if choice == 1:

            choice_1 = True

            while choice_1:
                clear_screen()

                print("\nYou choose Simple mathematics, "
                      "enter the values you want to calculate below with the operator(+, -, * ,/ , ^, sqrt, cbrt); ")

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
                    result = first_number * sqrt(second_number)

                elif operator == "cbrt":
                    result = first_number * pow(second_number, 1/3)

                else:
                    print("Error!! ")
                    sleep(1)
                    main()

        #To display the result
                if operator == "sqrt" or operator == "cbrt":
                    main_result = "\n {} of {} = {}\n".format(operator, second_number, result)
                else:
                    main_result = "\n {} {} {} = {}\n".format(first_number, operator, second_number, result)
                print(main_result)

        #Re-do calculation
                if str(input("Would you like to re-do another calculation? - ")).lower() == "yes":
                    sleep(0.5)
                    continue
                else:
                    sleep(0.5)
                    main()


#Trigonometric ratio
        elif choice == 2:

            choice_2 = True

            while choice_2:

                clear_screen()
                print("\nYou choose trigonometric ratio(sin, cos, tan, log, etc.),"
                      " enter the values you want to calculate below with the operator; ")

                trig_cond = str(input("\nDo you intend on finding the inverse? ")).lower()
                clear_screen()

                if trig_cond == "no":

                    trig = str(input("\nEnter the trigonometry = ")).lower()
                    number = int(input("Enter the number = "))
                    num = radians(number)
                    sleep(1)

                    if trig == "sin":
                        result = sin(num)
                    elif trig == "cos":
                        result = cos(num)
                    elif trig == "tan":
                        result = tan(num)
                    elif trig == "log":
                        result = log10(number)

                    print("\n {}({}) = {}\n".format(trig, number, result))


                elif trig_cond == "yes":

                    trig = str(input("\nEnter the trigonometry you want to find the inverse of = "))
                    number = float(input("Enter the number = "))
                    sleep(1)

                    if trig == "sin":
                        result = asin(number) * (180 / pi)
                    elif trig == "cos":
                        result = acos(number) * (180 / pi)
                    elif trig == "tan":
                        result = atan(number) * (180 / pi)

                else:
                    print("Error!! ")
                    sleep(1)
                    main()

                    print("\n{}({}) = {}\n".format(trig, number, result))
                    sleep(1)

        #To display the result
                if str(input("Would you like to re-do another calculation? - ")).lower() == "yes":
                    sleep(0.5)
                    continue
                else:
                    sleep(0.5)
                    main()

#permutation and Combination
        elif choice == 3:

            choice_3 = True

            while choice_3:

                clear_screen()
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

                # To display the result
                if str(input("Would you like to re-do another calculation? - ")).lower() == "yes":
                    sleep(0.5)
                    continue
                else:
                    sleep(0.5)
                    main()
#Factorial
        elif choice == 4:

            choice_4 = True

            while choice_4:

                clear_screen()
                print("\nYou choose Factorial, enter the number you want to find the factorial of below; ")
                sleep(0.8)

                first_number = int(input("\nEnter the number = "))

                result = factorial(first_number)
                sleep(0.3)
                print(" {} factorial = {}\n".format(first_number, result))
                sleep(0.5)

                # To display the result
                if str(input("Would you like to re-do another calculation? - ")).lower() == "yes":
                    sleep(0.5)
                    continue
                else:
                    sleep(0.5)
                    main()
#statistics
        elif choice == 5:

            clear_screen()
            print("You chose statistics\n")
            sleep(1)
            option = str(input("Do you intend to find the Measure of central tendency[Mean, median or mode] (Y/N)? - ")).lower()
            sleep(1)

            if option == "yes" or option == "y":
                clear_screen()
                Grouped_or_ungrouped = str(input("\nIs the data Grouped(G) or ungrouped(g)? "))

                if Grouped_or_ungrouped == "g" or Grouped_or_ungrouped == "ungrouped":

                    sleep(1)

                    while True:
                        # Ask the user to enter all numbers at once, separated by commas
                        clear_screen()

                        user_input = input("\nEnter numbers separated by commas (e.g. 10, 20, 30): ")

                        # Try to process the input
                        try:
                            # Convert input string to list of floats
                            data = []
                            for num in user_input.split(','):
                                if num.strip() != '':
                                    data.append(float(num.strip()))

                            # Check if the list is not empty
                            length_of_data = len(data)
                            if length_of_data > 0:
                                the_mean = mean(data)
                                the_median = median(data)
                                the_mode = Calculate_mode(data)
                                mean_deviation = sum(abs(x - the_mean) for x in data) / length_of_data
                                variance = sum((x - the_mean) ** 2 for x in data) / length_of_data
                                standard_deviation = sqrt(variance)

                                sleep(1)
                                print()
                            #To give the results of the measure of central tendency
                                print("=" * 40)

                                print("Mean : {}".format(the_mean))
                                print("Median : {}".format(the_median))

                                if the_mode is not None:
                                    print("Mode : {}".format(the_mode))
                                    print()
                                else:
                                    print("Mode : No unique mode found")

                                print(f"Mean Deviation: {mean_deviation:.3f}")
                                print(f"Standard Deviation: {standard_deviation:.3f}")
                                print(f"Variance: {variance:.3f}")

                                print("=" * 40)
                            else:
                                print("\n No numbers entered. Cannot compute mean.")

                        except ValueError:
                            print("\n One or more values were invalid. Please enter only numbers separated by commas.")

                        #to re-do the calculation
                        sleep(1.4)
                        print()
                        if str(input("Would you like to re-do another calculation? ")).lower() == 'yes':
                            sleep(1)
                            continue
                        else:
                            sleep(1.3)
                            main()

                elif Grouped_or_ungrouped == "G" or Grouped_or_ungrouped == "Grouped":

                    sleep(1.1)

                    while True:
                        clear_screen()

                        def get_data_from_class_intervals():
                            n = int(input("\n*) Enter number of class intervals = "))
                            class_intervals = []
                            frequencies = []
                            clear_screen()

                            print("\nEnter class intervals and frequencies:")
                            print()
                            print("=" * 40)
                            for i in range(n):
                                lower = float(input(f"  Class {i + 1} lower bound: "))
                                upper = float(input(f"  Class {i + 1} upper bound: "))
                                freq = int(input(f"  Frequency for class {lower}-{upper}: "))
                                print("=" * 40)
                                sleep(0.7)
                                clear_screen()
                                class_intervals.append((lower, upper))
                                frequencies.append(freq)
                                print("=" * 40)

                            midpoints = [(lower + upper) / 2 for (lower, upper) in class_intervals]
                            return midpoints, frequencies, class_intervals

                        def get_data_from_midpoints():
                            n = int(input("\n*) Enter number of midpoints = "))
                            midpoints = []
                            frequencies = []
                            clear_screen()

                            print("\nEnter midpoints and their frequencies:")
                            print()
                            print("=" * 40)
                            for i in range(n):
                                x = float(input(f"  Midpoint {i + 1}: "))
                                f = int(input(f"  Frequency for {x}: "))
                                print("=" * 40)
                                sleep(0.7)
                                clear_screen()
                                midpoints.append(x)
                                frequencies.append(f)
                                print("=" * 40)

                            # Estimate class intervals
                            if n > 1:
                                width = midpoints[1] - midpoints[0]
                                class_intervals = [(x - width / 2, x + width / 2) for x in midpoints]
                            else:
                                class_intervals = [(midpoints[0] - 0.5, midpoints[0] + 0.5)]

                            return midpoints, frequencies, class_intervals

                        def calculate_mean(midpoints, frequencies):
                            fx_list = [x * f for x, f in zip(midpoints, frequencies)]
                            total_fx = sum(fx_list)
                            total_f = sum(frequencies)
                            return total_fx / total_f if total_f != 0 else None, fx_list, total_fx, total_f

                        def calculate_median(class_intervals, frequencies):
                            cumulative = []
                            total = 0
                            for f in frequencies:
                                total += f
                                cumulative.append(total)

                            N = sum(frequencies)
                            N_by_2 = N / 2

                            for i, cum in enumerate(cumulative):
                                if cum >= N_by_2:
                                    median_class_index = i
                                    break

                            L = class_intervals[median_class_index][0]
                            F = cumulative[median_class_index - 1] if median_class_index > 0 else 0
                            f = frequencies[median_class_index]
                            h = class_intervals[median_class_index][1] - class_intervals[median_class_index][0]

                            return L + ((N_by_2 - F) / f) * h if f != 0 else None

                        def calculate_mode(class_intervals, frequencies):
                            modal_index = frequencies.index(max(frequencies))
                            L = class_intervals[modal_index][0]
                            f1 = frequencies[modal_index]
                            f0 = frequencies[modal_index - 1] if modal_index > 0 else 0
                            f2 = frequencies[modal_index + 1] if modal_index < len(frequencies) - 1 else 0
                            h = class_intervals[modal_index][1] - class_intervals[modal_index][0]

                            denominator = (2 * f1 - f0 - f2)
                            return L + ((f1 - f0) / denominator) * h if denominator != 0 else None

                        def calculate_mean_deviation(midpoints, frequencies, mean):
                            total_f = sum(frequencies)
                            if total_f == 0:
                                return None
                            # Sum of |x - mean| * f
                            sum_abs_diff = sum(abs(x - mean) * f for x, f in zip(midpoints, frequencies))
                            return sum_abs_diff / total_f

                        def calculate_variance(midpoints, frequencies, mean):
                            total_f = sum(frequencies)
                            if total_f == 0:
                                return None
                            # Sum of (x - mean)^2 * f
                            sum_sq_diff = sum(((x - mean) ** 2) * f for x, f in zip(midpoints, frequencies))
                            return sum_sq_diff / total_f

                        def calculate_standard_deviation(variance):
                            if variance is None:
                                return None
                            return variance ** 0.5

                        def display_table(midpoints, frequencies, fx_list, class_intervals=None):
                            print()
                            print("\n  Frequency Table:")
                            print()

                            if class_intervals:
                                sleep(1.1)
                                print("-" * 57)
                                print(
                                    f"{'Class-Interval':>17} | {'Midpoint(x)':>6} | {'Frequency(f)':>5} | {'f(x)':>7}")
                                print("-" * 57)
                                for (lower, upper), x, f, fx in zip(class_intervals, midpoints, frequencies, fx_list):
                                    interval = f"{lower:.1f} - {upper:.1f}"
                                    print(f"{interval:>14} {'  '} | {x:>7.1f} {'   '} | {f:>7} {'    '} | {fx:>7.1f}")
                                print("-" * 57)
                                # To display the result
                                print(
                                    f"{'TOTAL =':>12} {'                  '} | {sum(frequencies):>7} {'    '} | {sum(fx_list):>7.1f}")
                            else:
                                sleep(1.1)
                                print("-" * 36)
                                print(f"{'Midpoint(x)':>10} | {'Frequency(f)':>10} | {'f(x)':>5}")
                                print("-" * 36)
                                for x, f, fx in zip(midpoints, frequencies, fx_list):
                                    print(f"{x:>9.2f} {' '} | {f:>7} {'    '} | {fx:>5.2f}")
                                print("-" * 36)
                                # To display the result
                                print(f"{'TOTAL =':>10} {''}  {sum(frequencies):>8} {'     '}| {sum(fx_list):>4.1f}")

                        print("\nChoose data format:")
                        print("1. Class intervals")
                        print("2. Midpoints")
                        print("3. QUIT")
                        choice = input("\nEnter 1 or 2 or 3(to quit): ")

                        if choice == "1":
                            sleep(1)
                            midpoints, frequencies, class_intervals = get_data_from_class_intervals()
                            show_intervals = True
                        elif choice == "2":
                            sleep(1)
                            midpoints, frequencies, class_intervals = get_data_from_midpoints()
                            show_intervals = False
                        elif choice == "3":
                            sleep(1)
                            main()
                        else:
                            sleep(0.6)
                            print("Invalid choice.")
                            return

                        Mean, fx_list, total_fx, total_f = calculate_mean(midpoints, frequencies)
                        Median = calculate_median(class_intervals, frequencies)
                        Mode = calculate_mode(class_intervals, frequencies)
                        Mean_deviation = calculate_mean_deviation(midpoints, frequencies, Mean)
                        Variance = calculate_variance(midpoints, frequencies, Mean)
                        Standard_deviation = calculate_standard_deviation(Variance)

                        display_table(midpoints, frequencies, fx_list, class_intervals if show_intervals else None)

                        print("\n Results:")
                        sleep(1)
                        print(f"Mean:   {Mean:.3f}" if Mean is not None else "Mean: Undefined")
                        print(f"Median: {Median:.3f}" if Median is not None else "Median: Undefined")
                        print(f"Mode:   {Mode:.3f}" if Mode is not None else "Mode: Undefined")
                        print()
                        print(f"Mean_deviation:   {Mean_deviation:.3f}" if Mean_deviation is not None else "Mean_deviation: Undefined")
                        print(f"Standard_deviation:   {Standard_deviation:.3f}" if Standard_deviation is not None else "Standard_deviation: Undefined")
                        print(f"Variance:   {Variance:.3f}" if Variance is not None else "Variance: Undefined")

                        # to re-do the calculation
                        sleep(1.4)
                        print()
                        if str(input("Would you like to re-do another calculation? ")).lower() == 'yes':
                            sleep(1)
                            continue
                        else:
                            sleep(1.2)
                            main()

                        if __name__ == "__main__":
                            main()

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

