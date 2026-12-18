from pathlib import Path
# with open(Path(__file__).parent / "inputs" / "day4.txt") as file:
#     lines = [char for char in file.read().split()]
#     print(lines)

with open(Path(__file__).parent / "inputs" / "day4.txt", 'r') as file:
    input = []
    for line in file:
        barcode = line.strip()
        input+=(barcode)

total = 0
for p in range(1,len(input)+1):
    pattern = ['?'] * p
    for i in range(p):
        if input[i] != "?":
            pattern[i] = input[i]
    work = True
    for i in range(len(input)):
        num = i % p 
        if input[i] != '?' and pattern[num] != input[i]:
            if pattern[num] == '?':
                pattern[num] = input[i]
            else:
                work = False
    if work:
        total += p
        print(p)
        break
print(total)   



        

