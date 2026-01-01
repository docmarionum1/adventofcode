from aoc.common import *

banks = read_input()

def max_value(current: str, new_digit: str):
  new_max = int(current)
  for i in range(len(current)):
    n = int(current[:i] + current[i+1:] + new_digit)
    if n > new_max:
      new_max = n

  return str(new_max)

def solve_bank(bank, n=12):
  mv = bank[:n]

  for i in range(n, len(bank)):
    mv = max_value(mv, bank[i])

  return int(mv)

def solve(n):
  return sum(solve_bank(bank, n) for bank in banks)

print("Part 1:", solve(2))
print("Part 2:", solve(12))