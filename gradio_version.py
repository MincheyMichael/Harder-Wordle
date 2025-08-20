import gradio as gr
import random

# Setup word list and key
words = ["abroad", "coming", "animal", "depend", "desert"]
key = random.choice(words)
max_guesses = 5
word_length = len(key)

# Track game state
guess_history = []
guesses_left = max_guesses
game_over = False


# ANSI-free colored output for Gradio
def get_colored_feedback(guess, key):
    result = []
    for i in range(len(guess)):
        if guess[i] == key[i]:
            result.append(f"🟩 {guess[i].upper()}")
        elif guess[i] in key:
            result.append(f"🟨 {guess[i].upper()}")
        else:
            result.append(f"⬜ {guess[i].upper()}")
    return " ".join(result)


# Game function for Gradio
def play_wordle(guess):
    global guesses_left, game_over, guess_history, key

    if game_over:
        return "🔁 Game over. Refresh to play again.", "\n".join(guess_history)

    guess = guess.lower()

    if len(guess) != word_length:
        return f"❌ Please enter a {word_length}-letter word.", "\n".join(guess_history)

    guesses_left -= 1
    feedback = get_colored_feedback(guess, key)
    guess_history.append(feedback)

    if guess == key:
        game_over = True
        return f"🎉 Correct! The word was: {key.upper()}", "\n".join(guess_history)

    if guesses_left == 0:
        game_over = True
        return f"❌ Out of guesses! The word was: {key.upper()}", "\n".join(guess_history)

    return f"✅ {guesses_left} guesses left.", "\n".join(guess_history)


# Gradio interface
iface = gr.Interface(
    fn=play_wordle,
    inputs=gr.Textbox(lines=1, placeholder="Enter a 6-letter word..."),
    outputs=[
        gr.Textbox(label="Game Message"),
        gr.Textbox(label="Guess History"),
    ],
    title="Wordle with Turtle",
    description="Guess the 6-letter word!",
)

iface.launch()
