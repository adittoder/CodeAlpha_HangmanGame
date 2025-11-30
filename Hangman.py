import random

# List of predefined words
word_list = ["apple", "tiger", "chair", "water", "money"]

# Randomly pick a word
secret_word = random.choice(word_list)

# Variables to track progress
guessed_letters = []
tries_left = 6

# Display format for the word (like _ _ _ _ _)
display_word = ["_"] * len(secret_word)

print("🎯 Welcome to Hangman!")
print("Guess the word!")

# Main game loop
while tries_left > 0:
    print("\nCurrent word: ", " ".join(display_word))
    print("Tries left:", tries_left)
    guess = input("Enter a letter: ").lower()

    # Check for valid single character
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Please enter a single letter.")
        continue

    # Prevent repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter! Try another.")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("Good job! Letter found.")
        # Reveal the letter in the display_word
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess
    else:
        print("Wrong guess!")
        tries_left -= 1

    # Check if the entire word has been guessed
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", secret_word)
        break

# If player runs out of tries
if tries_left == 0:
    print("\n💀 Game Over! The word was:", secret_word)
