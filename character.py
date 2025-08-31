word = str(input("Enter a word: "))
ract = str(input("Enter a character: "))
i = 0
count = 0
while i < len(word):
    if word [i] == ract:
        count = count + 1
    i = i + 1
print("The total number of times:",ract,"has occured",count)