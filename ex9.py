sentence=input("Enter a sentence: ")
#constants="aeiouAEIOU"
constants="aeiou"

count=0
for i in sentence.lower:
    if i in constants:
        sentence=sentence.replace(i,"")
        count+=1

print("no of vowels ",count)
print("sentence w no vowels\n", sentence)