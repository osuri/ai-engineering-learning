import random
import string

def generate_passowrd(length):
    charcters = string.ascii_letters + string.digits
    password = ''.join(random.choice(charcters) for _ in range(length))
    return password

print(generate_passowrd(10))
    