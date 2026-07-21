A = 2350763
B = 98101251535

def new_recursion (x, limit):
    return (A * x + B) % limit

def get_random_numbers(n, seed, limit=100):
    for i in range(seed % 30):
        x = new_recursion(seed, limit)

    arr = []
    for i in range(n):
        arr.append(x)
        x = new_recursion(x, limit)

    return arr

seed = int(input("Seed: "))
n = int(input("n: "))
limit = int(input("limit: "))

print(get_random_numbers(n, seed, limit))