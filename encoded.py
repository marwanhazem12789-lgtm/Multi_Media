import cv2

def encoded(Word):
    i = 0
    encoded_data = []

    while i < len(Word):
        count = 1

        while i + 1 < len(Word) and Word[i] == Word[i + 1]:
            count += 1
            i += 1

        encoded_data.append((count, Word[i]))
        i += 1

    return encoded_data


image = cv2.imread("image.png", cv2.IMREAD_GRAYSCALE)


data = image.flatten()

print("Original :", len(data))

encodeddata = encoded(data)

print("RLE Encoded Data :", len(encodeddata))


