from aoc.common import *

inp = read_input()
shapes = (inp[1:4], inp[6:9], inp[11:14], inp[16:19], inp[21:24], inp[26:29])
grids = np.array(list(map(lambda s: [list(r) for r in s], shapes)))
sizes = (grids == "#").sum(axis=2).sum(axis=1)
trees = inp[30:]

def solve(tree):
  n, m, counts = re.match(r'(\d+)x(\d+): (.*)', tree).groups()
  n, m = int(n), int(m)
  counts = np.array(list(map(int, counts.split(" "))))

  return (counts * sizes).sum() <= n * m

print("Part 1:", sum(map(solve, trees)))