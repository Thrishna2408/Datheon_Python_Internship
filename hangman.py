
import random

WORD_FILE = "google-10000-english-no-swears.txt"

HANGMAN_STAGES = [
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
    """
]


def load_words():
    try:
        with open(WORD_FILE, "r", encoding="utf-8") as file:
            words = [
                word.strip().lower()
                for word in file
                if word.strip().isalpha()
            ]

        if words:
            return words

    except FileNotFoundError:
        print("Word list not found. Using default words.")

    return ["python", "computer", "cloud", "programming", "developer"]


def play_game():
    words = load_words()
    secret_word = random.choice(words)

    guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("\n===== HANGMAN WORD GUESSING GAME =====")

    while wrong_guesses < max_attempts:
        print(HANGMAN_STAGES[wrong_guesses])

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Wrong attempts:", wrong_guesses, "/", max_attempts)

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You guessed the word:", secret_word)
            print("You won!")
            return

        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print(HANGMAN_STAGES[wrong_guesses])
    print("\nGame over! The word was:", secret_word)


if __name__ == "__main__":
    play_game()
