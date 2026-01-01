from aoc.common import *

class Circuit:
  def __init__(self, nodes):
    self.nodes = set(nodes)

  def __repr__(self):
    return str(self.nodes)

class Node:
  def __init__(self, s):
    self.tup = tuple(split_strip(
      s,
      delim=",",
      mapper=int
    ))

    self.np = np.array(self.tup)
    self.circuit = Circuit([self])

  def dist(self, other):
    return np.sqrt(((self.np-other.np)**2).sum())

  def __repr__(self):
    return str(self.tup)


nodes = read_input(mapper=Node)

distances = []

for i, a in enumerate(nodes):
  for b in nodes[i+1:]:
    if a == b:
      continue

    d = a.dist(b)

    distances.append(((a, b), d))

closest = sorted(distances, key=lambda v: v[1])

connected = 0 # Number of circuits connected
processed = 0 # Number of pairs processed including "nothing happens"

for (a,b), _ in closest:
  processed += 1

  if processed == 999:
    circuits = set(n.circuit for n in nodes if n.circuit)
    circuits = sorted(circuits, key=lambda c: -len(c.nodes))
    print("Part 1:", np.prod([len(c.nodes) for c in circuits[:3]]))

  if a.circuit == b.circuit:
    continue

  c = Circuit(a.circuit.nodes | b.circuit.nodes)

  for n in c.nodes:
    n.circuit = c

  connected += 1

  if connected == len(nodes) - 1:
    print("Part 2:", a.tup[0] * b.tup[0])
    break