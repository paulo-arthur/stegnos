import sys
from PIL import Image
import seed

#basicamente, determina se o útlimo bit da representação binária é 0 ou 1
def get_LSB(a):
    return a % 2

#pega a entrada e transforma em um array de hex
def get_bit_stream(src):
    stream = []
    for c in src:
        stream += list(f"{ord(c):08b}")
    return stream

def encrypt(input_path, output_path, mode="continuous"):
    print("[1] - Raw text;\n[2] - File;")
    secret_type = input("Choose the input type: ")

    if secret_type == "1":
        secret = input("Enter the secret: ")
    elif secret_type == "2":
        path = input("Enter the path: ")

        with open(path, "rb") as f:
            payload_in_bytes = f.read()
            secret = payload_in_bytes.decode("latin-1")

    img = Image.open(input_path).convert('RGB')
    WIDTH, HEIGHT = img.size
    pixels = img.load()
    
    payload = get_bit_stream(secret)

    # 48 bits para o tamanho total do payload em bits
    stream = list('{0:048b}'.format(len(payload))) + payload
    print(len(stream), WIDTH*HEIGHT)

    if len(stream) > WIDTH * HEIGHT:
        print("Error: The image is too small.")
        return
    
    if mode == "seed":
        SEED = int(input("Enter the seed (numeric only): "))
        coords = seed.get_random_numbers(len(stream), SEED, WIDTH * HEIGHT) #alice lins pereira affonso de amorim
        for i in range(len(stream)):
            temp = list(pixels[coords[i] % WIDTH, coords[i] // WIDTH])
            temp_px_channel = temp[coords[i] % 3]

            if get_LSB(temp_px_channel) != int(stream[i]):
                temp_px_channel = 1 if temp_px_channel == 0 else temp_px_channel - 1
                temp[coords[i] % 3] = temp_px_channel

            pixels[coords[i] % WIDTH, coords[i] // WIDTH] = tuple(temp)
            

    elif mode == "continuous":
        x, y, c = 0, 0, 0

        for b in stream:
            temp = list(pixels[x, y])
            px_channel = temp[c]
            
            # Aplica o bit no LSB
            if get_LSB(px_channel) != int(b):
                px_channel = 1 if px_channel == 0 else px_channel - 1
            
            temp[c] = px_channel
            pixels[x, y] = tuple(temp)
            
            c += 1
            if c > 2:
                c = 0
                x += 1
            if x == WIDTH:
                x = 0
                y += 1

    img.save(output_path)

def decrypt(input_path, mode="LSB"):
    img = Image.open(input_path).convert('RGB')
    WIDTH, HEIGHT = img.size
    pixels = img.load()
    x, y, c = 0, 0, 0

    secret = ""
    byte = ""

    if mode == "seed":
        SEED = int(input("Enter the seed (numeric only): "))
        coords = seed.get_random_numbers(48, SEED, WIDTH * HEIGHT)

        for i in range(48):
            byte += str(get_LSB(pixels[coords[i] % WIDTH, coords[i] // WIDTH][coords[i] % 3]))

        size_in_bits = int(byte, base=2)

        coords = seed.get_random_numbers(48 + size_in_bits, SEED, WIDTH * HEIGHT)
        byte = ""

        for i in range(48, size_in_bits + 48):
            n = pixels[coords[i] % WIDTH, coords[i] // WIDTH][coords[i] % 3]

            byte += str(get_LSB(n))
            if len(byte) == 8:
                secret += chr(int(byte, base=2))
                byte = ""


        print(f"[+] Secret: {secret}")

         

    elif mode == "continuous":
    # Extrai os 48 bits do Header
        header_bits = []
        for _ in range(48):
            header_bits.append(str(get_LSB(pixels[x, y][c])))
            c += 1
            if c > 2:
                c = 0
                x += 1
            if x == WIDTH:
                x = 0
                y += 1

        print(header_bits)
        size_in_bits = int("".join(header_bits), base=2)

        # 2. Extrai exatamente 'size_in_bits' do payload (ponteiros x, y, c continuam de onde pararam)
        secret = ""
        byte = ""
        
        for _ in range(size_in_bits):
            byte += str(get_LSB(pixels[x, y][c]))

            if len(byte) == 8:
                secret += chr(int(byte, 2))
                byte = ""

            c += 1
            if c > 2:
                c = 0
                x += 1
            if x == WIDTH:
                x = 0
                y += 1
        
        print(f"[+] Secret: {secret}")