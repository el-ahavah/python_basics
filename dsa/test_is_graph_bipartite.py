import unittest
from is_graph_bipartite import is_bipartite

class IsGraphBipartiteTests(unittest.TestCase):
    def test_even_cycle(self):
        self.assertTrue(is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]))
    def test_odd_cycle(self):
        self.assertFalse(is_bipartite([[1, 2], [0, 2], [0, 1]]))
    def test_disconnected_graph(self):
        self.assertTrue(is_bipartite([[1], [0], [3], [2]]))
    def test_isolated_vertices(self):
        self.assertTrue(is_bipartite([[], [], []]))
    def test_self_loop(self):
        self.assertFalse(is_bipartite([[0]]))

if __name__ == "__main__":
    unittest.main()
