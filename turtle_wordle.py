import random

# Game setup
words = ["abroad", "coming", "animal", "depend", "desert"]
key = random.choice(words)
hidden_word = ["_"] * len(key)
guesses_left = 5
run_game = True


# Functions
def display_hidden_word():
    print(" ".join(hidden_word))


def get_user_guess():
    while True:
        guess = input(f"\nGuesses left: {guesses_left}\nEnter a 6-letter word: ").lower()
        if len(guess) != len(key):
            print("Please enter a 6-letter word.")
        else:
            return guess


def check_guess(guess):
    global hidden_word
    for i in range(len(key)):
        if guess[i] == key[i]:
            hidden_word[i] = key[i]


def wordle_turtle():
    global guesses_left, run_game

    print("Welcome to Wordle Turtle!\n")
    print("Guess the 6-letter word.\n")
    display_hidden_word()

    while run_game and guesses_left > 0:
        guess = get_user_guess()
        if guess == key:
            print(f"\n🎉 Congrats! You guessed the word: {key}")
            run_game = False
            break

        check_guess(guess)
        guesses_left -= 1
        display_hidden_word()

        if "".join(hidden_word) == key:
            print(f"\n🎉 Nice! You revealed the whole word: {key}")
            run_game = False
            break

    if guesses_left == 0 and "".join(hidden_word) != key:
        print(f"\n❌ Out of guesses! The word was: {key}")


# Run the game
wordle_turtle()
