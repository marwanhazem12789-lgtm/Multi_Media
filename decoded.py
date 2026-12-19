Word = input("Enter The Encoded Word: ")

Decoded = ""
i = 0

while i < len(Word):
    count = ""

    while i < len(Word) and Word[i].isdigit():
        count += Word[i]
        i += 1

    Decoded += Word[i] * int(count)
    i += 1

print(Decoded)