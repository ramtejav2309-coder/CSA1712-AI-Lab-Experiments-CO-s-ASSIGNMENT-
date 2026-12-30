sentence = input("Enter a sentence: ")
words = sentence.lower().split()
words.sort()

print("Sorted words in alphabetical order:")
for word in words:
    print(word)
