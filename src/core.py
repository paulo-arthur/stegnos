import sys
from PIL import Image

def get_LSB(a):
    return a % 2

def get_bit_stream(src):
    stream  = []
    for c in src:
        stream += list(f"{ord(c):08b}")
    
    return stream

print("STEGNOS")
print("[E]ncrypt - [D]ecrypt - [Q]uit")
choice = input("> ").upper()

if choice == "E":
    secret = str(input("Enter the secret: "))
    img = Image.open(sys.argv[1]).convert('RGB')
    WIDTH, HEIGHT = img.size

    pixels = img.load()
    stream = get_bit_stream(secret)
    stream += (get_bit_stream("\x00"))
    
    x = 0
    y = 0
    c = 0

    for b in stream:
        temp = list(pixels[x, y])
        px_color = temp[c]
        if get_LSB(px_color) != int(b):
            if px_color == 0:
                px_color = 1
            else:
                px_color -= 1
        
        temp[c] = px_color
        pixels[x, y] = tuple(temp)
        
        c += 1
        if c > 2:
            x += 1
            c = 0
        if x == WIDTH:
            y += 1
            x = 0
    img.save(sys.argv[2])

elif choice == "D":
    img = Image.open(sys.argv[1]).convert('RGB')
    WIDTH, HEIGHT = img.size

    pixels = img.load()

    TOTAL = HEIGHT * WIDTH * 3
    secret = ""
    byte = ""
    
    counter = 0

    x = 0
    y = 0
    c = 0

    while counter < TOTAL:
        byte += str(get_LSB(pixels[x, y][c]))

        if len(byte) == 8:
            char = chr(int(byte, 2))

            if char == "\x00":
                break

            secret += char
            byte = ""

        counter += 1

        c += 1
        if c > 2:
            x += 1
            c = 0
        if x == WIDTH:
            y += 1
            x = 0
    
    print(secret)
        

elif choice == "Q":
    exit