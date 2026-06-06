import random

word_list = ["apple", "table", "house", "python", "chair"]

secret_word = random.choice(word_list)

letters_guessed = ""

chance = 6

print("Welcome to Hangman Game")

while chance > 0:

    hidden_word = ""

    for ch in secret_word:

        if ch in letters_guessed:
            hidden_word += ch

        else:
            hidden_word += "_"

    print(hidden_word)

    if hidden_word == secret_word:
        print("Congratulations! You won.")
        break

    letter = input("Enter a letter : ")

    if letter in secret_word:

        letters_guessed = letters_guessed + letter

        print("Correct Guess")

    else:

        chance = chance - 1

        print("Wrong Guess")
        print("Remaining Chances =", chance)

if chance == 0:
    print("Game Over")
    print("Correct word was :", secret_word)