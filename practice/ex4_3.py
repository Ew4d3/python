def remove_chars(word, n):
    print('Original string:', word)
    new_word = word[n:] # everything from index n to the end
    return new_word

print("Removing characters from a string")
print(remove_chars("pynative", 4))
print(remove_chars("pynative", 2))
print(remove_chars("baaasaa", -4))