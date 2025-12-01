from typing import Iterable, Set, Tuple


def compute_diff(desired_members: Iterable[str], current_members: Iterable[str]) -> Tuple[Set[str], Set[str]]:
    """
    Return (to_add, to_remove) sets comparing desired vs current memberships.
    """
    desired_set = set(desired_members)
    current_set = set(current_members)
    to_add = desired_set - current_set
    to_remove = current_set - desired_set
    return to_add, to_remove
