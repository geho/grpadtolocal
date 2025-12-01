from grpadtolocal.sync.diff import compute_diff


def test_compute_diff_adds_and_removes():
    desired = {"a", "b", "c"}
    current = {"b", "d"}
    to_add, to_remove = compute_diff(desired, current)
    assert to_add == {"a", "c"}
    assert to_remove == {"d"}
