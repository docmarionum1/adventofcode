from aoc.common import *

lines = read_input(
    mapper=functools.partial(split_strip, delim=":")
)

G = nx.DiGraph()

for device, outputs in lines:
  for output in outputs.split(" "):
    G.add_edge(device, output)

print("Part 1:", len(list(nx.all_simple_paths(G, 'you', 'out'))))

# G is a DAG, so we can use ancestors to reduce the size of the graph

# SVR to FFT
svr_to_fft_nodes = nx.ancestors(G, 'fft')
G_fft = G.subgraph(svr_to_fft_nodes | {'fft'})
svr_to_fft_paths = len(list(nx.all_simple_paths(G_fft, 'svr', 'fft')))

# FFT to DAC
fft_to_dac_nodes = nx.ancestors(G, 'dac') - svr_to_fft_nodes
G_fft_to_dac = G.subgraph(fft_to_dac_nodes | {'dac'})
fft_to_dac_paths = len(list(nx.all_simple_paths(G_fft_to_dac, 'fft', 'dac')))

# DAC to OUT
dac_to_out_paths = len(list(nx.all_simple_paths(G, 'dac', 'out')))

print("Part 2:", dac_to_out_paths * fft_to_dac_paths * svr_to_fft_paths)