Word = input("Enter The Word: ")
i = 0
while i < len(Word):
    count = 1

    while i + 1 < len(Word) and Word[i] == Word[i + 1]:
        count += 1
        i += 1

    print(f"{count}{Word[i]}")
    i += 1 
