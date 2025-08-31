#Write a program to check how many times a character is repeated in a word?

word = input("Enter a word: ")
char = input("Enter a character: ")

character_count = 0
for i in word:
    if char in i:
        character_count += 1

print(character_count)
