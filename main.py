import random

LEXICON_FILE = "Lexicon.txt"
INITIAL_GUESSES = 8

def play_game(secret_word):
    guesses_left = INITIAL_GUESSES
    guessed_letters = set()
    current_display = '-' * len(secret_word)

    while True:
        print(f"The word now looks like this: {current_display}")
        print(f"You have {guesses_left} guesses left")

        guess = input("Type a single letter here, then press enter: ").upper()

        if len(guess) != 1:
            print("Guess should only be a single character.")
            continue

        if guess in secret_word:
            print("That guess is correct.")
            guessed_letters.add(guess)
            current_display = ''.join(
                ch if ch in guessed_letters else '-'
                for ch in secret_word
            )
        else:
            print(f"There are no {guess}'s in the word")
            guesses_left -= 1

        if current_display == secret_word:
            print(f"Congratulations, the word is: {secret_word}")
            break

        if guesses_left == 0:
            print(f"Sorry, you lost. The secret word was: {secret_word}")
            break

def get_word():
    try:
        with open(LEXICON_FILE, 'r') as f:
            words = [line.strip() for line in f if line.strip()]
        return random.choice(words)
    except FileNotFoundError:
        print(f"Warning: '{LEXICON_FILE}' not found. Using built-in word list.")
        return random.choice(['HAPPY', 'PYTHON', 'COMPUTER'])

def main():
    secret_word = get_word()
    play_game(secret_word)

if __name__ == "__main__":
    main()