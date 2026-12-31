from aoc.common import *

inp = read_input()

seed, start, length = map(lambda l: l.split(": ")[1], inp)
start, length = int(start), int(length)
seed_len = len(seed)

def len_at_step(n):
  return seed_len + (n**2)/2 + n/2

def solve(start, seed):
  target_step = int(-.5 + math.sqrt(.5**2 + (4*.5*(start-seed_len))))

  sub_index = int(start - len_at_step(target_step))

  step = 1
  while len(seed) < target_step*2:
    seed += seed[step-1:step*2-1][::-1]
    step += 1

  return seed[target_step:2*(target_step+1)-1][::-1][sub_index-1:sub_index+length-1]

print("Part 1:", solve(start, seed))
print("Part 2:", solve(start+100000000000000, seed))
