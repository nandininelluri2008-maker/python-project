import time

# Sentence to type
sentence = "Python is a powerful programming language"

print("Type the following sentence:")
print(sentence)

input("\nPress Enter to start...")

# Start timer
start_time = time.time()

# User input
typed_text = input("\nEnter the sentence: ")

# End timer
end_time = time.time()

# Calculate time taken
time_taken = end_time - start_time

# Calculate accuracy
correct_chars = 0

for i in range(min(len(sentence), len(typed_text))):
    if sentence[i] == typed_text[i]:
        correct_chars += 1

accuracy = (correct_chars / len(sentence)) * 100

# Calculate words per minute (WPM)
words = len(typed_text.split())
wpm = (words / time_taken) * 60

print("\n----- Result -----")
print("Time Taken:", round(time_taken, 2), "seconds")
print("Typing Speed:", round(wpm, 2), "WPM")
print("Accuracy:", round(accuracy, 2), "%")