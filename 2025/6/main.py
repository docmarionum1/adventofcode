from aoc.common import *

lines = read_input(
    mapper = functools.partial(split_strip, delim=r'\s+')
)

grid = np.array(lines)

total = 0

for i in range(grid.shape[1]):
  operands = grid[:-1,i].astype(int)
  if grid[-1,i] == "+":
    total += operands.sum()
  else:
    total += operands.prod()

print("Part 1:", total)

# Manually remove the trailing empty line
grid = read_grid(strip=False)

total = 0
operands = []
for j in range(grid.shape[1]-1, -1, -1):
  operand = "".join(grid[:-1,j]).strip()
  if not operand:
    continue
  operator = grid[-1,j].strip()
  operands.append(int(operand))
  if operator == "+":
    total += sum(operands)
    operands = []
  elif operator == "*":
    total += np.array(operands).prod()
    operands = []

print("Part 2:", total)