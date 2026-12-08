from pathlib import Path
from math import gcd

input = Path("4").read_text()
input = input.splitlines()

input = "".join(input)

chr_to_prime = {
    "r": 20011,
    "b": 20021,
    "y": 20023,
    "o": 20029,
    "g": 20047,
    "v": 20051,
    "?": 0
}

prime_to_char = {
    20011: "r",
    20021: "b",
    20023: "y",
    20029: "o",
    20047: "g",
    20051: "v",
}

str_to_prime = [chr_to_prime[i] for i in input]

def accumulate(content, pattern):
    for i in range(len(content)):
        pattern[i] += content[i]
    return pattern

def decode_pattern(pattern):
    decoded = ""
    for i in pattern:
        flag = 0
        for j in prime_to_char:
            if i%j == 0:
                decoded += prime_to_char[j]
                flag = 1
                break
        if flag == 0:
            return (False, decoded)
    return (True, decoded)

# print(decode_pattern([20011, 20021, 20011]))

for i in range(1, len(input)+1):
    pattern = [0 for _ in range(i)]
    for j in range(0,len(input),i):
        pattern = accumulate(str_to_prime[j:j+i], pattern)
    (flag, decoded) = decode_pattern(pattern)
    if flag == True: break

print((flag, decoded, len(decoded)))