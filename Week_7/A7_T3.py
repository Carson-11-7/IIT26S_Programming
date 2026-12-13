
WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturnday",
    "Sunday",
)


def read_file(filename: str, rows: list[str]) -> None:
    print('Reading file "{}".'.format(filename))
    rows.clear()

    with open(filename, "r", encoding="utf-8") as filehandle:
        filehandle.readline()

        for line in filehandle:
            if line == "\n":
                continue

            rows.append(line.rstrip("\n"))


def analyse_timestamps(rows: list[str], results: list[str]) -> None:
    print("Analysing timestamps.")

    weekday_timestamp_amount: list[int] = [0, 0, 0, 0, 0, 0, 0]

    for i in range(len(rows)):
        for j in range(len(WEEKDAYS)):
            if rows[i].startswith(WEEKDAYS[j]):
                weekday_timestamp_amount[j] += 1

    for i in range(len(WEEKDAYS)):
        results.append(
            " - {} {} stamps".format(
                WEEKDAYS[i],
                weekday_timestamp_amount[i]
            )
        )

    weekday_timestamp_amount.clear()


def display_results(results: list[str]) -> None:
    print("Displaying results.")
    print("### Timestamp analysis ###")

    for result in results:
        print(result)

    print("### Timestamp analysis ###")


def main() -> None:
    rows: list[str] = []
    results: list[str] = []

    print("Program starting")

    filename: str = input("Insert filename: ")

    read_file(filename, rows)
    analyse_timestamps(rows, results)
    display_results(results)

    rows.clear()
    results.clear()

    print("Program ending")


if __name__ == "__main__":
    main()
