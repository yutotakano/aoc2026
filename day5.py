import re
import itertools

with open("day5.txt") as f:
  line = f.readline()

buttons = line.split()

class AppendNumber():
  def __init__(self, num):
    self.num = num
  def apply(self, orig):
    return orig + self.num if orig != "0" else self.num
  def __repr__(self):
    return f"[{self.num}]"

class RemoveNumber():
  def __init__(self):
    pass
  def apply(self, orig):
    return orig[:-1] if len(orig) > 1 else "0"
  def __repr__(self):
    return f"[bksp]"

class MultiplyNumber():
  def __init__(self, num):
    self.num = num
  def apply(self, orig):
    return str(int(orig) * int(self.num))
  def __repr__(self):
    return f"[*{self.num}]"

class DivideNumber():
  def __init__(self, num):
    self.num = num
  def apply(self, orig): 
    return str(int(orig) // int(self.num))
  def __repr__(self):
    return f"[/{self.num}]"

class ReplaceNumber():
  def __init__(self, from_num, to_num):
    self.from_num = from_num
    self.to_num = to_num
  def apply(self, orig):
    return orig.replace(self.from_num, self.to_num)
  def __repr__(self):
    return f"[{self.from_num}->{self.to_num}]"

class Octal():
  def __init__(self):
    pass
  def apply(self, orig):
    return oct(int(orig))[2:]
  def __repr__(self):
    return "[oct]"

parsed = []
for button in buttons:
  if res := re.match(r"\[([0-9])\]", button):
    parsed.append(AppendNumber(res.group(1)))
  elif res := re.match(r"\[\*([0-9])\]", button):
    parsed.append(MultiplyNumber(res.group(1)))
  elif res := re.match(r"\[/([0-9])\]", button):
    parsed.append(DivideNumber(res.group(1)))
  elif res := re.match(r"\[([0-9])->([0-9])\]", button):
    parsed.append(ReplaceNumber(res.group(1), res.group(2)))
  elif button == "[oct]":
    parsed.append(Octal())
  elif button == "[bksp]":
    parsed.append(RemoveNumber())

print(parsed)

total = 0
distinct = set()
for l in range(0, 4):
  for perm in itertools.product(parsed, repeat=l):
    value = "0"
    for op in perm:
      applied = op.apply(value)
      value = applied
    if int(value) in distinct:
      continue
    
    total += int(value)
    print(int(value), perm)
    distinct.add(int(value))
print(total)

total = 0
queue = [[]]
distinct = set()
while len(queue) > 0:
  first = queue.pop()
  value = "0"
  for op in first:
    applied = op.apply(value)
    if len(applied) <= 4:
      value = applied
  if int(value) not in distinct:
    total += int(value)
    distinct.add(int(value))
    for b in parsed:
      queue.append(first + [b])

print(total)
