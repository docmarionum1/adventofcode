from aoc.common import *

fresh, available = read_input(delim="\n\n")

fresh = read_input(
    text = fresh,
    mapper = functools.partial(split_strip, delim="-", mapper=int)
)

available = read_input(
    text = available,
    mapper=int
)

def is_fresh(ing):
  for i, j in fresh:
    if (ing >= i) and (ing <= j):
      return True

  return False

print("Part 1:", sum([is_fresh(i) for i in available]))

db = set()

def insert(n):
  n = tuple(n)
  original = n
  beginning_overlap = None
  end_overlap = None
  to_delete = []

  for e in db:
    # Already fully contained within an existing entry
    if (n[0] >= e[0]) and (n[1] <= e[1]):
      return

    # Encompasses an existing range
    elif (n[0] <= e[0]) and (n[1] >= e[1]):
      to_delete.append(e)

    # Overlaps the bottom of an existing range
    elif (n[0] < e[0]) and (n[1] >= e[0]) and (n[1] <= e[1]):
      beginning_overlap = e

    # Overlaps the top of the existing range
    elif (n[0] >= e[0]) and (n[0] <= e[1]) and (n[1] >= e[1]):
      end_overlap = e

  for d in to_delete:
    db.remove(d)

  if beginning_overlap:
    db.remove(beginning_overlap)
    n = (n[0], beginning_overlap[1])

  if end_overlap:
    db.remove(end_overlap)
    n = (end_overlap[0], n[1])

  db.add(n)

for r in fresh:
  insert(r)

total = 0
for r in db:
  total += (r[1] - r[0] + 1)

print("Part 2:", total)