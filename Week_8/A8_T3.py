
import numberfiles


def show_options() -> None:
    print("""Options:
    1 - Read values
    2 - Amount of values
    3 - Calculate sum
    4 - Calculate average
    0 - Exit""")


def main() -> None:
    print("Program starting.")

    numbers: list[float] = []

    while True:
        show_options()
        choice = int(input("Your choice: "))

        if choice == 0:
            print("Exiting program.")
            break

        elif choice == 1:
            filename = input("Insert filename: ")
            numbers = numberfiles.readNumbers(filename)
            print("Values read successfully.")

        elif choice == 2:
            print(f"Amount of values: {numberfiles.calculateAmount(numbers)}")

        elif choice == 3:
            print(f"Sum: {numberfiles.calculateSum(numbers)}")

        elif choice == 4:
            if len(numbers) > 0:
                print(f"Average: {numberfiles.calculateAverage(numbers)}")
            else:
                print("No values available.")

        else:
            print("Unknown option!")

        print()

    print("Program ending.")


if __name__ == "__main__":
    main()
