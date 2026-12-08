from pathlib import Path
from math import floor, ceil
from math import sqrt

input = Path("8").read_text()
input = input.splitlines()

seed = input[0].split()[1]
pass_start = int(input[1].split()[2]) + 100000000000000
pass_length = int(input[2].split()[2])

i = 0
curr_phrase = seed

def inv(x):
    x = x-len(seed)+1
    return ceil((-3 + sqrt(9 + 4*(2*x-2)))/2)

def fetch_idx(i):
    if i < len(seed):
        return seed[i]
    inv_i = inv(i)
    offset = (len(seed) + int((inv_i+1)*(inv_i+2)/2) -1 - i)
    return fetch_idx(inv_i + offset)

final_res = ""

for i in range(pass_start - 1, pass_start + pass_length - 1):
    final_res += fetch_idx(i)

print(final_res)