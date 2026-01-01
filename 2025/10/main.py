from aoc.common import *
from ortools.linear_solver import pywraplp

def parse_input(line):
  lights, buttons, joltage = re.match(r'\[(.+)\](.*)\{(.*)\}',  line).groups()
  buttons = split_strip(buttons, mapper=eval)
  buttons = [(b,) if isinstance(b, int) else b for b in buttons]
  buttons = sorted(buttons, key=lambda b: -len(b))
  joltage = tuple(split_strip(joltage, delim=",", mapper=int))
  return lights, buttons, joltage

lines = read_input(mapper=parse_input)

def part1(target, buttons, joltage):
  init_state = ["."] * len(target)
  to_process = [(init_state, ())]
  processed = set()

  while to_process:
    state, presses = to_process.pop(0)
    if tuple(state) in processed:
      continue
    processed.add(tuple(state))
    if "".join(state) == target:
      return len(presses)

    for button in buttons:
      new_state = list(state)
      for light in button:
        new_state[light] = "#" if new_state[light] == "." else "."
      to_process.append((new_state, presses + (button,)))

print("Part 1:", sum(part1(*line) for line in lines))

def part2(lights, buttons, joltage_target):
  solver = pywraplp.Solver.CreateSolver("SAT")

  joltage = [0] * len(joltage_target)
  vars = []
  for button in buttons:
    var = solver.IntVar(0, solver.infinity(), str(button))
    vars.append(var)
    for light in button:
      joltage[light] = joltage[light] + var

  for j, t in zip(joltage, joltage_target):
    solver.Add(j == t)

  solver.Minimize(sum(vars))
  status = solver.Solve()

  return int(solver.Objective().Value())

print("Part 2:", sum(part2(*line) for line in lines))