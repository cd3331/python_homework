# Task 4: hangman as a closure
def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        if letter not in guesses:
            guesses.append(letter)
        display = ""
        for char in secret_word:
            if char in guesses:
                display += char
            else:
                display += "_"
        print(display)
        return "_" not in display

    return hangman_closure


# Mainline: play a game
if __name__ == "__main__":
    secret = input("Enter the secret word: ")
    play = make_hangman(secret)
    won = False
    while not won:
        letter = input("Guess a letter: ")
        won = play(letter)
    print(f"You got it! The word was {secret}.")