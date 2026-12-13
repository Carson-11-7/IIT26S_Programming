
def check_user_input(PNum: str) -> float | None:
    try:
        return float(PNum)
    except ValueError:
        print("Error! '{}' couldn't be converted to float.".format(PNum))
        return None


def main() -> None:
    print("Program starting.")
    total = 0.0

    while True:
        num = input("Insert a floating-point value (0 to stop): ")
        checked = check_user_input(num)

        if checked is None:
            continue

        if checked == 0:
            break

        total += checked

    print("Final sum is {:.2f}".format(total))
    print("Program ending.")


if __name__ == "__main__":
    main()
