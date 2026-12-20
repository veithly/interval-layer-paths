"""Exact reachability in ordered layers with a shared inclusive step interval."""
from collections.abc import Iterable


def find_path(
    layers: Iterable[Iterable[int]], minimum_step: int, maximum_step: int
) -> tuple[int, ...] | None:
    """Return a path, or None; the path through zero layers is the empty tuple.

    Layer values need not be ordered or unique. Every adjacent difference must
    lie in [minimum_step, maximum_step]. Negative offsets are supported.
    """
    if minimum_step > maximum_step:
        raise ValueError("minimum_step must not exceed maximum_step")

    previous: list[int] = []
    parents: list[dict[int, int | None]] = []
    for values in layers:
        current: dict[int, int | None] = {}
        cursor = 0
        for value in sorted(set(values)):
            if not parents:
                current[value] = None
                continue
            ceiling = value - minimum_step
            while cursor < len(previous) and previous[cursor] <= ceiling:
                cursor += 1
            if cursor and previous[cursor - 1] >= value - maximum_step:
                current[value] = previous[cursor - 1]
        if not current:
            return None
        parents.append(current)
        previous = list(current)

    if not parents:
        return ()
    value = previous[0]
    path = []
    for current in reversed(parents):
        path.append(value)
        predecessor = current[value]
        if predecessor is not None:
            value = predecessor
    return tuple(reversed(path))
