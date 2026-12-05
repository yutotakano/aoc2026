with open("day3.txt") as f:
  lines = f.readlines()

total = 0

for i in range(len(lines)):
  for j in range(len(lines[0])):
    for s in range(1, min(len(lines[0]) - j, len(lines) - i)):
      if lines[i][j] == '#' and lines[i][j + s] == '#' and lines[i + s][j] == '#' and lines[i + s][j + s] == '#':
        total += 1

print(total)


total = 0
for i in range(len(lines)):
  for j in range(len(lines[0])):
    for s in range(1, min(len(lines[0]) - j, len(lines) - i)):
      for r in range(s):
        if lines[i][j + r] == '#' and lines[i + r][j + s] == '#' and lines[i + s - r][j] == '#' and lines[i + s][j + s - r] == '#':
          total += 1

print(total)
