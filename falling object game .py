import random
import time

basket = 5      # Basket position
score = 0

for round in range(5):
    object_pos = random.randint(1, 10)

    print("\nObject is falling...")
    print("Object Position:", object_pos)

    basket = int(input("Enter basket position (1-10): "))

    time.sleep(1)

    if basket == object_pos:
        print("Caught!")
        score += 1
    else:
        print("Missed!")

print("\nGame Over")
print("Score:", score)