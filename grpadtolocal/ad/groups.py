from collections import deque
from typing import Iterable, Set

from ldap3 import BASE, Connection


class GroupResolutionError(RuntimeError):
    """Raised when group members cannot be resolved."""


def _is_group(conn: Connection, dn: str) -> bool:
    """Return True if DN represents a group object."""
    if conn.search(search_base=dn, search_filter="(objectClass=group)", search_scope=BASE, attributes=["distinguishedName"]):
        return bool(conn.entries)
    return False


def resolve_nested_group_members(
    conn: Connection,
    group_dns: Iterable[str],
    *,
    member_attribute: str = "member",
    max_depth: int = 10,
) -> Set[str]:
    """
    Expand nested AD group membership into a flat set of user DNs/usernames.

    - Traverses groups breadth-first with loop detection.
    - Treats non-group members as user entries and returns their DNs.
    """
    queue = deque([(dn, 0) for dn in group_dns])
    visited_groups: Set[str] = set()
    members: Set[str] = set()

    while queue:
        group_dn, depth = queue.popleft()
        if group_dn in visited_groups:
            continue
        if depth >= max_depth:
            raise GroupResolutionError(f"Exceeded max nesting depth at {group_dn}")

        visited_groups.add(group_dn)

        if not conn.search(
            search_base=group_dn,
            search_filter="(objectClass=group)",
            search_scope=BASE,
            attributes=[member_attribute],
        ):
            continue

        entry = conn.entries[0]
        member_attr = getattr(entry, member_attribute, None)
        member_values = member_attr.values if member_attr is not None else []

        for value in member_values:
            if isinstance(value, str) and _is_group(conn, value):
                queue.append((value, depth + 1))
            else:
                members.add(value if isinstance(value, str) else str(value))

    return members
