
import unittest
from praktikum_11 import GraphMatrix, GraphList


class TestGraphMatrix(unittest.TestCase):

    def setUp(self):
        self.graph = GraphMatrix(5)

    def test_add_edge(self):
        self.graph.add_edge(0, 1)
        self.assertTrue(self.graph.is_adjacent(0, 1))
        self.assertTrue(self.graph.is_adjacent(1, 0))

    def test_remove_edge(self):
        self.graph.add_edge(0, 1)
        self.graph.remove_edge(0, 1)
        self.assertFalse(self.graph.is_adjacent(0, 1))

    def test_invalid_vertex(self):
        with self.assertRaises(ValueError):
            self.graph.add_edge(0, 5)


class TestGraphList(unittest.TestCase):

    def setUp(self):
        self.graph = GraphList()
        edges = [
            ("Malang", "Surabaya"),
            ("Malang", "Blitar"),
            ("Surabaya", "Gresik"),
            ("Surabaya", "Mojokerto"),
            ("Blitar", "Kediri"),
            ("Mojokerto", "Kediri")
        ]

        for source, destination in edges:
            self.graph.add_edge(source, destination)

    def test_bfs(self):
        result = self.graph.bfs("Malang")
        self.assertEqual(result[0], "Malang")
        self.assertEqual(len(result), 6)

    def test_dfs(self):
        result = self.graph.dfs("Malang")
        self.assertEqual(result[0], "Malang")
        self.assertEqual(len(result), 6)

    def test_has_cycle(self):
        self.assertTrue(self.graph.has_cycle_undirected())

    def test_shortest_path(self):
        path = self.graph.shortest_path_bfs("Malang", "Kediri")
        self.assertEqual(len(path), 3)
        self.assertEqual(path[0], "Malang")
        self.assertEqual(path[-1], "Kediri")


if __name__ == "__main__":
    unittest.main()
