import sys

from aoc.common import *

sys.setrecursionlimit(2500)

inp = read_input()

G = nx.Graph()

for i in inp:
  f, t = i.split("-")
  t = t.split(",")

  for n in t:
    G.add_edge(f, n)

print("Part 1:", sorted(nx.eigenvector_centrality_numpy(G).items(), key=lambda i: i[1])[-1][0])

def grid_add(g, coord, id):
  return g | {coord: id, id: coord}

def get_candidate_coords(grid, node_id):
  neighbor_nodes = [n for n in nx.neighbors(G, node_id) if n in grid]
  neighbor_coords = [set(neighbors(grid[n])) for n in neighbor_nodes]
  candidates = functools.reduce(lambda x, y: x & y, neighbor_coords)
  return [c for c in candidates if c not in grid]

class NoCandidates(Exception):
  pass

def layout(grid, edges):
  if not edges:
    return grid
  from_id, to_id = edges[0]
  candidates = get_candidate_coords(grid, to_id)
  for candidate in candidates:
    try:
      return layout(grid_add(grid, candidate, to_id), edges[1:])
    except NoCandidates:
      continue

  raise NoCandidates()

GRID = layout(grid_add({}, complex(47, 30), "1"), list(nx.bfs_edges(G, "1")))
anchored = [2*(47+30j) - z for z in [GRID["1"], GRID["2"], GRID["3"], GRID["2026"]]]

print("Part 2:", anchored[3])
