from pathlib import Path
with open(Path(__file__).parent / "inputs" / "day3.txt") as file:
    string = file.read()

banks = string.strip().split('\n')
total = 0
for i in banks:
   val = ""
   position = 0
   for j in range(12,0,-1):
      window = i[position:len(i) - (j-1)]
      digit = max(window)
      val += digit
      position += window.index(digit) + 1
            
   total += int(val)

print(total)

