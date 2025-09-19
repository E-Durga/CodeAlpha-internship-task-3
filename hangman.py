import random

word_list = ["apple", "beautiful", "potato"]
lives = 6

chosen_word = random.choice(word_list)
print(f"(Debug) The word is: {chosen_word}")  # Remove this in production

display = []
for _ in chosen_word:
    display.append('_')

print(display)

game_over = False

while not game_over:
    guessed_letter = input("Guess a letter: ").lower()

    # Update display if guess is correct
    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter == guessed_letter:
            display[position] = guessed_letter

    print(display)

    # Check if guessed letter is not in word
    if guessed_letter not in chosen_word:
        lives -= 1
        print(f"Wrong guess. You have {lives} lives left.")
        if lives == 0:
            game_over = True
            print("You lose!! The word was:", chosen_word)

    # Check if word is completely guessed
    if '_' not in display:
        game_over = True
        print("Congratulations! You guessed the word:", chosen_word)
