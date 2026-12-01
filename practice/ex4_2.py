def remove_chars(word,n):
    word = list(word)
    del word[n]
    print("Modified word:", "".join(word))
    #return "".join(word)



remove_chars("pynative", 4)