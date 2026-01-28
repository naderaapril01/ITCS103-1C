word = input("Enter a word: ")
number = []
for j in range(1, 7):
    num = int(input(f"Enter number {j}: "))
    number.append(num)
print(number)

word_length = len(word)
print(f"The length of the number is", word_length)

average = sum(number) / len(number)
print(f"The average of the number is", average)

if word_length < average:
    print(f"The length of the word '{word}' is less than the average.")
elif word_length > average:
    print(f"The length of the word '{word}' is greater than the average.")
else:
    print(f"The length of the word '{word}' is equal than the average.")