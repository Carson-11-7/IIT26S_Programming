
def collect_integer(numbers: list[int]) -> list[int]:
    print("Collect positive integers.")

    while True:
        number: int = int(input("Insert positive integer (negative to stop): "))

        if number <= 0:
            break

        numbers.append(number)

    print("Stopped collecting positive integers.")
    return numbers


def display_contents(numbers: list[int]) -> None:
    if len(numbers) == 0:
        print("No integers to display.")
    else:
        print(f"Displaying {len(numbers)} integers:")

        for i in range(len(numbers)):
            print(f"- Index {i} => Original {i + 1} => Integer {numbers[i]}")


def main() -> None:
    print("Program starting.")

    numbers: list[int] = []
    numbers = collect_integer(numbers)

    display_contents(numbers)

    print("Program ending.")


if __name__ == "__main__":
    main()
