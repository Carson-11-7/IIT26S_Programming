def read_file(PFilename: str) -> list[int]:
    values: list[int] = []

    with open(PFilename, "r", encoding="UTF-8") as file:
        for line in file:
            line = line.strip()

            if len(line) == 0:
                continue

            values.append(int(line))

    return values


def Vertical(values: list[int]) -> None:
    print("# --- Vertically --- #")

    for value in values:
        print(value)

    print("# --- Vertically --- #")
    return None


def Horizontal(values: list[int]) -> None:
    print("# --- Horizontally --- #")
    print(", ".join(str(value) for value in values))
    print("# --- Horizontally --- #")
    return None


def main() -> None:
    print("Program starting.")
    filename = input("Insert filename: ")

    values = read_file(filename)

    Vertical(values)
    Horizontal(values)

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()