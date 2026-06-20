# Hangman Game v2 — CodeAlpha Task 1
import random

# Tech & space themed word pool
WORDS = ["galaxy", "rocket", "satellite", "internet", "database", "network", "software", "robot"]

# Hangman drawn using box-drawing characters, builds left to right
HANGMAN_STAGES = [
    """
    ┌─────┐
    │
    │
    │
    │
   ─┴─
    """,
    """
    ┌─────┐
    │     😟
    │
    │
    │
   ─┴─
    """,
    """
    ┌─────┐
    │     😟
    │     ║
    │
    │
   ─┴─
    """,
    """
    ┌─────┐
    │     😟
    │    ╱║
    │
    │
   ─┴─
    """,
    """
    ┌─────┐
    │     😟
    │    ╱║╲
    │
    │
   ─┴─
    """,
    """
    ┌─────┐
    │     😟
    │    ╱║╲
    │    ╱
    │
   ─┴─
    """,
    """
    ┌─────┐
    │     😵
    │    ╱║╲
    │    ╱ ╲
    │
   ─┴─
    """
]


def display_board(wrong_guesses, guessed_letters, word):
    print(HANGMAN_STAGES[wrong_guesses])
    print(f"  Lives remaining : {6 - wrong_guesses}")
    print(f"  Letters tried   : {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}\n")

    display_word = " ".join(letter if letter in guessed_letters else "_" for letter in word)
    print(f"  Word: {display_word}\n")


def get_guess(guessed_letters):
    # Keep asking until the player enters one new, valid letter
    while True:
        guess = input("  Guess a letter: ").strip().lower()
        if len(guess) != 1:
            print("  Please enter exactly ONE letter.")
        elif not guess.isalpha():
            print("  Only alphabetic letters are allowed.")
        elif guess in guessed_letters:
            print(f"  You already tried '{guess}'. Pick another letter.")
        else:
            return guess


def check_win(word, guessed_letters):
    return all(letter in guessed_letters for letter in word)


# Main game loop — keeps asking for letters until win or 6 wrong guesses
def play_game():
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    print("\n" + "=" * 45)
    print("       HANGMAN — TECH EDITION")
    print("=" * 45)
    print(f"  Category hint: technology & space ({len(word)} letters)")
    print(f"  You have {max_wrong} incorrect guesses before it's over.\n")

    while wrong_guesses < max_wrong:
        display_board(wrong_guesses, guessed_letters, word)
        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"\n  Nice! '{guess}' is in the word.")
            if check_win(word, guessed_letters):
                display_board(wrong_guesses, guessed_letters, word)
                print("=" * 45)
                print(f"  YOU WON! The word was: '{word}'")
                print("=" * 45)
                return
        else:
            wrong_guesses += 1
            print(f"\n  Nope, no '{guess}' here. ({max_wrong - wrong_guesses} lives left)")

    display_board(wrong_guesses, guessed_letters, word)
    print("=" * 45)
    print(f"  GAME OVER! The word was: '{word}'")
    print("=" * 45)


def main():
    # Let the player start a new game until they choose to stop
    while True:
        play_game()
        print()
        again = input("  Play again? (yes / no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\n  Thanks for playing! Goodbye\n")
            break


if __name__ == "__main__":
    main()
