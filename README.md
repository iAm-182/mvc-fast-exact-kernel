# Minimum Vertex Cover: Fast Exact Graph Kernel

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/iAm-182/mvc-fast-exact-kernel/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/iAm-182/mvc-fast-exact-kernel/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

An exact minimum-vertex-cover solver for batches of graphs with up to 40 vertices,
entered in the [make.fun bounty](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
"Minimum Vertex Cover: Fast Exact Graph Kernel". Entries are ranked by CPU time among
those that pass every hidden test, so the program is built for speed with exactness
guaranteed.

## How it works

- Fast byte-level input parse; adjacency stored as Python integer bitmasks, so
  repeated edges in either order dedupe naturally.
- Kernelization: isolated vertices drop out, degree-1 reductions take the leaf's
  neighbour into the cover, and each graph splits into connected components that
  are solved separately and summed.
- Bipartite components are solved exactly by König's theorem via maximum matching.
- Remaining cores are solved as a maximum clique on the complement graph with a
  Tomita MCQ colouring bound, seeded by greedy independent-set lower bounds.

## Run

```
python3 -P -s main.py
```

The program reads the batch from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and
writes one integer per graph — the size of a minimum vertex cover — to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`). Python 3.13, standard library only.
