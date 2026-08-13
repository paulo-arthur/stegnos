A = 2350763
B = 98101251535

def new_recursion (x, limit):
    return (A * x + B) % limit

def get_random_numbers(n, seed, limit=100):
    for i in range(seed % 30):
        x = new_recursion(seed, limit)

    arr = []
    i = 0
    err = 0
    while (i < n and err < n):

        if x not in arr:
            arr.append(x)
            i += 1
            err = 0
        else:
            err += 1
        x = new_recursion(x, limit)

    return arr