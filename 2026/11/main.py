from aoc.common import *

lines = read_input()

class Computer:
  def __init__(self, acc):
    self.acc = acc

  def execute_line(self, line):
    a, op, b, condition, c = re.match(r'acc = (acc|-{0,1}\d+) ([+-]) (acc|-{0,1}\d+)(?: if acc ([<>]) (-{0,1}\d+)){0,1}', line).groups()

    if condition:
      if (condition == ">" and self.acc <= int(c)) or (condition == "<" and self.acc >= int(c)):
        return

    if op == "+":
      self.acc += int(b)

    if op == "-":
      self.acc = int(a) - self.acc

  def execute_program(self, program):
    for line in program:
      self.execute_line(line)

c = Computer(2026)
c.execute_program(lines)
print("Part 1:", c.acc)

lines_parsed = [
    re.match(r'acc = (acc|-{0,1}\d+) ([+-]) (acc|-{0,1}\d+)(?: if acc ([<>]) (-{0,1}\d+)){0,1}', line).groups() for line in lines
]

def solve_line(outputs: list[np.array], pc: int):
  if pc == -1:
    return outputs

  a, op, b, condition, c = lines_parsed[pc]

  # Invert inputs and change op to '+'
  if op == '-':
    outputs_normalized = [(r * -1)[::-1] for r in outputs]
    b = int(a) * -1
    op = "+"
  else:
    outputs_normalized = outputs
    b = int(b)

  inputs = []

  if condition:
    if condition == ">":
      for rang in outputs_normalized:
        if (rang - int(b) > int(c)).all():
          inputs.append(rang - int(b))
        elif rang[1] - int(b) > int(c):
          inputs.append(np.array([int(c) + 1, rang[1] - int(b)]))

      for rang in outputs:
        if (rang <= int(c)).all():
          inputs.append(rang)
        elif rang[0] <= int(c):
          inputs.append(np.array([rang[0], int(c)]))
    elif condition == "<":
      for rang in outputs_normalized:
        if (rang - int(b) < int(c)).all():
          inputs.append(rang - int(b))
        elif rang[0] - int(b) < int(c):
          inputs.append(np.array([rang[0] - int(b), int(c) - 1]))

      for rang in outputs:
        if (rang >= int(c)).all():
          inputs.append(rang)
        elif rang[1] >= int(c):
          inputs.append(np.array([int(c), rang[1]]))


  else:
    for rang in outputs_normalized:
      inputs.append((rang - int(b)))

  # merge overlapping ranges
  inputs = sorted(inputs, key=lambda r: r[0])

  while True:
    changed = False
    for i in range(len(inputs) - 1):
      if inputs[i][1] >= (inputs[i+1][0] - 1):
        inputs = (
            inputs[:i] +
            [np.array([inputs[i][0], max(inputs[i][1], inputs[i+1][1])])] +
            inputs[i+2:]
        )
        changed = True
        break

    if not changed:
      break

  return inputs

targets = [np.array([2026, 2026])]
for i in range(len(lines) - 1, -1, -1):
  targets = solve_line(targets, i)

print("Part 2:", sum(t[1] - t[0] + 1 for t in targets))
