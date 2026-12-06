
import random

# ASCII Hangman stages
HANGMAN_PICS = [
    """
     +---+
         |
         |
         |
        ===""",
    """
     +---+
     O   |
         |
         |
        ===""",
    """
     +---+
     O   |
     |   |
         |
        ===""",
    """
     +---+
     O   |
    /|   |
         |
        ===""",
    """
     +---+
     O   |
    /|\\  |
         |
        ===""",
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===""",
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ==="""
]

def display_word(secret_word, guessed_letters):
    result = ""

    for letter in secret_word:
        if letter in guessed_letters:
            result += letter + " "
        else:
            result += "_ "

    return result

def play_hangman():
    words = [
        "PYTHON",
        "COMPUTER",
        "PROGRAM",
        "COLLEGE",
        "STUDENT",
        "DEVELOPER"
    ]

    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n================================")
    print("       HANGMAN WORD GAME")
    print("================================")
    print("Guess the hidden word!")
    print("You have 6 attempts.")

    while wrong_guesses < max_attempts:

        print(HANGMAN_PICS[wrong_guesses])

        print("\nWord:", display_word(secret_word, guessed_letters))
        print("Guessed letters:", sorted(guessed_letters))
        print("Remaining attempts:", max_attempts - wrong_guesses)

        guess = input("\nEnter a letter: ").strip().upper()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        # Check duplicate guesses
        if guess in guessed_letters:
            print("You already guessed that letter. No penalty!")
            continue

        guessed_letters.add(guess)

        # Check correct or incorrect guess
        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

        # Check victory
        if all(letter in guessed_letters for letter in secret_word):
            print("\nWord:", secret_word)
            print("Congratulations! You WIN!")
            return

    # Game over
    print(HANGMAN_PICS[6])
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)

if __name__ == "__main__":
    play_hangman()