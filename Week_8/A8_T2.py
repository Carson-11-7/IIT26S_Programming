
import calculator


def show_options() -> None:
    print("""Options:
    1 - Addition
    2 - Subtraction
    3 - Multiplication
    4 - Division
    0 - Exit""")


def ask_choice() -> int:
    choice = int(input("Your choice: "))
    return choice


def ask_value(prompt: str) -> float:
    return float(input(prompt))


def main() -> None:
    print("Program starting.")

    while True:
        show_options()
        choice = ask_choice()

        if choice == 0:
            print("Exiting program.")
            break

        elif choice == 1:
            a = ask_value("Insert first addend value: ")
            b = ask_value("Insert second addend value: ")
            print(f"{a} + {b} = {calculator.add(a, b)}")

        elif choice == 2:
            a = ask_value("Insert minuend value: ")
            b = ask_value("Insert subtrahend value: ")
            print(f"{a} - {b} = {calculator.subtract(a, b)}")

        elif choice == 3:
            a = ask_value("Insert multiplicand value: ")
            b = ask_value("Insert multiplier value: ")
            print(f"{a} * {b} = {calculator.multiply(a, b)}")

        elif choice == 4:
            a = ask_value("Insert dividend value: ")
            b = ask_value("Insert divisor value: ")

            if b == 0:
                print("Cannot divide by zero.")
            else:
                print(f"{a} / {b} = {calculator.divide(a, b)}")

        else:
            print("Unknown option!")

        print()

    print("Program ending.")


if __name__ == "__main__":
    main()