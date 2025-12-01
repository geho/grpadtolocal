import pytest

from grpadtolocal.ad.groups import GroupResolutionError, resolve_nested_group_members


class FakeEntry:
    def __init__(self, values=None):
        self.values = values or []

    def __getattr__(self, name):
        # Return self for any attribute to mirror ldap3 entry attribute holder.
        return self


class FakeConn:
    def __init__(self, groups):
        # groups: dn -> {"member": [values], "is_group": bool}
        self.groups = groups
        self.entries = []

    def search(self, search_base, search_filter, search_scope, attributes):
        if search_filter == "(objectClass=group)":
            if search_base in self.groups and self.groups[search_base]["is_group"]:
                members = self.groups[search_base].get("member", [])
                self.entries = [FakeEntry(members)]
                return True
            self.entries = []
            return False
        # user/object search
        if search_base in self.groups:
            self.entries = [FakeEntry([search_base])]
            return True
        self.entries = []
        return False


def test_resolves_nested_groups_with_dedup():
    """
    Ensure nested traversal returns flat unique membership.
    """
    groups = {
        "cn=outer": {"member": ["cn=inner", "cn=user1"], "is_group": True},
        "cn=inner": {"member": ["cn=user2"], "is_group": True},
        "cn=user1": {"is_group": False},
        "cn=user2": {"is_group": False},
    }
    conn = FakeConn(groups)

    members = resolve_nested_group_members(conn, ["cn=outer"])
    assert members == {"cn=user1", "cn=user2"}


def test_detects_loop_and_limits_depth():
    groups = {
        "cn=a": {"member": ["cn=b"], "is_group": True},
        "cn=b": {"member": ["cn=a"], "is_group": True},
    }
    conn = FakeConn(groups)

    with pytest.raises(GroupResolutionError):
        resolve_nested_group_members(conn, ["cn=a"], max_depth=1)
