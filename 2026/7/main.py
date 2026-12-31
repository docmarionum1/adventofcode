import sympy as sp

from aoc.common import *

equations = []

inp = read_input()

for line in inp:
  if "is at" in line:
    v, x, y = re.match(r'([A-Z]+) is at (\d+),(\d+)', line).groups()

    equations.append(sp.sympify(f"Eq({v}_x, {int(x)})"))
    equations.append(sp.sympify(f"Eq({v}_y, {int(y)})"))
  elif "is between" in line:
    v, a, b = re.match(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)', line).groups()

    equations.append(sp.sympify(f"Eq(({a}_x + {b}_x)/2 - {v}_x, 0)"))
    equations.append(sp.sympify(f"Eq(({a}_y + {b}_y)/2 - {v}_y, 0)"))
  else:
    v, x, y, v2 = re.match(r'([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)',
    line).groups()
    equations.append(sp.sympify(f"Eq({v}_x - {v2}_x, {int(x)})"))
    equations.append(sp.sympify(f"Eq({v}_y - {v2}_y, {int(y)})"))

variables = list(functools.reduce(lambda x, y: x | y, [e.free_symbols for e in equations]))
solution = sp.linsolve(equations, variables)
solution_dict = dict(zip([v.name for v in variables], next(iter(solution))))

print("Part 1:", f'{solution_dict["SHOVEL_x"]},{solution_dict["SHOVEL_y"]}')
print("Part 2:", f'{solution_dict["X_x"]},{solution_dict["X_y"]}')
