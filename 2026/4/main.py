from aoc.common import *

inp = read_input()

def pad(a, w):
  return np.pad(a, (0, int(np.ceil(len(a) / w) * w) - len(a)), constant_values="?")

def check(a, w):
  a = pad(a, w).reshape(-1, w)
  for i in range(w):
    c = set(a[:,i])
    if (len(c) > 2) or ((len(c) == 2) and "?" not in c):
      return False

  return True

def solve(s):
  a = np.array(list(s))
  for w in range(1, len(s)+1):
    if check(a, w):
      return w

print("Part 1:", sum(solve(i) for i in inp))
print("Part 2:", solve("".join(inp)))
