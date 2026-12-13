
DELIMITER = ";"

WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)


class TimeStamp:
    weekday: str = ""
    hour: int = 0
    consumption: float = 0.0
    price: float = 0.0


class DayUsage:
    weekday: str = ""
    usage: float = 0.0
    cost: float = 0.0


def read_timestamps(filename: str, timestamps: list[TimeStamp]) -> None:
    print('Reading file "{}".'.format(filename))
    timestamps.clear()

    with open(filename, "r", encoding="utf-8") as filehandle:
        filehandle.readline()

        for line in filehandle:
            row: str = line.rstrip()

            if len(row) == 0:
                continue

            data: list[str] = row.split(DELIMITER)

            timestamp = TimeStamp()
            timestamp.weekday = data[0]
            timestamp.hour = int(data[1])
            timestamp.consumption = float(data[2])
            timestamp.price = float(data[3])

            timestamps.append(timestamp)


def analyse_timestamps(
    timestamps: list[TimeStamp],
    results: list[str]
) -> None:
    print("Analysing timestamps.")
    results.clear()

    day_usages: list[DayUsage] = []

    for weekday in WEEKDAYS:
        day_usage = DayUsage()
        day_usage.weekday = weekday
        day_usages.append(day_usage)

    for timestamp in timestamps:
        for day_usage in day_usages:
            if timestamp.weekday == day_usage.weekday:
                day_usage.usage += timestamp.consumption
                day_usage.cost += timestamp.consumption * timestamp.price

    for day_usage in day_usages:
        results.append(
            " - {} usage {:.2f} kWh, cost {:.2f} €".format(
                day_usage.weekday,
                day_usage.usage,
                day_usage.cost
            )
        )

    day_usages.clear()


def display_results(results: list[str]) -> None:
    print("Displaying results.")
    print("### Electricity consumption summary ###")

    for result in results:
        print(result)

    print("### Electricity consumption summary ###")


def main() -> None:
    timestamps: list[TimeStamp] = []
    results: list[str] = []

    print("Program starting.")

    filename: str = input("Insert filename: ")

    read_timestamps(filename, timestamps)
    analyse_timestamps(timestamps, results)
    display_results(results)

    timestamps.clear()
    results.clear()

    print("Program ending.")


if __name__ == "__main__":
    main()
