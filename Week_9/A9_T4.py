
temp_min = -273.15
temp_max = 10000


def collect_celsius() -> float:
    feed = input("Insert Celsius: ")

    try:
        cel = float(feed)
    except ValueError:
        raise ValueError("could not convert string to float: '{}'".format(feed))

    if cel < temp_min or cel > temp_max:
        raise Exception("{} temperature out of range.".format(feed))

    return cel


def main() -> None:
    print("Program starting.")

    try:
        celsius = collect_celsius()
        print("You inserted {} °C".format(celsius))
    except ValueError as error:
        print(error)
    except Exception as error:
        print(error)

    print("Program ending.")


if __name__ == "__main__":
    main()
