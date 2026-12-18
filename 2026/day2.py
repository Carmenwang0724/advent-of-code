from pathlib import Path

colors = "roygbv"

with open(Path(__file__).parent / "inputs" / "day2.txt") as file:
    lines = "".join(file.read().split())

total = 0
prev = 0 
while lines:
    for step in range(6, 0, -1):
        curr = (prev + step) % 6
        now = colors[curr]
        if colors[curr] in lines:
            total += step
            lines = lines.replace(now, "", 1)
            prev = curr
            break
# for ch in lines: 
    
#     curr = colors.index(ch)
#     step = (curr - prev) % 6
#     if step == 0:
#         step = 6
#     total += step
#     prev = curr

print(total)
