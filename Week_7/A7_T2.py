
def parse_input(string: str) -> list[int]:
    numbers: list[int] = []
    values: list[str] = string.split(",")

    for value in values:
        if value.isdigit():
            number: int = int(value)
            numbers.append(number)
        else:
            print(f"Invalid value {value} detected.")

    return numbers


def analyse_content(numbers: list[int]) -> None:
    if len(numbers) == 0:
        print("No values to analyse.")

    total: int = sum(numbers)

    print(f"There are {len(numbers)} integers in the list.")

    if total % 2 == 0:
        print(f"Sum of the integers is {total} and it's even.")
    else:
        print(f"Sum of the integers is {total} and it's odd.")


def main() -> None:
    print("Program starting.")

    string: str = input("Insert comma separated integers: ")
    numbers: list[int] = parse_input(string)

    analyse_content(numbers)

    print("Program ending.")


if __name__ == "__main__":
    main()
