

    import statistics

    data = [10, 20, 30, 40, 50]
    mean = statistics.mean(data)
    print("Mean of the data is:", mean)




    # Ask the user to enter numbers separated by commas
    user_input = input("Enter numbers separated by commas (e.g. 10, 20, 30): ")

    # Convert the string input into a list of numbers
    data = [float(num.strip()) for num in user_input.split(',')]

    # Calculate the mean
    mean = sum(data) / len(data)

    # Print the result
    print("Mean of the data is:", mean)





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
            print("❌ Invalid input. Please enter a valid number (e.g., 12.5) or 'done' to finish.")

    # Final check before calculating mean
    if len(data) > 0:
        mean = sum(data) / len(data)
        print("\n Mean of the data is:", mean)
    else:
        print("\n No valid numbers were entered. Cannot compute mean.")




### for values entered at the terminals seperated by commas;



import statistics

# Ask the user to enter all numbers at once, separated by commas
user_input = input("Enter numbers separated by commas (e.g. 10, 20, 30): ")

# Try to process the input
try:
    # Convert input string to list of floats
    data = [float(num.strip()) for num in user_input.split(',') if num.strip() != '']

    # Check if the list is not empty
    if len(data) > 0:
        mean = statistics.mean(data)
        print("\n✅ Mean of the data is:", mean)
    else:
        print("\n⚠ No numbers entered. Cannot compute mean.")

except ValueError:
    print("\n❌ One or more values were invalid. Please enter only numbers separated by commas.")




    text = "   Hello, World!   "
    print(text.strip())  # Output: "Hello, World!"

    text = "***Hello, World!!! ***"
    print(text.strip("*! "))  # Output: "Hello, World"

    text = "www.example.com"
    print(text.strip("cmowz."))  # Output: "example"
