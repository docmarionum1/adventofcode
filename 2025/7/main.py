from aoc.common import *

grid = read_grid('dict')

start = [k for k,v in grid.items() if v == 'S'][0] + 1

def f(grid, beam, a, b, c):
  if beam in grid and isinstance(grid[beam], int):
    return grid[beam] * a

  if beam not in grid:
    return b

  if grid[beam] == '.':
    result = f(grid, beam + 1, a, b, c)
  if grid[beam] == '^':
    result = f(grid, beam + 1j, a, b, c) + f(grid, beam - 1j, a, b, c) + c

  grid[beam] = result
  return result

print("Part 1:", f(dict(grid), start, 0, 0, 1))
print("Part 2:", f(dict(grid), start, 1, 1, 0))