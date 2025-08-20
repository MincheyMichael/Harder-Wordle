import random
import gradio as gr

# Setup game
words = ["abroad", "coming", "animal", "depend", "desert"]
key = random.choice(words)
max_guesses = 5
word_length = len(key)
guess_history = []


# Color-coded terminal feedback
def color_coded_feedback(guess, key):
    result = ""
    for i in range(len(guess)):
        if guess[i] == key[i]:
            result += f"\033[92m{guess[i].upper()}\033[0m "
        elif guess[i] in key:
            result += f"\033[93m{guess[i].upper()}\033[0m "
        else:
            result += f"\033[90m{guess[i].upper()}\033[0m "
    return result


def display_previous_guess():
    global guess_history
    print("\nPrevious guesses:")
    for line in guess_history:
        print(line)
    print()


# Main game loop
def wordle_game():
    print("Welcome to Turtle Wordle!\nGuess the 6-letter word.\n")

    for guess_num in range(0, max_guesses):
        display_previous_guess()
        while True:
            guess = input(f"({guess_num}/{max_guesses}) Enter a 6-letter word: ").lower()
            if len(guess) != word_length:
                print("❌ Must be a 6-letter word.")
            else:
                break

        feedback = color_coded_feedback(guess, key)
        guess_history.append(feedback)

        print("Your guess: ", color_coded_feedback(guess, key))

        if guess == key:
            print(f"\n🎉 You guessed it! The word was: {key}")
            return

    print(f"\n❌ Out of guesses! The word was: {key}")

# Run game
wordle_game()