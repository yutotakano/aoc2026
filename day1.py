lines = []
with open("day1.txt", "r") as f:
  lines = f.readlines()

commons = {}
for line in lines:
  commons.setdefault(int(line.strip()), 0)
  commons[int(line.strip())] += 1

top_three = (sorted(commons.items(), key=lambda x: x[1], reverse=True)[:3])
least_three = (sorted(commons.items(), key=lambda x: x[1])[:3])
print(top_three[0][0] * top_three[1][0] * top_three[2][0])
print(least_three[0][0] * least_three[1][0] * least_three[2][0])
