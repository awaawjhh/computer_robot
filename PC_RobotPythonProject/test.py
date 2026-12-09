from itertools import cycle

def xor_crypt(text, key):
    return "".join(chr(ord(c) ^ ord(k)) for c, k in zip(text, cycle(key)))

enc = xor_crypt("Привет, мир!", "key123")
dec = xor_crypt(enc, "key123")

print(dec)