import random

# List of words
words = ["python", "computer", "student", "college", "program"]

# Select a random word
word = random.choice(words)

# Scramble the word
letters = list(word)
random.shuffle(letters)
scrambled = "".join(letters)

print("Unscramble the word:")
print(scrambled)

# User guess
guess = input("Enter your answer: ")

# Check answer
if guess.lower() == word:
    print("Correct! You guessed the word.")
else:
    print("Wrong!")
    print("The correct word is:", word)