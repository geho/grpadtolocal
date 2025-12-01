from typing import Iterable, Optional, Set

from ldap3 import BASE, Connection

from grpadtolocal.ad.groups import resolve_nested_group_members


def _lookup_account_name(conn: Connection, dn: str, account_attr: str) -> Optional[str]:
    """
    Resolve an AD entry DN to its account name attribute (e.g., sAMAccountName or userPrincipalName).
    """
    if not dn:
        return None
    if not conn.search(
        search_base=dn,
        search_filter="(objectClass=*)",
        search_scope=BASE,
        attributes=[account_attr],
    ):
        return None
    entry = conn.entries[0]
    return str(entry[account_attr].value) if account_attr in entry else None


def fetch_group_members(
    conn: Connection,
    group_dns: Iterable[str],
    *,
    account_attr: str = "sAMAccountName",
    max_depth: int = 10,
) -> Set[str]:
    """
    Fetch members of one or more AD groups, expanding nested groups and returning account names.
    """
    raw_members = resolve_nested_group_members(conn, group_dns, max_depth=max_depth)
    members: Set[str] = set()
    for member_dn in raw_members:
        name = _lookup_account_name(conn, member_dn, account_attr)
        if name:
            members.add(name)
    return members
