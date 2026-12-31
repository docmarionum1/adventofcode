from aoc.common import *

class Room:
  def __init__(self, name, recursive, mundane):
    self.name = re.match(r'Room \"(.*)\"', name).groups()[0]
    self.recursive = read_grid(text=recursive, return_type='dict')
    self.mundane = read_grid(text=mundane, return_type='nx')
    self.width, self.height = read_grid(text=mundane, return_type='np').shape
    self.shortest_paths = []

def parse_room(text):
  name, recursive, mundane = text.split("\n\n")
  return Room(name, recursive, mundane)

rooms = read_input(
    delim="\n\n\n",
    mapper=parse_room,
)

rooms = {room.name: room for room in rooms}


CONNECTED = {
  "N": "S",
  "S": "N",
  "E": "W",
  "W": "E",
}

def recursive_shortest_paths(room, level):
  if level != -1:
    G = nx.Graph()
    for coord, r in room.recursive.items():
      # Add internal distances
      for s, t in itertools.product(CONNECTED.keys(), repeat=2):
        if (s, t) in rooms[r].shortest_paths[level]:
          G.add_edge((coord, s), (coord, t), weight=rooms[r].shortest_paths[level][(s, t)])

      for nei, direction in neighbors(coord, data="compass"):
        if nei not in room.recursive:
          continue

        # Add connections from corod to nei
        G.add_edge((coord, direction), (nei, CONNECTED[direction]), weight=1)

  shortest_paths = {}
  for s, t in itertools.product([
      ("N", complex(0, int(room.width/2))),
      ("S", complex(room.width - 1, int(room.width/2))),
      ("W", complex(int(room.width/2), 0)),
      ("E", complex(int(room.width/2), room.width - 1)),
  ], repeat=2):
    if s == t:
      continue
    try:
      if level == -1:
        shortest_paths[(s[0], t[0])] = nx.shortest_path_length(room.mundane, source=s[1], target=t[1])
      else:
        shortest_paths[(s[0], t[0])] = nx.shortest_path_length(G, source=(s[1], s[0]), target=(t[1], t[0]), weight='weight')
    except:
      continue

  room.shortest_paths.append(shortest_paths)

for i in range(-1, 9):
  for room in rooms:
    recursive_shortest_paths(rooms[room], i)

print("Part 1:", rooms['T'].shortest_paths[-1][('W', 'E')])
