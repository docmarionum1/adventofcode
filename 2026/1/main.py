from aoc.common import *

inp = read_input(
    mapper=int
)
counts = defaultdict(int)
for i in inp:
  counts[i] += 1

#[(k,c) for (k,c) in counts.items()]
print("Part 1:", np.prod(np.array(sorted(counts.items(), key=lambda t: t[1])[-3:])[:,0]))
print("Part 2:", np.prod(np.array(sorted(counts.items(), key=lambda t: t[1])[:3])[:,0]))
