# Interval Layer Paths

Find an exact path through ordered layers of integers when every consecutive
difference must lie in the same inclusive interval. This is useful for
constrained schedules, time bins, and discrete lattice paths. No dependencies.

```python
from interval_layer_paths import find_path
assert find_path([[0, 5], [6], [7]], 1, 2) == (5, 6, 7)
assert find_path([[0], [1, 10], [11]], 1, 1) is None
assert find_path([], 1, 2) == ()
```

Input layers may be generators, unordered, or contain duplicates. Negative and
zero steps are supported. The chosen path minimizes the final vertex; other
vertices are selected by a deterministic predecessor rule, not lexicographically.

After sorting each distinct layer, the algorithm advances a pointer through
all previously reachable vertices. The greatest predecessor below the upper
threshold is usable exactly when it also meets the lower threshold, so no
other predecessor can rescue a rejected vertex. The sweep is linear in the
total distinct layer sizes after sorting; witness reconstruction uses space
linear in the number of reachable vertices.

Run tests with `python -B -m unittest -v`. The exhaustive and seeded tests
compare 9,728 inputs against a separate Cartesian-product oracle.
