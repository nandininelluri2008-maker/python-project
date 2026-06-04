# Memory Card Matching Game

cards = ["A", "A", "B", "B", "C", "C"]
matched = [False] * len(cards)

while False in matched:
    print("\nCards:")
    
    for i in range(len(cards)):
        if matched[i]:
            print(cards[i], end=" ")
        else:
            print("*", end=" ")

    print()

    first = int(input("Enter first card position (0-5): "))
    second = int(input("Enter second card position (0-5): "))

    print("Card 1:", cards[first])
    print("Card 2:", cards[second])

    if cards[first] == cards[second] and first != second:
        matched[first] = True
        matched[second] = True
        print("Match Found!")
    else:
        print("Not a Match!")

print("\nCongratulations! All pairs matched.")