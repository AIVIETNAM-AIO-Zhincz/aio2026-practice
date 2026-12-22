from advanced_ds import FenwickTree, UnionFind


def test_union_find_initial_count():
    uf = UnionFind(5)
    assert uf.count() == 5


def test_union_find_union_and_connected():
    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(1, 2)
    assert uf.connected(0, 2) is True
    assert uf.connected(0, 3) is False
    assert uf.count() == 3


def test_union_find_all_connected():
    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(1, 2)
    uf.union(2, 3)
    uf.union(3, 4)
    assert uf.count() == 1


def _build_fenwick(values):
    ft = FenwickTree(len(values))
    for i, v in enumerate(values):
        ft.update(i, v)
    return ft


def test_fenwick_prefix_sum():
    ft = _build_fenwick([1, 2, 3, 4, 5])
    assert ft.prefix_sum(0) == 1
    assert ft.prefix_sum(4) == 15


def test_fenwick_range_sum():
    ft = _build_fenwick([1, 2, 3, 4, 5])
    assert ft.range_sum(1, 3) == 9


def test_fenwick_update_then_range_sum():
    ft = _build_fenwick([1, 2, 3, 4, 5])
    ft.update(2, 10)
    assert ft.range_sum(0, 4) == 25
