
import time


def main() -> None:
    print("Program starting.")
    pause_time = 0

    while True:
        choice = options()

        if choice == 0:
            print("Exiting program.")
            print()
            print("Program ending.")
            break

        elif choice == 1:
            pause_time = float(input("Insert pause duration (s): "))
            print()

        elif choice == 2:
            pause_duration_check(pause_time)

        else:
            print("Unknown option!")


def options() -> int:
    print("Options:")
    print("1 - Set pause duration")
    print("2 - Activate pause")
    print("0 - Exit")

    choice = int(input("Your choice: "))
    return choice


def activate_pause(pause_time: float) -> None:
    time.sleep(pause_time)


def pause_duration_check(pause_time: float) -> None:
    if pause_time > 0:
        print(f"Pausing for {pause_time} seconds")
        activate_pause(pause_time)
        print("Unpaused.")
        print()
    else:
        print("Pause is not set")
        print("Set pause first")
        print()


if __name__ == "__main__":
    main()
