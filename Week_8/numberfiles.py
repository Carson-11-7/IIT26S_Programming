def readNumbers(PFilename: str) -> list[float]:
    numbers = []

    with open(PFilename, "r") as file:
        for line in file:
            cleaned_line = line.strip()

            if cleaned_line != "":
                numbers.append(float(cleaned_line))

    return numbers


def calculateAmount(PNumbers: list[float]) -> int:
    return len(PNumbers)


def calculateSum(PNumbers: list[float]) -> float:
    return sum(PNumbers)


def calculateAverage(PNumbers: list[float]) -> float:
    return round(sum(PNumbers) / len(PNumbers), 1)