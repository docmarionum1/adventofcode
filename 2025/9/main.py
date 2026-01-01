from aoc.common import *
from shapely.geometry import LineString, MultiLineString

red_tiles = read_input(
    mapper=functools.partial(split_strip, delim=',', mapper=int)
)

def area(a, b):
  return (abs(a[0] - b[0]) + 1) * (abs(a[1] - b[1]) + 1)

areas = []

for i, a in enumerate(red_tiles):
  for b in red_tiles[i+1:]:
    areas.append(((tuple(a), tuple(b)), area(a, b)))


sorted_areas = sorted(areas, key=lambda v: -v[1])

print("Part 1:", sorted_areas[0][1])

for (a, b), v in sorted_areas:
  if (
      (a != (94634,48484)) and (b != (94634,50269))
  ):
    continue

  if (a == (94634,48484)) and b[1] > 48484:
      continue

  if (b == (94634,50269)) and a[1] < 50269:
      continue

  x1, x2 = sorted([a[0], b[0]])
  y1, y2 = sorted([a[1], b[1]])

  mls = MultiLineString([
    LineString([(x1 + .1, y1 + .1), (x2 - .1, y1 +.1)]),
    LineString([(x1 + .1, y2 - .1), (x2 - .1, y2 -.1)]),
    LineString([(x1 + .1, y1 + .1), (x1 + .1, y2 -.1)]),
    LineString([(x2 - .1, y1 + .1), (x2 - .1, y2 - .1)]),
  ])

  if mls.intersects(red_tile_ls):
    continue

  break

print("Part 2:", v)