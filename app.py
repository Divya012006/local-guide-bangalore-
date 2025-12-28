print("Bangalore Slang Translator")

slang = {
    "scene illa": "No problem",
    "boss": "Friendly way to address someone",
    "swalpa adjust maadi": "Please manage a little"
}

word = input("Enter slang: ").lower()

if word in slang:
    print("Meaning:", slang[word])
else:
    print("Slang not found")
