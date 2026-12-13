import codecs
PLACES = ["home", "Galba's palace", "Otho's palace",
          "Vitellius' palace", "Vespasian's palace"]

player_progress = "player_progress.txt"


def rot13(text):
    result = codecs.encode(text,"rot_13")
    return result


def progress():
    with open(player_progress, "r", encoding = "UTF-8") as file:
        line = file.readlines()[-1]
        data = line.strip().split(";")
        current_location = data[0]
        next_location = data[1]
        passphrase = data[2]
    return current_location, next_location, passphrase


def saveProgress(next_location: int, passphrase: str) -> None:
    with open(f"{next_location}_{passphrase}.gkg", "r", encoding = "UTF-8") as file:
        new_progress = file.readline()
        content = file.read()     

        plain_content = rot13(content)
        plain_passphrase = rot13(passphrase)

    with open(f"{next_location}-{plain_passphrase}.txt", "w", encoding = "UTF-8") as file:
          file.write(plain_content)

    with open(player_progress, "a", encoding = "UTF-8") as file:
                file.write(f"{new_progress}")
           
              
def main():
        current_location, next_location, passphrase = progress()
        current_location = int(current_location)
        next_location = int(next_location)
        if next_location == 5:
            print("The end")
            return None
        plain_passphrase = rot13(passphrase)
        print("Travel starting.")
        print(f"Currently at {PLACES[current_location]}")
        print(f"Traveling to {PLACES[next_location]}...\n...Arriving to {PLACES[next_location]}.")
        print("Passing the guard at the entrance.")
        print(f"{plain_passphrase}")
        print("Looking for the message in the palace...\nAh, there it is! Seems cryptic.")
        saveProgress(next_location, passphrase)
        print("[Game] Progress autosaved!")
        print("""Deciphering Emperor's message...
Looks like I've got now the plain version copy of the Emperor's message.
Time to leave...""")
        print("Travel ending")
    
    
if __name__ == "__main__":
    main()