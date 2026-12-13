
import random

random.seed(1234)

CHOICES = ("rock", "paper", "scissors")

ARTS = (
    """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""",
    """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""",
    """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
)


class Player:
    name: str = ""
    wins: int = 0
    losses: int = 0
    draws: int = 0


def show_menu() -> None:
    print()
    print("Options:\n1 - Rock\n2 - Paper\n3 - Scissors\n0 - Quit game")


def show_choice(player: Player, choice: int) -> None:
    print("{} chose {}.".format(player.name, CHOICES[choice - 1]))
    print(ARTS[choice - 1])
    print("#" * 25)


def play(user: Player, bot: Player, user_choice: int) -> None:
    bot_choice: int = random.randint(1, 3)

    print("Rock! Paper! Scissors!")

    show_choice(user, user_choice)
    show_choice(bot, bot_choice)

    print()

    if user_choice == bot_choice:
        print("Draw! Both players chose {}.".format(CHOICES[user_choice - 1]))
        user.draws += 1
        bot.draws += 1
        return

    if (
        (user_choice == 1 and bot_choice == 3)
        or (user_choice == 2 and bot_choice == 1)
        or (user_choice == 3 and bot_choice == 2)
    ):
        print(
            "{} {} beats {} {}".format(
                user.name,
                CHOICES[user_choice - 1],
                bot.name,
                CHOICES[bot_choice - 1]
            )
        )
        user.wins += 1
        bot.losses += 1
    else:
        print(
            "{} {} beats {} {}".format(
                bot.name,
                CHOICES[bot_choice - 1],
                user.name,
                CHOICES[user_choice - 1]
            )
        )
        user.losses += 1
        bot.wins += 1


def show_results(user: Player, bot: Player) -> None:
    print()
    print("Results:")

    print(
        "{} - wins ({}) - losses ({}) - draws ({})".format(
            user.name, user.wins, user.losses, user.draws
        )
    )

    print(
        "{} - wins ({}) - losses ({}) - draws ({})".format(
            bot.name, bot.wins, bot.losses, bot.draws
        )
    )

    print()


def main() -> None:
    print("Program starting.")
    print("Welcome to the rock-paper-scissors game!")

    user = Player()
    user.name = input("Insert player name: ")

    bot = Player()
    bot.name = "RPS-3PO"

    print("Welcome!\nYour opponent is {}.\nGame starts...".format(bot.name))

    while True:
        show_menu()

        choice: str = input("Your choice: ")

        if choice == "1" or choice == "2" or choice == "3":
            play(user, bot, int(choice))
        elif choice == "0":
            break
        else:
            print("Unknown option.")

    show_results(user, bot)

    print("Program ending.")


if __name__ == "__main__":
    main()
