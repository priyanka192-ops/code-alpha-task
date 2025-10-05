import random

def hangman():
    words = ["python", "developer", "hangman", "programming", "code"]
    word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("Welcome to Hangman Game!")
    print("_ " * len(word))

    while attempts > 0:
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess!")
        else:
            attempts -= 1
            print(f"Wrong guess! Attempts left: {attempts}")

        # Display current progress
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word.strip())

        # Check if player has won
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word correctly.")
            break
    else:
        print(f"\n😢 Game over! The word was '{word}'.")

if __name__ == "__main__":
    hangman()
