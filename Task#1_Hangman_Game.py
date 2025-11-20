import random

words = ["python", "hangman", "program", "computer", "keyboard"]
word = random.choice(words)
guessed = ["_"] * len(word)
incorrect_guesses = 0
max_incorrect = 6
guessed_letters = []

print("Welcome to Hangman!")
print(" ".join(guessed))

while incorrect_guesses < max_incorrect and "_" in guessed:
    guess = input("Guess a letter: ").lower()
    
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
        
    guessed_letters.append(guess)
    
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print("Correct!")
    else:
        incorrect_guesses += 1
        print(f"Wrong! You have {max_incorrect - incorrect_guesses} guesses left.")
    
    print(" ".join(guessed))

if "_" not in guessed:
    print("Congratulations! You won!")
else:
    print(f"Game over! The word was: {word}")