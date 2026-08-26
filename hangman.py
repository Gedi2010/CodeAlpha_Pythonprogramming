import random

def play_hangman():
    words = ["python", "alpha", "coding", "script", "hangman"]
    secret_word = random.choice(words)
    guessed_letters = set()
    incorrect_guesses = 0
    max_guesses = 6

    print("--- Welcome to Hangman! ---")
    while incorrect_guesses < max_guesses:
        display_word = [letter if letter in guessed_letters else '_' for letter in secret_word]
        print(f"\nWord: {' '.join(display_word)}")
        print(f"Remaining incorrect guesses: {max_guesses - incorrect_guesses}")
        
        if '_' not in display_word:
            print("\nCongratulations! You guessed the word correctly!")
            return

        guess = input("Guess a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.add(guess)
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(f"\nGame Over! The word was: {secret_word}")

if __name__ == "__main__":
    play_hangman()