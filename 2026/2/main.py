from aoc.common import *

inp = read_input()[0]

def rot(s, i):
  return s[i:] + s[:i]

waypoints = "roygbv"
pos = 0

for c in inp:
  m = rot(waypoints, pos % len(waypoints) + 1).index(c) + 1
  pos += m if m else 6

print("Part 1:", pos)

def count(s, c):
  return sum([s[i] == c for i in range(len(s))])

pos = 0
cur = "r"
for c in "rvbgyo":
  if c not in inp:
    continue
  if c == cur:
    pos += count(inp, c)*6
  else:
    pos += rot(waypoints, pos % len(waypoints) + 1).index(c) + 1
    pos += (count(inp, c) - 1)*6
  cur = c

print("Part 2:", pos)
