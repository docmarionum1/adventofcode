from aoc.common import *

grid = read_grid('dict')

def step():
  to_remove = []
  for loc, value in grid.items():
    if value == '.':
      continue

    n = neighbors(loc, True, grid)

    if len([v for (d,v) in n if v == '@']) < 4:
      to_remove.append(loc)

  for loc in to_remove:
    grid[loc] = "."

  return len(to_remove)

total = step()
print("Part 1:", total)

while removed := step():
  total += removed

print("Part 2:", total)