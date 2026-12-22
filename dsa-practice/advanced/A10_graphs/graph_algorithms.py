from __future__ import annotations


def dijkstra(n: int, edges: list[tuple[int, int, int]], src: int) -> list[float]:
    """Find the shortest distance from vertex ``src`` to every vertex.

    DIRECTED graph, NON-NEGATIVE weights. Each element of ``edges`` is a tuple
    ``(u, v, w)`` describing a directed edge from ``u`` to ``v`` with weight ``w``.

    Return an array of length ``n``: element ``i`` is the shortest distance from
    ``src`` to vertex ``i``; use ``float('inf')`` if it can't be reached.
    """
    raise NotImplementedError


def kruskal_mst(n: int, edges: list[tuple[int, int, int]]) -> int:
    """Compute the total weight of the minimum spanning tree (MST).

    UNDIRECTED graph. Each element of ``edges`` is a tuple ``(u, v, w)`` describing an
    undirected edge between ``u`` and ``v`` with weight ``w``.

    Return the total weight of the minimum spanning tree.
    """
    raise NotImplementedError


def max_flow(n: int, edges: list[tuple[int, int, int]], s: int, t: int) -> int:
    """Compute the maximum flow from source ``s`` to sink ``t`` (Edmonds-Karp).

    DIRECTED graph. Each element of ``edges`` is a tuple ``(u, v, capacity)`` describing a
    directed edge from ``u`` to ``v`` with capacity ``capacity``.

    Return the maximum flow value from ``s`` to ``t``.
    """
    raise NotImplementedError
