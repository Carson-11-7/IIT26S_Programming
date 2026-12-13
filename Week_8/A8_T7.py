import A8_T7_Lib as lib
from svgwrite import Drawing


def show_choices() -> None:
    print("Options:\n1 - Draw square\n2 - Draw circle\n3 - Draw hexagon\n4 - Save svg\n0 - Exit")
    return None


def ask_choice() -> int:
    choice = input("Your choice: ")
    try:
        availability = int(choice)
    except ValueError:
        return -1
    return availability


def main() -> None:
    print("Program starting.")
    dwg = Drawing()
    while True:
        show_choices()
        choice = ask_choice()
        if choice == 1:
            lib.drawSquare(dwg)
        elif choice == 2:
            lib.drawCircle(dwg)
        elif choice == 3:
            lib.drawHexagon(dwg)
        elif choice == 4:
            lib.saveSvg(dwg)
        elif choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown choice!")
        print()
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()
