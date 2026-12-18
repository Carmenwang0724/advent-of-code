from pathlib import Path
with open(Path(__file__).parent / "inputs" / "day1.txt") as file:
    input = file.read()

instructions = input.strip().split('\n')
#print(instructions)
position = 50
count = 0
for i in instructions:
    amount = int(i[1:])
    for _ in range(amount):
        if i[0] == 'L':
            position = (position - 1) % 100
        elif i[0] == 'R':
            position = (position + 1) % 100
        if position == 0:
            count += 1
print(count)

