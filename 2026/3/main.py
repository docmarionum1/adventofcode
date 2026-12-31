from aoc.common import *

inp = read_grid()

count = 0

for i,j in zip(*np.where(inp == '#')):
  for w in range(1, min(inp.shape[1] - j, inp.shape[0] - i)):
    if (inp[i+w][j] == '#') and (inp[i+w][j+w] == '#') and (inp[i][j+w] == '#'):
      count += 1

print("Part 1:", count)

count = 0
i, j = np.where(inp == '#')

for w in range(1, inp.shape[0]):
  for dx in range(0, w):
    dy = w - dx

    idx = (
      (i+dy < inp.shape[0]) & (j-dx >= 0) &
      (i+dy+dx < inp.shape[0]) & (j-dx+dy >= 0) & (j-dx+dy < inp.shape[1]) &
      (i+dx < inp.shape[0]) & (j+dy < inp.shape[1])
    )

    count += (
      (inp[i[idx],j[idx]] == '#') &
      (inp[(i+dy)[idx],(j-dx)[idx]] == '#') &
      (inp[(i+dy+dx)[idx],(j-dx+dy)[idx]] == '#') &
      (inp[(i+dx)[idx],(j+dy)[idx]] == '#')
    ).sum()

print("Part 2:", count)
