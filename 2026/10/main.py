from dataclasses import field

from aoc.common import *

class Map:
  def __init__(self, m):
    self.m = read_grid(text=m, return_type="dict")
    self.G = grid_to_nx(self.m)
    self.robots = tuple(coord for coord in self.m if self.m[coord] == '@')
    self.shelters = tuple(coord for coord in self.m if self.m[coord] == 'S')
    self.dists = {k: v for s in self.shelters for k, v in nx.shortest_path_length(self.G, target=s).items() }

  def part1(self):
    return sum(self.dists[r] for r in self.robots)

  def dist_array(self, robots):
    return np.array([self.dists[r] for r in robots])

  def dist(self, robots):
    return self.dist_array(robots).max()

maps = read_input(
    delim="\n\n",
    mapper=Map
)

print("Part 1:", np.prod([m.part1() for m in maps]))

def move_robot(m, r, d):
  if m.m[r+d] != "#":
    return r+d

  return r

@dataclass(order=True)
class State:
  dist: int
  robots: tuple[complex] = field(compare=False)
  instructions: str = field(compare=False)

def a_star(m):
  robot_starts = m.robots
  shelters = m.shelters
  to_visit = []
  heapq.heappush(to_visit, State(dist=m.dist(robot_starts), robots=robot_starts, instructions=""))
  visited = {}
  shortest = None

  while len(to_visit):
    state = heapq.heappop(to_visit)

    if state.robots in visited:
      if len(state.instructions) >= len(visited[state.robots].instructions):
        continue

    visited[state.robots] = state

    if shortest and (len(state.instructions) + m.dist_array(state.robots).max() >= shortest):
       continue

    if shortest and len(state.instructions) > shortest:
      continue

    if state.robots == shelters:
      if not shortest or len(state.instructions) < shortest:
        shortest = len(state.instructions)

    for i, d in zip("UDLR", [-1, 1, -1j, 1j]):
      new_r = tuple(move_robot(m, r, d) for r in state.robots)
      heapq.heappush(to_visit, State(dist=m.dist(new_r) + len(state.instructions) + 1, robots=new_r, instructions=state.instructions + i))

  return shortest

print("Part 2:", np.prod([a_star(m) for m in maps]))
