print("=" * 30)
print("Welcome to the Modular and Packager App!")
print("=" * 30)

while True:
    print("\nPlease select a module to explore:")
    print("1. Date and Time")
    print("2. File Operations")
    print("3. Math Operations")
    print("4. Generate unique ID")
    print("5. Random Data Generator")
    print("6. Explore Module Attibutes")
    print("6. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        
        while True:

            import date_and_time

            print("-" * 30)
            print("Date and Time Module:")
            print("-" * 30)
            print("1. Show Current Time")
            print("2. Stopwatch")
            print("3. Custom Date Formatter")
            print("4. Date Difference")
            print("5. Back to Main Menu")

            dt_choice = input("\nEnter your choice (1-5): ")

            if dt_choice == "1":
                date_and_time.show_current_time()

            elif dt_choice == "2":
                date_and_time.stopwatch()

            elif dt_choice == "3":
                date_and_time.custom_date_formatter()

            elif dt_choice == "4":
                date_and_time.date_difference()

            elif dt_choice == "5":
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 5.")

    elif choice == "2":
        while True:
            import file_module

            print("-" * 30)
            print("File Operations Module:")
            print("-" * 30)
            print("1. Create a File")
            print("2. Write to a File")
            print("3. Read a File")
            print("4. Append to a File")
            print("5. Back to Main Menu")

            file_choice = input("\nEnter your choice (1-5): ")

            if file_choice == "1":

                filename = input("Enter the name of the file to create: ")
                file_module.create_file(filename)

            elif file_choice == "2":

                filename = input("Enter the name of the file to write to: ")
                text = input("Enter the text to write: ")
                file_module.write_file(filename, text)

            elif file_choice == "3":

                filename = input("Enter the name of the file to read: ")
                content = file_module.read_file(filename)

                if content is not None:
                    print("\nFile Content:\n", content)

            elif file_choice == "4":

                filename = input("Enter the name of the file to append to: ")
                text = input("Enter the text to append: ")
                file_module.append_file(filename, text)

            elif file_choice == "5":
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
    elif choice == "3":
        while True:
            import math_functions

            print("-" * 30)
            print("Math Operations Module:")
            print("-" * 30)
            print("1. Trigonometry Functions")
            print("2. Logarithm Functions")
            print("3. Factorial Function")
            print("4. Compound Interest Calculator")
            print("5. Back to Main Menu")

            math_choice = input("\nEnter your choice (1-5): ")

            if math_choice == "1":
                angle = float(input("Enter the angle in degrees: "))
                print(f"Sine: {math_functions.sine(angle)}")
                print(f"Cosine: {math_functions.cosine(angle)}")
                print(f"Tangent: {math_functions.tangent(angle)}")

            elif math_choice == "2":
                number = float(input("Enter a number: "))
                print(f"Natural Log: {math_functions.natural_log(number)}")
                print(f"Log Base 10: {math_functions.log_base_10(number)}")

                base = float(input("\nEnter a custom base for logarithm: "))
                print(f"Custom Log (base {base}): {math_functions.custom_log(number, base)}")

            elif math_choice == "3":
                number = int(input("Enter a non-negative integer: "))
                print(f"Factorial: {math_functions.factorial(number)}")

            elif math_choice == "4":
                principal = float(input("Enter the principal amount: "))
                rate = float(input("Enter the annual interest rate (in %): "))
                time = float(input("Enter the time in years: "))
                compounds_per_year = int(input("Enter the number of times interest is compounded per year: "))

                amount, compound_interest = math_functions.calculate_compound_interest(principal, rate, time, compounds_per_year)

                print(f"Total Amount after {time} years: {amount:.2f}")
                print(f"Compound Interest Earned: {compound_interest:.2f}")

            elif math_choice == "5":
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
    elif choice == "4":
        import uuid

        print("-" * 30)
        print("Unique ID Generator Module:")
        print("-" * 30)

        unique_id = str(uuid.uuid4())

        print(f"Generated Unique ID: {unique_id}")
    elif choice == "5":
        import random_functions

        print("-" * 30)
        print("Random Data Generator Module:")
        print("-" * 30)

        while True:
            print("1. Generate Random Number")
            print("2. Generate Random List")
            print("3. Generate Random Password")
            print("4. Generate OTP")
            print("5. Back to Main Menu")

            random_choice = input("\nEnter your choice (1-5): ")

            if random_choice == "1":
                start = int(input("Enter the start of the range: "))
                end = int(input("Enter the end of the range: "))
                print(f"Random Number: {random_functions.generate_random_number(start, end)}")

            elif random_choice == "2":
                size = int(input("Enter the size of the list: "))
                start = int(input("Enter the start of the range for list elements: "))
                end = int(input("Enter the end of the range for list elements: "))
                print(f"Random List: {random_functions.generate_random_list(size, start, end)}")

            elif random_choice == "3":
                length = int(input("Enter the length of the password: "))
                print(f"Random Password: {random_functions.generate_random_password(length)}")

            elif random_choice == "4":
                length = int(input("Enter the length of the OTP (default is 6): ") or 6)
                print(f"Generated OTP: {random_functions.generate_otp(length)}")

            elif random_choice == "5":
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
    elif choice == "6":

        print("-" * 30)
        print("Explore Module Attributes:")
        print("-" * 30)

        module_name = input("Enter the name of the module to explore (e.g., math_functions): ")
        try:
            module = __import__(module_name)
            print(f"\nAttributes and Functions in {module_name} module:")
            print(dir(module))

        except ImportError:
            print(f"Error: Module '{module_name}' not found. Please ensure the module name is correct.")


    elif choice == "7":
        print("Thank you for using the Modular and Packager App. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 7.")
