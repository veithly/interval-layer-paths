import itertools
import random
import unittest

from interval_layer_paths import find_path


def oracle(layers, low, high):
    for path in itertools.product(*layers):
        if all(low <= b-a <= high for a,b in zip(path,path[1:])):
            return path
    return None


class LayerPathsTests(unittest.TestCase):
    def assert_agrees(self, layers, low, high):
        expected = oracle(layers, low, high)
        value = find_path(iter(map(iter, layers)), low, high)
        self.assertEqual(expected is None, value is None)
        if value is not None:
            self.assertEqual(len(value), len(layers))
            self.assertTrue(all(x in row for x,row in zip(value,layers)))
            self.assertTrue(all(low <= b-a <= high for a,b in zip(value,value[1:])))

    def test_no_layers_and_empty_layer(self):
        self.assertEqual(find_path([], 0, 1), ())
        self.assertIsNone(find_path([[1], [], [2]], 0, 1))

    def test_invalid_inclusive_interval(self):
        with self.assertRaises(ValueError):
            find_path([], 2, 1)

    def test_negative_offsets_and_duplicates(self):
        self.assertEqual(find_path([[3, 1, 1], [0, -1], [-3]], -2, -1), (1, -1, -3))

    def test_local_edges_not_enough(self):
        self.assertIsNone(find_path([[0], [1, 10], [11]], 1, 1))

    def test_greedy_not_enough(self):
        self.assertEqual(find_path([[0, 5], [6], [7]], 1, 2), (5, 6, 7))

    def test_exhaustive_small_layers(self):
        base = (-1, 0, 1)
        options = [tuple(x for i,x in enumerate(base) if (m >> i) & 1) for m in range(8)]
        for rows in itertools.product(options, repeat=3):
            for lo in range(-2, 3):
                for hi in range(lo, 3):
                    self.assert_agrees(rows, lo, hi)

    def test_seeded_arbitrary_shapes(self):
        rng = random.Random(914)
        for _ in range(2048):
            rows = [rng.choices(range(-10, 11), k=rng.randrange(0, 5))
                    for _ in range(rng.randrange(0, 7))]
            lo,hi = sorted(rng.choices(range(-6, 7),k=2))
            self.assert_agrees(rows, lo, hi)


if __name__ == "__main__":
    unittest.main()
