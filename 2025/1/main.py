from aoc.common import *

lines = read_input()

# Part 1

loc = 50
password = 0

for line in lines:
  direction = 1 if line[0] == 'R' else -1
  num = int(line[1:]) * direction

  loc = (loc + num) % 100

  if loc == 0:
    password += 1

print("Part 1:", password)

# Part 2

loc = 50
password = 0

for line in lines:
  direction = 1 if line[0] == 'R' else -1
  num = int(line[1:]) * direction

  full_rotations = abs(num) // 100
  num = num % 100

  password += full_rotations

  previous_loc = loc
  loc = (loc + num) % 100

  if (previous_loc != 0) and (
      (loc == 0) or
      ((direction == 1) and (previous_loc > loc)) or
      ((direction == -1) and (previous_loc < loc))
  ):
    password += 1

print("Part 2:", password)