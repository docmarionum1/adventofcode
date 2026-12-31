from aoc.common import *

buttons = re.findall(
    r'\[([a-z0-9*->/]+)\]',
    read_input(delim=None)
)

def press(v, b):
  if "*" in b:
    return v * int(b[1:])
  elif "/" in b:
    return int(v / int(b[1:]))
  elif "->" in b:
    f, t = b.split("->")
    return int(str(v).replace(f, t))
  elif b == "oct":
    return int(oct(v)[2:])
  elif b == "bksp":
    if v < 10:
      return 0
    return int(str(v)[:-1])
  else:
    return int(str(v) + b)

def press_seq(butts):
  v = 0

  for b in butts:
    v = press(v, b)

  return v

print("Part 1:", sum(set(press_seq(b) for b in itertools.product(buttons, repeat=3))))

visited = {0}
to_press = [(0, b) for b in buttons]

while to_press:
  v, b = to_press.pop()
  v2 = press(v, b)
  if v2 > 9999:
    continue

  if v2 in visited:
    continue

  visited.add(v2)
  to_press += [(v2, b) for b in buttons]

print("Part 2:", sum(visited))
