import random

animals = ["lion", "tiger", "elephant", "monkey", "zebra"]

score = 0

for i in range(5):
    animal = random.choice(animals)

    print("\nGuess the Animal")
    print("Hint:", animal[0].upper(), "_" * (len(animal) - 1))

    answer = input("Enter animal name: ").lower()

    if answer == animal:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print("Answer:", animal)

print("\nGame Over")
print("Your Score:", score)