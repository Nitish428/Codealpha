import random

def hangman():
    words = ["apple", "mango", "chair", "python", "water"]
    word = random.choice(words)
    guessed = ["_"] * len(word)
    attempts = 6
    used_letters = []

    print("🎮 Welcome to Hangman!")

    while attempts > 0:
        print("\nWord:", " ".join(guessed))
        print("Attempts left:", attempts)
        print("Used letters:", used_letters)

        ch = input("Enter a letter: ").lower()

        if ch in used_letters:
            print("You already used this letter!")
            continue

        used_letters.append(ch)

        if ch in word:
            for i, letter in enumerate(word):
                if letter == ch:
                    guessed[i] = ch
            print("Correct!")
        else:
            attempts -= 1
            print("Wrong!")

        if "_" not in guessed:
            print("\n🎉 You win! The word was:", word)
            return

    print("\n❌ You lost! The word was:", word)

hangman()
