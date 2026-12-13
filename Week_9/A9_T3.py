
import sys


def read_file(PFilename: str) -> None:
    try:
        with open(PFilename, "r", encoding="utf-8") as file:
            content = file.read()
            print("## {} ##".format(PFilename))
            print(content, end="")
            print("## {} ##".format(PFilename))

    except FileNotFoundError:
        print('Couldn\'t read file "{}".'.format(PFilename))
        sys.exit(1)


def main() -> None:
    print("Program starting.")
    filename = input("Insert filename: ")
    read_file(filename)
    print("Program ending.")


if __name__ == "__main__":
    main()
