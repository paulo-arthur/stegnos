import sys
from PIL import Image

def get_LSB(a):
    return a % 2

def get_bit_stream(src):
    stream = []
    for c in src:
        stream += list(f"{ord(c):08b}")
    return stream

def encrypt(input_path, output_path, mode="LSB"):
    secret = str(input("Enter the secret: "))
    img = Image.open(input_path).convert('RGB')
    
    if mode == "LSB":
        WIDTH, HEIGHT = img.size
        pixels = img.load()
        
        payload = get_bit_stream(secret)
        # 48 bits para o tamanho total do payload em bits
        stream = list('{0:048b}'.format(len(payload))) + payload

        if len(stream) > WIDTH * HEIGHT * 3:
            print("Erro: Imagem muito pequena!")
            return

        x, y, c = 0, 0, 0

        for b in stream:
            temp = list(pixels[x, y])
            px_color = temp[c]
            
            # Aplica o bit no LSB
            if get_LSB(px_color) != int(b):
                px_color = 1 if px_color == 0 else px_color - 1
            
            temp[c] = px_color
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

    # 1. Extrai os 48 bits do Header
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