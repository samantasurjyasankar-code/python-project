import random

# Hangman drawing stages
HANGMAN_PICS = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """,
]


# English words
WORDS = [
    "apple",
    "python",
    "computer",
    "banana",
    "program",
    "school",
    "student",
    "keyboard",
]


def display_game(secret_word, guessed_letters, lives):

    print("\n" + "=" * 35)
    print("       WELCOME TO HANGMAN")
    print("=" * 35)

    wrong_guesses = 6 - lives

    print(HANGMAN_PICS[wrong_guesses])

    print("Lives remaining:", lives)

    print(
        "Guessed letters:",
        ", ".join(sorted(guessed_letters)) if guessed_letters else "None",
    )

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)


def play_game():

    secret_word = random.choice(WORDS)

    guessed_letters = set()

    lives = 6

    while lives > 0:

        display_game(secret_word, guessed_letters, lives)

        guess = input("\nGuess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Enter only one English letter.")
            continue

        # Duplicate guess checking
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.add(guess)

        # Correct guess
        if guess in secret_word:
            print("Correct guess!")

        # Wrong guess
        else:
            print("Wrong guess!")
            lives -= 1

        # Win checking
        if all(letter in guessed_letters for letter in secret_word):

            display_game(secret_word, guessed_letters, lives)

            print("\n" + "=" * 35)
            print("          YOU WIN!")
            print("=" * 35)

            return

    # Lose screen
    display_game(secret_word, guessed_letters, lives)

    print("\n" + "=" * 35)
    print("          GAME OVER!")
    print("          YOU LOSE!")
    print("=" * 35)

    print("Correct word was:", secret_word)


def main():

    while True:

        play_game()

        print("\n" + "=" * 35)

        play_again = input(
            "Do you want to play again? (yes/no): "
        ).lower().strip()

        if play_again not in ("yes", "no"):
            print("Please enter yes or no.")
            continue

        if play_again == "no":
            print("\nThank you for playing Hangman!")
            break


if __name__ == "__main__":
    main()
