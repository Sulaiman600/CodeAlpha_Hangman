"""
CodeAlpha Python Internship - Task 1: Hangman Game
----------------------------------------------------
A simple text-based Hangman game.

Rules:
- The computer picks a random word from a predefined list.
- The player guesses one letter at a time.
- The player has 6 incorrect guesses allowed.
- The game shows progress (correctly guessed letters + blanks).
"""

import random

# ----- Word list -----
WORDS = ["python", "hangman", "programming", "developer", "internship"]

MAX_WRONG_GUESSES = 6


def choose_word(word_list):
    """Randomly select a word from the list."""
    return random.choice(word_list).lower()


def display_progress(word, guessed_letters):
    """Return the word with guessed letters shown and others as underscores."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def get_guess(guessed_letters):
    """Prompt the user for a single valid letter that hasn't been guessed yet."""
    while True:
        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        return guess


def play_hangman():
    word = choose_word(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("=" * 50)
    print("Welcome to Hangman!")
    print(f"The word has {len(word)} letters.")
    print(f"You have {MAX_WRONG_GUESSES} incorrect guesses allowed.")
    print("=" * 50)

    while wrong_guesses < MAX_WRONG_GUESSES:
        print(f"\nWord: {display_progress(word, guessed_letters)}")
        print(f"Wrong guesses: {wrong_guesses}/{MAX_WRONG_GUESSES}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")

        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print(f"\nCongratulations! You guessed the word: '{word}'")
            print(f"You won with {wrong_guesses} wrong guess(es).")
            return

    # If loop exits, player lost
    print(f"\nGame over! You've used all {MAX_WRONG_GUESSES} incorrect guesses.")
    print(f"The word was: '{word}'")


def main():
    play_again = "y"
    while play_again == "y":
        play_hangman()
        play_again = input("\nPlay again? (y/n): ").strip().lower()

    print("Thanks for playing Hangman! Goodbye.")


if __name__ == "__main__":
    main()