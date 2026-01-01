from aoc.common import *

id_ranges = read_input(
    mapper=functools.partial(split_strip, delim=",")
)[0]

def invalid_part1(ID):
  return ID[:len(ID) // 2] == ID[len(ID) // 2:]

def solve(invalid):
  total = 0

  for r in id_ranges:
    a, b = r.split("-")
    for i in range(int(a), int(b)+1):
      if invalid(str(i)):
        total += int(i)

  return total

def invalid_part2(ID):
  i = 1
  for i in range(1, len(ID) // 2 + 1):
    if len(ID) % i != 0:
      continue
    sub = ID[:i]
    invalid = True
    for j in range(i, len(ID), len(sub)):
      if sub != ID[j:j+len(sub)]:
        invalid = False
        break
    if invalid:
      return True

  return False


print("Part 1:", solve(invalid_part1))
print("Part 2:", solve(invalid_part2))