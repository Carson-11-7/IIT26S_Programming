
DELIMITER = ";"


class Timestamp:
    weekday: str = ""
    hour: int = 0
    consumption: float = 0.0
    price: float = 0.0


def read_timestamps(filename: str, timestamps: list[Timestamp]) -> None:
    print('Reading file "{}".'.format(filename))
    timestamps.clear()

    with open(filename, "r", encoding="utf-8") as filehandle:
        filehandle.readline()

        for line in filehandle:
            row: str = line.rstrip()

            if len(row) == 0:
                continue

            columns: list[str] = row.split(DELIMITER)

            timestamp = Timestamp()
            timestamp.weekday = columns[0]
            timestamp.hour = int(columns[1])
            timestamp.consumption = float(columns[2])
            timestamp.price = float(columns[3])

            timestamps.append(timestamp)


def display_timestamp(timestamps: list[Timestamp]) -> None:
    print("Electricity usage:")

    for timestamp in timestamps:
        total: float = timestamp.consumption * timestamp.price

        print(
            " - {} {:02d}:00, price {:.2f}, consumption {:.2f} kWh, total {:.2f} €".format(
                timestamp.weekday,
                timestamp.hour,
                timestamp.price,
                timestamp.consumption,
                total
            )
        )


def main() -> None:
    timestamps: list[Timestamp] = []

    print("Program starting")

    filename: str = input("Insert filename: ")

    read_timestamps(filename, timestamps)
    display_timestamp(timestamps)

    timestamps.clear()

    print("Program ending")


if __name__ == "__main__":
    main()
