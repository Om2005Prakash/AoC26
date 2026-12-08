from pathlib import Path

inputs = Path("4").read_text()
inputs = inputs.splitlines()

def equals(content,pattern):
    flag = 0
    for i in range(len(content)):
        # if len(content) > len(pattern):
        #     print(content + " " + pattern)
        if content[i] == "?" and pattern[i] == "?":
            pass
        elif content[i] != "?" and pattern[i] == "?":
            pattern = pattern[:i] + content[i] + pattern[i+1:]
        elif content == "?" and pattern[i] != "?":
            pass
        elif content[i] != "?" and pattern[i] != "?":
            if content[i] != pattern[i]:
                flag = 1
                break
    return (flag, pattern)

def match(string,length):
    for i in range(length):
        flag = 0
        pad_string = "?"*i + string
        pattern = pad_string[:length]
        for j in range(0,len(pad_string),length):
            (flag, pattern) = equals(pad_string[j:j+length], pattern)
            if flag == 1: break

        if flag == 0: return (True, pattern)
    return (False, "xx")

cost = []
for input in inputs:
    unique = set(input)
    if "?" in unique:
        unique = len(unique) - 1
    else:
        unique = len(unique)
    in_len = len(input)
    for j in range(unique, in_len+1):
        (flag, inst) = match(input,j)
        if flag:
            cost.append(j)
            break

# print(cost)
print(sum(cost))