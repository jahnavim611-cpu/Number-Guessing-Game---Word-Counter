import random
import string
from collections import Counter


def play_guessing_game():
    """Play a number guessing game and keep the best score."""
    best_score = None

    while True:
        secret_number = random.randint(1, 100)
        max_attempts = 7
        attempts_used = 0
        score = 100

        print("\n--- Number Guessing Game ---")
        print("I have selected a number between 1 and 100.")
        print(f"You have {max_attempts} attempts.")

        while attempts_used < max_attempts:
            user_input = input("Enter your guess: ").strip()

            try:
                guess = int(user_input)
            except ValueError:
                print("Please enter a whole number.")
                continue

            if not 1 <= guess <= 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts_used += 1

            if guess == secret_number:
                print("Correct! You guessed the number.")
                break
            elif guess < secret_number:
                print("Too low. Try again.")
            else:
                print("Too high. Try again.")

            score = max(0, score - 10)
            print(f"Attempts left: {max_attempts - attempts_used}")

        if attempts_used == max_attempts and guess != secret_number:
            print(f"Game over! The number was {secret_number}.")
            score = 0

        if guess == secret_number:
            print(f"Your score: {score}")
            if best_score is None or score > best_score:
                best_score = score
                print("New best score!")

        print(f"Best score: {best_score if best_score is not None else 0}")

        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again != "y":
            break


def count_words(path="sample.txt"):
    """Read a text file and display its most common words."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return
    except OSError as error:
        print(f"Could not read the file: {error}")
        return

    cleaned_text = text.translate(str.maketrans("", "", string.punctuation))
    words = cleaned_text.split()
    word_counts = Counter(words)

    print("\n--- Word Counter Results ---")
    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(word_counts)}")

    if not word_counts:
        print("The file is empty or contains no words.")
        return

    print("\nTop 10 most common words:")
    print(f"{'Word':<18}{'Count':>6}")
    print("-" * 24)

    for word, count in word_counts.most_common(10):
        print(f"{word:<18}{count:>6}")


def main():
    """Show the main menu and run the selected feature."""
    while True:
        print("\n========== PROJECT 2 ==========")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            play_guessing_game()
        elif choice == "2":
            count_words()
        elif choice == "3":
            print("Thank you for using Project 2!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
