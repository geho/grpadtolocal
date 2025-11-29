import grp
import pwd
from typing import Set


def group_exists(group_name: str) -> bool:
    try:
        grp.getgrnam(group_name)
        return True
    except KeyError:
        return False


def get_group_members(group_name: str) -> Set[str]:
    """
    Return all members of a local group, including users whose primary gid matches.
    """
    try:
        group = grp.getgrnam(group_name)
    except KeyError:
        return set()

    members = set(group.gr_mem)
    gid = group.gr_gid
    for user in pwd.getpwall():
        if user.pw_gid == gid:
            members.add(user.pw_name)
    return members
