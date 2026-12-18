from pathlib import Path
with open(Path(__file__).parent / "inputs" / "day5.txt") as file:
    string1, string2 = file.read().split("\n\n")


li = []
for i in string1.split():
    index = i.find('-')
    li.append((int(i[:index]), int(i[index+1:])))
li.sort()
print(li)
count=0
end = -1
for j,k in li:
     if j > end:
        count += (k-j+1)
        end = k
     elif k > end:
        count += (k-end)
        end = k
print(count)

        