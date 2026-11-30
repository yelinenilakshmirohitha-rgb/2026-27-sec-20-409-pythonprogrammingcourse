# Open the text file
file = open("sample.txt", "r")

# Read the contents
text = file.read()

# Count lines, words and characters
lines = text.splitlines()
words = text.split()
characters = len(text)

# Display the results
print("Number of lines:", len(lines))
print("Number of words:", len(words))
print("Number of characters:", characters)

# Close the file
file.close()