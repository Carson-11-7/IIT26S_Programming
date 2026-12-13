
def show_options() -> None:
    print("Options:\n1 - Insert line\n2 - Save lines\n0 - Exit")


def ask_choice() -> int:
    try:
        choice = int(input("Your choice: "))
    except ValueError:
        return -1
    return choice


def insert_line(lines: list[str]) -> None:
    line = input("Insert text: ")
    lines.append(line)


def save_lines(lines: list[str]) -> None:
    filename = input("Insert filename: ")

    try:
        with open(filename, "w", encoding="utf-8") as filehandle:
            for line in lines:
                filehandle.write(line + "\n")
    except OSError:
        print("Couldn't write file '{}'".format(filename))


def main() -> None:
    print("Program starting.")
    lines: list[str] = []

    try:
        while True:
            show_options()
            choice = ask_choice()

            if choice == 1:
                insert_line(lines)
                print()
            elif choice == 2:
                save_lines(lines)
                break
            elif choice == 0:
                break
            else:
                print("Unknown option!")

            print()

    except KeyboardInterrupt:
        if len(lines) == 0:
            print("\nClosing suddenly.")
        else:
            print("\nKeyboard interrupt and unsaved progress!")
            y_n = input("Save before quit (y/n)?: ")

            if y_n.lower() == "y":
                save_lines(lines)

    print("Program ending.")


if __name__ == "__main__":
    main()
