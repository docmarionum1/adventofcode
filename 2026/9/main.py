from aoc.common import *

GRID = read_grid(return_type="dict")

CANDIDATES = {'|', '-', 'F', '7', 'L', 'J'}
CONNECT_LEFT = {'-', '7', 'J'}
DONT_CONNECT_LEFT = CANDIDATES - CONNECT_LEFT | {None, "#"}
CONNECT_RIGHT = {'-', 'F', 'L'}
DONT_CONNECT_RIGHT = CANDIDATES - CONNECT_RIGHT | {None, "#"}
CONNECT_DOWN = {'|', 'F', '7'}
DONT_CONNECT_DOWN = CANDIDATES - CONNECT_DOWN | {None, "#"}
CONNECT_UP = {'|', 'L', 'J'}
DONT_CONNECT_UP = CANDIDATES - CONNECT_UP | {None, "#"}

def candidates(grid, coord, verbose=False):
  if grid[coord] != '.':
    return set()

  valid = set(CANDIDATES)

  if grid.get(coord + 1) in CONNECT_UP:
    valid &= CONNECT_DOWN
  if grid.get(coord - 1) in CONNECT_DOWN:
    valid &= CONNECT_UP
  if grid.get(coord + 1j) in CONNECT_LEFT:
    valid &= CONNECT_RIGHT
  if grid.get(coord - 1j) in CONNECT_RIGHT:
    valid &= CONNECT_LEFT


  if grid.get(coord + 1) in DONT_CONNECT_UP:
    valid -= CONNECT_DOWN
  if grid.get(coord - 1) in DONT_CONNECT_DOWN:
    valid -= CONNECT_UP
  if grid.get(coord + 1j) in DONT_CONNECT_LEFT:
    valid -= CONNECT_RIGHT
  if grid.get(coord - 1j) in DONT_CONNECT_RIGHT:
    valid -= CONNECT_LEFT

  return valid


while True:
  changed = False
  for coord in GRID:
    c = candidates(GRID, coord)
    if len(c) == 1:
      GRID[coord] = c.pop()
      changed = True
  if not changed:
    break

traces = {
    '.': 0,
    '#': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def print_time(grid, coord):
  return traces[grid[coord]] * (1 + coord.real + 1000*coord.imag)

print("Part 1:", int(sum(print_time(GRID, coord) for coord in GRID)))

CONNECTIONS = {
  '|': [1, -1],
  '-': [1j, -1j],
  'F': [1, 1j],
  '7': [1, -1j],
  'L': [-1, 1j],
  'J': [-1, -1j]
}

def get_clusters(grid):
  damaged = set(k for k,v in grid.items() if v == '.')
  clusters = []

  while damaged:
    cluster = set()
    to_visit = {next(iter(damaged))}
    while to_visit:
      node = to_visit.pop()
      cluster.add(node)
      damaged.remove(node)
      to_visit |= {n for n in neighbors(node) if n in damaged}

    clusters.append(cluster)

  return clusters

def is_sub_loop(grid, start):
  target_count = len([v for v in grid.values() if v != "#"])
  visited = set()
  current = start

  while grid[current] != '.':
    visited.add(current)

    if len(visited) == target_count:
      return False

    connections = CONNECTIONS[grid[current]]

    if (current + connections[0]) not in visited:
      current += connections[0]
    elif (current + connections[1]) not in visited:
      current += connections[1]
    else:
      return True

  return False

def solve_cluster(grid, cluster, cluster_remaining):
  if not cluster_remaining:
    not_sub_loop = True
    for coord in cluster:
      if is_sub_loop(grid, coord):
        not_sub_loop = False
        break

    if not_sub_loop:
      return [{k: grid[k] for k in cluster}]

    return []

  solutions = []

  coord = cluster_remaining.pop()

  for candidate in candidates(grid, coord):
    solutions += solve_cluster({**grid, coord: candidate}, cluster, set(cluster_remaining))

  return solutions

damaged_clusters = get_clusters(GRID)
while damaged_clusters:
  cluster_candidates = [
      solve_cluster(GRID, set(d), set(d))
      for d in damaged_clusters
  ]
  for c in cluster_candidates:
    if len(c) == 1:
      GRID = GRID | {k: v for k,v in c[0].items()}
  damaged_clusters = get_clusters(GRID)

print("Part 2:", int(sum(print_time(GRID, coord) for coord in GRID)))
