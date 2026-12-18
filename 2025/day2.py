from pathlib import Path
with open(Path(__file__).parent / "inputs" / "day2.txt") as file:
    li = file.read().split(',')
new_li = [i.split('-') for i in li]
print(new_li)
sum = 0
# index = 0
for i in new_li:
    for j in range(int(i[0]), int(i[1])+1):
        s = str(j)
        length = len(s)
        for d in range(1,length // 2 +1):
            if length % d == 0:
                if s[:d] * (length//d) == s:
                    sum += j
                    break
print(sum)
                


#         index = int(len(j)//2)
#         if j[:index] == j[index:]:
#             sum += int(j)
# print(sum)