from pathlib import Path
# with open(Path(__file__).parent / "inputs" / "day3.txt") as file:
#     li = []
#     for line in file:
#         char = line.split()
#         output = []
#         for i in char:
#             output.extend(i)
#         li.append(output)
#     print(len(li[0]))
#     print(len(li))

# total = 0
# for r in range(141):
#     for c in range(141):
#         if li[r][c] == '#':
#             for i in range(1, 141 - r):
#                 if (r+i) < 141 and (c+i) < 141: 
#                     if li[r+i][c] == '#' and li[r][c+i] == '#' and li[r+i][c+i] == '#':
#                         total += 1
# print(total)

with open(Path(__file__).parent / "inputs" / "day3.txt") as file:
    li = []
    for line in file:
        char = line.split()
        output = []
        for i in char:
            output.extend(i)
        li.append(output)
    print(len(li[0]))
    print(len(li))

total = 0
for r in range(141):
    for c in range(141):
        if li[r][c] == '#':
            for dr in range(141):
                for dc in range(1, 141):
                    if (r+dr) < 141 and (c+dc) < 141:
                        if li[r+dr][c+dc] == '#':
                            if 0<= (r+dr+dc) < 141 and 0 <= (c+dc-dr) < 141 and 0<= (r+dr) < 141 and 0<=c-dr<141:
                                if li[r+dr+dc][c+dc-dr] =='#' and li[r+dc][c-dr] =='#':
                                    total+=1
                # if (r+i) < 141 and (c+i) < 141:
                #     if li[r+i][c] == '#' and li[r][c+i] == '#' and li[r+i][c+i] == '#':
                #         total += 1
print(total)

