
import sys

def readValues(PFilename: str, values: list[int]) -> None:
    values.clear()
    try:
        with open(PFilename, "r", encoding="UTF-8") as source:
            for line in source:
                value = line.strip()
                if len(value) == 0:
                    continue
                values.append(int(value))
    except (OSError, ValueError):
        print("Couldn't read file {}".format(PFilename))
        sys.exit(1)
    return None

def merge(PLeft: list[int], PRight: list[int], PMerge: list[int], PAsc: bool = True) -> None:
    PMerge.clear()
    i = 0
    j = 0

    while i < len(PLeft) and j < len(PRight):
        if PAsc and PLeft[i] <= PRight[j]:
            PMerge.append(PLeft[i])
            i += 1
        elif not PAsc and PLeft[i] >= PRight[j]:
            PMerge.append(PLeft[i])
            i += 1
        else:
            PMerge.append(PRight[j])
            j += 1

    while i < len(PLeft):
        PMerge.append(PLeft[i])
        i += 1

    while j < len(PRight):
        PMerge.append(PRight[j])
        j += 1

    return None

def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    if len(PValues) <= 1:
        return None

    mid = len(PValues) // 2

    left_half = PValues[:mid]
    right_half = PValues[mid:]

    mergeSort(left_half, PAsc)
    mergeSort(right_half, PAsc)

    merge(left_half, right_half, PValues, PAsc)

    return None

def displayValues(values: list[int]) -> None:
    print(", ".join(str(value) for value in values))
    return None

def main() -> None:
    values: list[int] = []

    print("Program starting.")

    if len(sys.argv) == 2:
        filename = sys.argv[1]
        print("The filename '{}' was passed via CLI.".format(filename))
    else:
        filename = input("Insert filename: ")

    readValues(filename, values)

    print("Raw '{}' -> ".format(filename), end="")
    displayValues(values)

    mergeSort(values)
    print("Ascending '{}' -> ".format(filename), end="")
    displayValues(values)

    mergeSort(values, PAsc=False)
    print("Descending '{}' -> ".format(filename), end="")
    displayValues(values)

    values.clear()

    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
