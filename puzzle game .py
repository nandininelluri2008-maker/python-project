import random

# Create puzzle
puzzle = [1, 2, 3, 4, 5]
random.shuffle(puzzle)

while puzzle != [1, 2, 3, 4, 5]:
    print("\nCurrent Puzzle:")
    print(puzzle)

    pos1 = int(input("Enter first position (0-4): "))
    pos2 = int(input("Enter second position (0-4): "))

    # Swap blocks
    puzzle[pos1], puzzle[pos2] = puzzle[pos2], puzzle[pos1]

print("\nCongratulations!")
print("Puzzle Solved:", puzzle)