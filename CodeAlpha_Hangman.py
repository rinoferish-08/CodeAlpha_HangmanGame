import random

words = ["python", "coding", "intern", "script", "github"]
secret = random.choice(words)
guessed = []
attempts = 6

print("--- Hangman Game ---")

while attempts > 0:
    display = " ".join([letter if letter in guessed else "_" for letter in secret])
    print(f"\nWord: {display} | Attempts left: {attempts}")

    if "_" not in display:
        print("Congratulations! You guessed the word!")
        break

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single valid letter.")
        continue

    if guess in guessed:
        print("You already guessed that letter.")
        continue

    guessed.append(guess)

    if guess not in secret:
        attempts -= 1
        print("Wrong guess!")

if attempts == 0:
    print(f"\nGame Over! The word was: {secret}")
