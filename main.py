def palindrome(word):
    cleaned = ""

    for char in word:
        if char.isalnum():
            cleaned += char.lower() 

    return cleaned == cleaned[::-1]

word = input("Enter a string: ")
result = palindrome(word)

if result:
    print("Palindrome")
else:
    print("Not a palindrome")


