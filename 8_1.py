from pathlib import Path

input = Path("8").read_text()
input = input.splitlines()

seed = input[0].split()[1]
pass_start = int(input[1].split()[2])
pass_length = int(input[2].split()[2])

i = 0
curr_phrase = seed

while len(curr_phrase) < pass_start -1 + pass_length:
    curr_phrase += curr_phrase[i:2*i+1][::-1]
    i+=1
    print(curr_phrase)

print(curr_phrase[pass_start-1:pass_start-1+pass_length])

print((seed, pass_start, pass_length))
