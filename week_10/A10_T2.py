def readValues(PFilename: str, PValues: list[int]) -> None:
    with open(PFilename, "r", encoding="UTF-8") as file:
        for line in file:
            line = line.strip()
            if len(line) == 0:
                continue
            PValues.append(int(line))
    return None


def sumOfValues(PValues: list[int]) -> int:
    print("# --- Sum of numbers --- #")
    total = 0
    for value in PValues:
        total += value
    print(total)
    print("# --- Sum of numbers --- #")
    return total


def productOfValues(PValues: list[int]) -> int:
    print("# --- Product of numbers --- #")
    prod = 1
    for value in PValues:
        prod *= value
    print(prod)
    print("# --- Product of numbers --- #")
    return prod


def main() -> None:
    print("Program starting.")
    Values: list[int] = []
    filename = input("Insert filename: ")
    readValues(filename, Values)
    sumOfValues(Values)
    productOfValues(Values)
    Values.clear()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()