with open("day4.txt") as f:
  all_lines = f.readlines()

def calc(lines):
    total = 0
    for line in lines:
      line = line.strip()
      for i_len in range(1, len(line) + 1):
        # iterate all lengths
        cando = True
        for s_ix in range(0, i_len):
          char = None
          for c_ix in range(s_ix, len(line), i_len):
            if char == None and line[c_ix] != "?":
              char = line[c_ix]
            elif char != None and line[c_ix] == "?":
              continue
            elif char != None and line[c_ix] != char:
              cando = False
              break
          if not cando:
            break
        if cando:
          total += i_len
          break

    return total

print(calc(all_lines))
print(calc(["".join([line.strip() for line in all_lines])]))
