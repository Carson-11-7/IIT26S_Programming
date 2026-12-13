from datetime import datetime


MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
)

WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)


def ask_filename() -> str:
    return input("Insert filename: ")


def show_options() -> None:
    print(
        """Options:
1 - Calculate amount of timestamps during year
2 - Calculate amount of timestamps during month
3 - Calculate amount of timestamps during weekday
0 - Exit"""
    )


def read_timestamps(filename: str, timestamps: list[datetime]) -> None:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            cleaned_line = line.strip()
            timestamp = datetime.strptime(cleaned_line, "%Y-%m-%dT%H:%M")
            timestamps.append(timestamp)


def calculate_years(year: int, timestamps: list[datetime]) -> int:
    count = 0

    for timestamp in timestamps:
        if timestamp.year == year:
            count += 1

    return count


def calculate_months(month: str, timestamps: list[datetime]) -> int:
    count = 0

    for timestamp in timestamps:
        if MONTHS[timestamp.month - 1].lower() == month:
            count += 1

    return count


def calculate_weekdays(weekday: str, timestamps: list[datetime]) -> int:
    count = 0

    for timestamp in timestamps:
        if WEEKDAYS[timestamp.weekday()].lower() == weekday:
            count += 1

    return count


def main() -> None:
    print("Program starting.")

    timestamps: list[datetime] = []

    filename = ask_filename()
    read_timestamps(filename, timestamps)

    while True:
        show_options()

        try:
            choice = int(input("Your choice: "))
        except ValueError:
            print("Try again!")
            continue

        if choice == 0:
            print("Exiting program.")
            print()
            print("Program ending.")
            break

        elif choice == 1:
            year = int(input("Insert year: "))
            result_year = calculate_years(year, timestamps)
            print(f"Amount of timestamps during year '{year}' is {result_year}")
            print()

        elif choice == 2:
            month = input("Insert month: ").strip().lower()
            result_month = calculate_months(month, timestamps)
            print(f"Amount of timestamps during month '{month}' is {result_month}")
            print()

        elif choice == 3:
            weekday = input("Insert weekday: ").strip().lower()
            result_weekday = calculate_weekdays(weekday, timestamps)
            print(f"Amount of timestamps during weekday '{weekday}' is {result_weekday}")
            print()

        else:
            print("Unknown choice!")
            print()


if __name__ == "__main__":
    main()