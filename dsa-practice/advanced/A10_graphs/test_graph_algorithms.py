import math

import pytest
from graph_algorithms import dijkstra, kruskal_mst, max_flow


def test_dijkstra_basic():
    edges = [(0, 1, 10), (0, 2, 3), (2, 1, 1), (1, 3, 2), (2, 3, 8), (3, 4, 7)]
    assert dijkstra(5, edges, 0) == [0, 4, 3, 6, 13]


def test_dijkstra_unreachable():
    result = dijkstra(2, [], 0)
    assert result[0] == 0
    assert math.isinf(result[1])


def test_kruskal_mst():
    edges = [(0, 1, 1), (1, 2, 2), (0, 2, 2), (2, 3, 3)]
    assert kruskal_mst(4, edges) == 6


def test_max_flow():
    edges = [(0, 1, 3), (0, 2, 2), (1, 2, 1), (1, 3, 2), (2, 3, 3)]
    assert max_flow(4, edges, 0, 3) == 5


if __name__ == "__main__":
    pytest.main([__file__, "-q"])
