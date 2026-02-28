# Write a program to create a dictionary of Hindi words with values as their English

words = {
    "madad": "Help",
    "namaste": "Hello",
    "padna": "Read"
}

word = input("Enter word for English meaning: ")

print(words.get(word, "Word not found"))


