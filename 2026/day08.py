import time
start = 0
length = 0
seed = ""

with open("day08_input.txt") as f:
    for row in f:
        content = row.split()
        

        #print(content)
        if not content:
            # an empty line at the end of the input broke it lol
            continue

        name = content[0]

        if content[1] == "start:":
            start = int(content[2])
        elif content[1] == "length:":
            length = int(content[2])
        else:
            seed = content[1]
print(f"seed: {seed}, start: {start}, length: {length}")

def extend_seed(explicit_start: int) -> str:
    seed_extended = seed

    shift = 0

    while len(seed_extended) < (explicit_start + length):
        #print(seed_extended)
        if shift == 0:
            seed_extended += (seed_extended[shift: shift + shift + 1])
        else:
            seed_extended += (seed_extended[shift:shift+ shift +1])[::-1]
        shift += 1
        #print(f"Seedlength: {len(seed_extended)}")

            
    return seed_extended

def extract_pw(seed_extended: str, explicit_start: int) -> str:

    return seed_extended[explicit_start -1:explicit_start + length -1]


print(f"Day08 Part1: {extract_pw(extend_seed(start), start)}")
# print(f"Day08 Part2: {extract_pw(truly_extend_seed(new_start), start)}")
# print(f"???: {start} + large number: {start + 100000000000000}")
