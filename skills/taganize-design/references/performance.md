# Performance

Performance comes from the representation, not from tuning. At personal scale (10⁴–10⁵ resources)
the rules below leave no performance question.

## Rules

### `perf.interning` (SHOULD)

Nodes are integer IDs, segments are interned, and children are found by hash lookup on the
segment. Paths are built only for display and exchange.

### `perf.member-bitmaps` (SHOULD)

Each node holds its direct and subtree member sets as bitmaps over resource indexes (roaring
bitmaps in production; the reference core uses Python big integers). Each keyword holds the union
of its nodes' subtree sets. Include is AND, exclude is AND NOT, OR is OR, and a count is a
popcount. A keyword rename finds its nodes through the same index. A view or query then never scans resources. Keyword sections need only whether a plain tag has the name, and each keyword's
shallowest segment position, recomputed after an edit for every keyword in the renamed, moved,
linked, merged or converted subtree; related keywords come from the
included keywords' nodes intersected with the result (their ancestors and the descendants that
still hold a result member).

### `perf.ancestor-refresh` (SHOULD)

After an edit, recompute subtree sets only along the edited node's ancestor chain, then the
keyword sets of the segments on that chain. Tests compare the incremental state with a full
recomputation after every operation (`Pool.verify`).

Alternatives to cached subtree sets, when storage dictates:

- pre-order interval numbering, so a subtree becomes an ID range;
- materialized paths in SQLite, so a subtree becomes a prefix range
  (`path >= '/a/b/' AND path < '/a/b0'`). Plain tags do not start with `/`, so they are in no range.

### `perf.tagset-groups` (CONSIDER)

Group resources by identical tag set (a hash of the sorted node IDs). Views can then compute over
the groups instead of over resources; real collections have far fewer distinct tag sets than
resources.

## Measured scale

The proof-of-concept core that `scripts/taganize.py` was ported from, measured on Apple Silicon
with Python 3.14 and the standard library only, on a real bookmark collection and on a ×10 replica
of it:

| | ~10k resources | ~100k resources |
|---|---|---|
| Build the index | ~17 ms | ~125 ms |
| Query, median (1,000 mixed queries) | ~0.004 ms | ~0.005 ms |
| Linear scan of the same queries, median | ~2.9 ms | — |
| Depth-2 tree render | ~0.05 ms | ~0.12 ms |
| Bitmap memory (direct + subtree) | ~1.7 MB | ~19 MB |
| Rename of a node with ~2,000 members below | ~0.003 ms | — |

Move, Link, folder move with merge, delete and clean-up all stayed under 1 ms. A compiled language
with roaring bitmaps only widens the margin. `selftest` prints its own build and query timings on
synthetic data, for comparing machines or implementations locally, not for reproducing this table.
