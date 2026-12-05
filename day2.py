with open("day2.txt") as f:
  line = f.readline().strip()

colors = ["r", "o", "y", "g", "b", "v"]
def do_walk(program):
  curr_ix = 0
  walk = 0
  for char in program:
    ix = colors.index(char)
    if ix <= curr_ix:
      walk += ix + len(colors) - curr_ix
    else:
      walk += ix - curr_ix
    curr_ix = ix
  return walk

print(do_walk(line))

curr_ix = 0
new_program = ""
counts: dict[str, int] = dict()
for char in line:
  counts.setdefault(char, 0)
  counts[char] += 1

while True:
  best_colors = [colors[curr_ix]] + [colors[ix % 6] for ix in sorted(range(curr_ix + 1, curr_ix + 6), reverse=True)]
  for best_color in best_colors:
    if best_color in counts:
      new_program += best_color * counts[best_color]
      counts[best_color] = 0
  else:
    break
print(new_program)
print(do_walk(new_program))
